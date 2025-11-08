#!/bin/bash

# ============================================================================
# Homefy Sample Data Seeding Script
# ============================================================================
# This script loads sample/test data into the database for development
#
# Usage: ./scripts/seed-data.sh
# ============================================================================

set -e  # Exit on error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}========================================${NC}"
echo -e "${BLUE}  Loading Sample Data${NC}"
echo -e "${BLUE}========================================${NC}"
echo ""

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
# Load Sample Data
# ============================================================================
echo -e "${YELLOW}Loading sample data...${NC}"

docker-compose exec -T postgres psql -U homefy -d homefy_db << 'EOF'

-- ============================================================================
-- Sample Users
-- ============================================================================
-- Password for all test users: "password123"
-- Hashed with bcrypt (12 rounds)

INSERT INTO users (id, email, hashed_password, full_name, is_active, is_verified) VALUES
    ('11111111-1111-1111-1111-111111111111', 'demo@homefy.app', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYIq8WQZ9gy', 'Demo User', true, true),
    ('22222222-2222-2222-2222-222222222222', 'john@example.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYIq8WQZ9gy', 'John Smith', true, true),
    ('33333333-3333-3333-3333-333333333333', 'jane@example.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYIq8WQZ9gy', 'Jane Smith', true, true);

-- ============================================================================
-- Sample Households
-- ============================================================================

INSERT INTO households (id, name, owner_id, invite_code) VALUES
    ('aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa', 'Demo Family', '11111111-1111-1111-1111-111111111111', 'DEMO2024'),
    ('bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb', 'Smith Family', '22222222-2222-2222-2222-222222222222', 'SMITH123');

-- ============================================================================
-- Household Members
-- ============================================================================

INSERT INTO household_members (household_id, user_id, role, nickname) VALUES
    ('aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa', '11111111-1111-1111-1111-111111111111', 'owner', 'Demo'),
    ('bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb', '22222222-2222-2222-2222-222222222222', 'owner', 'John'),
    ('bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb', '33333333-3333-3333-3333-333333333333', 'member', 'Jane');

-- ============================================================================
-- Sample Documents
-- ============================================================================

INSERT INTO documents (
    household_id, uploaded_by, category_id, filename, original_filename,
    file_url, file_size, mime_type, file_extension,
    classification_status, confidence_score, title, document_date
)
SELECT
    'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa',
    '11111111-1111-1111-1111-111111111111',
    id,
    'receipt_grocery_2024_01_15.pdf',
    'grocery_receipt.pdf',
    'https://example.com/receipts/grocery.pdf',
    245678,
    'application/pdf',
    'pdf',
    'ready',
    0.95,
    'Grocery Receipt - Whole Foods',
    '2024-01-15'
FROM document_categories WHERE slug = 'receipt';

-- ============================================================================
-- Sample Tasks
-- ============================================================================

INSERT INTO tasks (
    household_id, created_by, assigned_to, category_id,
    title, description, status, priority, due_date
)
SELECT
    'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa',
    '11111111-1111-1111-1111-111111111111',
    '11111111-1111-1111-1111-111111111111',
    id,
    'Buy groceries for the week',
    'Get milk, eggs, bread, and vegetables',
    'pending',
    'high',
    CURRENT_DATE + INTERVAL '2 days'
FROM task_categories WHERE slug = 'shopping';

INSERT INTO tasks (
    household_id, created_by, assigned_to, category_id,
    title, description, status, priority, due_date
)
SELECT
    'bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb',
    '22222222-2222-2222-2222-222222222222',
    '33333333-3333-3333-3333-333333333333',
    id,
    'Pay electricity bill',
    'Due date: End of month',
    'pending',
    'high',
    DATE_TRUNC('month', CURRENT_DATE) + INTERVAL '1 month' - INTERVAL '1 day'
FROM task_categories WHERE slug = 'bills-payments';

-- ============================================================================
-- Sample Expenses
-- ============================================================================

INSERT INTO expenses (
    household_id, created_by, category_id, amount, description,
    merchant, expense_date
)
SELECT
    'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa',
    '11111111-1111-1111-1111-111111111111',
    id,
    125.50,
    'Weekly grocery shopping',
    'Whole Foods',
    CURRENT_DATE - INTERVAL '3 days'
FROM expense_categories WHERE slug = 'groceries' AND household_id IS NULL;

INSERT INTO expenses (
    household_id, created_by, category_id, amount, description,
    merchant, expense_date
)
SELECT
    'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa',
    '11111111-1111-1111-1111-111111111111',
    id,
    45.00,
    'Gas for car',
    'Shell',
    CURRENT_DATE - INTERVAL '2 days'
FROM expense_categories WHERE slug = 'transportation' AND household_id IS NULL;

INSERT INTO expenses (
    household_id, created_by, category_id, amount, description,
    merchant, expense_date
)
SELECT
    'bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb',
    '22222222-2222-2222-2222-222222222222',
    id,
    89.99,
    'Family dinner',
    'Olive Garden',
    CURRENT_DATE - INTERVAL '1 day'
FROM expense_categories WHERE slug = 'dining-out' AND household_id IS NULL;

-- ============================================================================
-- Sample Income
-- ============================================================================

INSERT INTO income (
    household_id, created_by, amount, source, description, income_date
) VALUES
    ('aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa', '11111111-1111-1111-1111-111111111111', 3500.00, 'Salary', 'Monthly salary', DATE_TRUNC('month', CURRENT_DATE)),
    ('bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb', '22222222-2222-2222-2222-222222222222', 4200.00, 'Salary', 'Monthly salary - John', DATE_TRUNC('month', CURRENT_DATE)),
    ('bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb', '33333333-3333-3333-3333-333333333333', 3800.00, 'Salary', 'Monthly salary - Jane', DATE_TRUNC('month', CURRENT_DATE));

-- ============================================================================
-- Sample Budgets
-- ============================================================================

INSERT INTO budgets (household_id, category_id, monthly_limit, start_date)
SELECT
    'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa',
    id,
    500.00,
    DATE_TRUNC('month', CURRENT_DATE)
FROM expense_categories WHERE slug = 'groceries' AND household_id IS NULL;

INSERT INTO budgets (household_id, category_id, monthly_limit, start_date)
SELECT
    'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa',
    id,
    300.00,
    DATE_TRUNC('month', CURRENT_DATE)
FROM expense_categories WHERE slug = 'dining-out' AND household_id IS NULL;

INSERT INTO budgets (household_id, category_id, monthly_limit, start_date)
SELECT
    'bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb',
    id,
    600.00,
    DATE_TRUNC('month', CURRENT_DATE)
FROM expense_categories WHERE slug = 'groceries' AND household_id IS NULL;

EOF

echo -e "${GREEN}✓ Sample data loaded${NC}"
echo ""

# ============================================================================
# Display Summary
# ============================================================================
echo -e "${YELLOW}Verifying data...${NC}"

USERS=$(docker-compose exec -T postgres psql -U homefy -d homefy_db -t -c "SELECT COUNT(*) FROM users WHERE email LIKE '%@%';")
USERS=$(echo $USERS | xargs)

HOUSEHOLDS=$(docker-compose exec -T postgres psql -U homefy -d homefy_db -t -c "SELECT COUNT(*) FROM households;")
HOUSEHOLDS=$(echo $HOUSEHOLDS | xargs)

TASKS=$(docker-compose exec -T postgres psql -U homefy -d homefy_db -t -c "SELECT COUNT(*) FROM tasks;")
TASKS=$(echo $TASKS | xargs)

EXPENSES=$(docker-compose exec -T postgres psql -U homefy -d homefy_db -t -c "SELECT COUNT(*) FROM expenses;")
EXPENSES=$(echo $EXPENSES | xargs)

echo -e "  Users: ${GREEN}$USERS${NC}"
echo -e "  Households: ${GREEN}$HOUSEHOLDS${NC}"
echo -e "  Tasks: ${GREEN}$TASKS${NC}"
echo -e "  Expenses: ${GREEN}$EXPENSES${NC}"

# ============================================================================
# Success
# ============================================================================
echo ""
echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}  Sample Data Loaded Successfully!${NC}"
echo -e "${GREEN}========================================${NC}"
echo ""
echo -e "Test Accounts:"
echo -e "  ${BLUE}Email:${NC}    demo@homefy.app"
echo -e "  ${BLUE}Password:${NC} password123"
echo ""
echo -e "  ${BLUE}Email:${NC}    john@example.com"
echo -e "  ${BLUE}Password:${NC} password123"
echo ""
echo -e "You can now log in with these credentials."
echo ""
