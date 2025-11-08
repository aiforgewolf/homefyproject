#!/bin/bash

# ============================================================================
# Homefy Development Environment Startup Script
# ============================================================================
# This script starts all development services using Docker Compose
#
# Usage: ./scripts/dev.sh [options]
# Options:
#   --build    Build images before starting
#   --logs     Follow logs after starting
#   --detach   Run in detached mode (default)
# ============================================================================

set -e  # Exit on error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Parse arguments
BUILD=false
FOLLOW_LOGS=false
DETACH=true

for arg in "$@"; do
    case $arg in
        --build)
            BUILD=true
            shift
            ;;
        --logs)
            FOLLOW_LOGS=true
            shift
            ;;
        --no-detach)
            DETACH=false
            shift
            ;;
        *)
            echo -e "${RED}Unknown option: $arg${NC}"
            echo "Usage: ./scripts/dev.sh [--build] [--logs] [--no-detach]"
            exit 1
            ;;
    esac
done

echo -e "${BLUE}========================================${NC}"
echo -e "${BLUE}  Starting Homefy Development Environment${NC}"
echo -e "${BLUE}========================================${NC}"
echo ""

# ============================================================================
# Pre-flight Checks
# ============================================================================
echo -e "${YELLOW}Running pre-flight checks...${NC}"

# Check if .env exists
if [ ! -f .env ]; then
    echo -e "${RED}Error: .env file not found${NC}"
    echo -e "Run ${GREEN}./scripts/setup.sh${NC} first"
    exit 1
fi

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    echo -e "${RED}Error: Docker is not running${NC}"
    echo "Please start Docker Desktop"
    exit 1
fi

echo -e "${GREEN}✓ Pre-flight checks passed${NC}"
echo ""

# ============================================================================
# Stop Existing Containers
# ============================================================================
echo -e "${YELLOW}Stopping any existing containers...${NC}"
docker-compose down 2>/dev/null || true
echo -e "${GREEN}✓ Stopped existing containers${NC}"
echo ""

# ============================================================================
# Build Images (if requested)
# ============================================================================
if [ "$BUILD" = true ]; then
    echo -e "${YELLOW}Building Docker images...${NC}"
    docker-compose build
    echo -e "${GREEN}✓ Images built successfully${NC}"
    echo ""
fi

# ============================================================================
# Start Services
# ============================================================================
echo -e "${YELLOW}Starting services...${NC}"

if [ "$DETACH" = true ]; then
    docker-compose up -d
else
    docker-compose up
    exit 0
fi

echo ""
echo -e "${GREEN}✓ Services started${NC}"
echo ""

# ============================================================================
# Wait for Services to be Ready
# ============================================================================
echo -e "${YELLOW}Waiting for services to be ready...${NC}"

# Wait for PostgreSQL
echo -n "  PostgreSQL: "
for i in {1..30}; do
    if docker-compose exec -T postgres pg_isready -U homefy > /dev/null 2>&1; then
        echo -e "${GREEN}✓ Ready${NC}"
        break
    fi
    if [ $i -eq 30 ]; then
        echo -e "${RED}✗ Timeout${NC}"
        exit 1
    fi
    sleep 1
done

# Wait for Redis
echo -n "  Redis:      "
for i in {1..30}; do
    if docker-compose exec -T redis redis-cli ping > /dev/null 2>&1; then
        echo -e "${GREEN}✓ Ready${NC}"
        break
    fi
    if [ $i -eq 30 ]; then
        echo -e "${RED}✗ Timeout${NC}"
        exit 1
    fi
    sleep 1
done

# Wait for Backend
echo -n "  Backend:    "
for i in {1..60}; do
    if curl -f http://localhost:8000/health > /dev/null 2>&1; then
        echo -e "${GREEN}✓ Ready${NC}"
        break
    fi
    if [ $i -eq 60 ]; then
        echo -e "${RED}✗ Timeout${NC}"
        echo -e "${YELLOW}Check logs: docker-compose logs backend${NC}"
        exit 1
    fi
    sleep 1
done

# Wait for Frontend
echo -n "  Frontend:   "
for i in {1..60}; do
    if curl -f http://localhost:3000 > /dev/null 2>&1; then
        echo -e "${GREEN}✓ Ready${NC}"
        break
    fi
    if [ $i -eq 60 ]; then
        echo -e "${RED}✗ Timeout${NC}"
        echo -e "${YELLOW}Check logs: docker-compose logs frontend${NC}"
        exit 1
    fi
    sleep 1
done

# ============================================================================
# Display Service Information
# ============================================================================
echo ""
echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}  Development Environment Ready!${NC}"
echo -e "${GREEN}========================================${NC}"
echo ""
echo -e "Services:"
echo -e "  ${BLUE}Frontend:${NC}     http://localhost:3000"
echo -e "  ${BLUE}Backend:${NC}      http://localhost:8000"
echo -e "  ${BLUE}API Docs:${NC}     http://localhost:8000/docs"
echo -e "  ${BLUE}PostgreSQL:${NC}   localhost:5432"
echo -e "  ${BLUE}Redis:${NC}        localhost:6379"
echo ""
echo -e "Useful commands:"
echo -e "  ${YELLOW}View logs:${NC}         docker-compose logs -f"
echo -e "  ${YELLOW}View backend logs:${NC} docker-compose logs -f backend"
echo -e "  ${YELLOW}View frontend logs:${NC} docker-compose logs -f frontend"
echo -e "  ${YELLOW}Stop services:${NC}     docker-compose down"
echo -e "  ${YELLOW}Restart services:${NC}  docker-compose restart"
echo -e "  ${YELLOW}Reset database:${NC}    ./scripts/reset-db.sh"
echo ""

# ============================================================================
# Follow Logs (if requested)
# ============================================================================
if [ "$FOLLOW_LOGS" = true ]; then
    echo -e "${YELLOW}Following logs... (Ctrl+C to exit)${NC}"
    echo ""
    docker-compose logs -f
fi
