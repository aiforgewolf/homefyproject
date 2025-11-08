#!/bin/bash

# ============================================================================
# Homefy Database Reset Script
# ============================================================================
# This script resets the database to a fresh state
# WARNING: This will delete all data in the database!
#
# Usage: ./scripts/reset-db.sh [--no-confirm]
# ============================================================================

set -e  # Exit on error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Parse arguments
SKIP_CONFIRM=false

for arg in "$@"; do
    case $arg in
        --no-confirm)
            SKIP_CONFIRM=true
            shift
            ;;
        *)
            echo -e "${RED}Unknown option: $arg${NC}"
            echo "Usage: ./scripts/reset-db.sh [--no-confirm]"
            exit 1
            ;;
    esac
done

echo -e "${YELLOW}========================================${NC}"
echo -e "${YELLOW}  Database Reset${NC}"
echo -e "${YELLOW}========================================${NC}"
echo ""

# ============================================================================
# Confirmation
# ============================================================================
if [ "$SKIP_CONFIRM" = false ]; then
    echo -e "${RED}WARNING: This will delete all data in the database!${NC}"
    echo -e "Are you sure you want to continue? (yes/no)"
    read -r response

    if [ "$response" != "yes" ]; then
        echo -e "${YELLOW}Aborted${NC}"
        exit 0
    fi
fi

# ============================================================================
# Check if PostgreSQL is Running
# ============================================================================
echo -e "${YELLOW}Checking PostgreSQL status...${NC}"

if ! docker-compose ps postgres | grep -q "Up"; then
    echo -e "${RED}Error: PostgreSQL container is not running${NC}"
    echo -e "Start services first: ${GREEN}./scripts/dev.sh${NC}"
    exit 1
fi

echo -e "${GREEN}✓ PostgreSQL is running${NC}"
echo ""

# ============================================================================
# Stop Backend (to avoid connection conflicts)
# ============================================================================
echo -e "${YELLOW}Stopping backend service...${NC}"
docker-compose stop backend
echo -e "${GREEN}✓ Backend stopped${NC}"
echo ""

# ============================================================================
# Reset Database
# ============================================================================
echo -e "${YELLOW}Resetting database...${NC}"

# Drop all tables
docker-compose exec -T postgres psql -U homefy -d homefy_db << 'EOF'
-- Drop all tables
DROP SCHEMA public CASCADE;
CREATE SCHEMA public;
GRANT ALL ON SCHEMA public TO homefy;
GRANT ALL ON SCHEMA public TO public;
EOF

echo -e "${GREEN}✓ Dropped all tables${NC}"

# Re-run initialization script
echo -e "${YELLOW}Re-initializing database...${NC}"
docker-compose exec -T postgres psql -U homefy -d homefy_db < backend/init.sql

echo -e "${GREEN}✓ Database re-initialized${NC}"
echo ""

# ============================================================================
# Restart Backend
# ============================================================================
echo -e "${YELLOW}Restarting backend service...${NC}"
docker-compose start backend

# Wait for backend to be ready
echo -n "Waiting for backend... "
for i in {1..30}; do
    if curl -f http://localhost:8000/health > /dev/null 2>&1; then
        echo -e "${GREEN}✓ Ready${NC}"
        break
    fi
    if [ $i -eq 30 ]; then
        echo -e "${RED}✗ Timeout${NC}"
        exit 1
    fi
    sleep 1
done

# ============================================================================
# Verify Database
# ============================================================================
echo ""
echo -e "${YELLOW}Verifying database...${NC}"

# Count tables
TABLE_COUNT=$(docker-compose exec -T postgres psql -U homefy -d homefy_db -t -c "SELECT COUNT(*) FROM information_schema.tables WHERE table_schema = 'public' AND table_type = 'BASE TABLE';")
TABLE_COUNT=$(echo $TABLE_COUNT | xargs)  # Trim whitespace

echo -e "  Tables created: ${GREEN}$TABLE_COUNT${NC}"

# Count categories
DOC_CATEGORIES=$(docker-compose exec -T postgres psql -U homefy -d homefy_db -t -c "SELECT COUNT(*) FROM document_categories;")
DOC_CATEGORIES=$(echo $DOC_CATEGORIES | xargs)

TASK_CATEGORIES=$(docker-compose exec -T postgres psql -U homefy -d homefy_db -t -c "SELECT COUNT(*) FROM task_categories;")
TASK_CATEGORIES=$(echo $TASK_CATEGORIES | xargs)

EXPENSE_CATEGORIES=$(docker-compose exec -T postgres psql -U homefy -d homefy_db -t -c "SELECT COUNT(*) FROM expense_categories;")
EXPENSE_CATEGORIES=$(echo $EXPENSE_CATEGORIES | xargs)

echo -e "  Document categories: ${GREEN}$DOC_CATEGORIES${NC}"
echo -e "  Task categories: ${GREEN}$TASK_CATEGORIES${NC}"
echo -e "  Expense categories: ${GREEN}$EXPENSE_CATEGORIES${NC}"

# ============================================================================
# Success
# ============================================================================
echo ""
echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}  Database Reset Complete!${NC}"
echo -e "${GREEN}========================================${NC}"
echo ""
echo -e "The database has been reset to its initial state."
echo -e "All seed data has been reloaded."
echo ""
echo -e "You can now:"
echo -e "  1. Create a new user account"
echo -e "  2. Import test data with: ${GREEN}./scripts/seed-data.sh${NC}"
echo ""
