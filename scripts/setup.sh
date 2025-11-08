#!/bin/bash

# ============================================================================
# Homefy Initial Setup Script
# ============================================================================
# This script sets up the development environment for Homefy
# Run this script once after cloning the repository
#
# Usage: ./scripts/setup.sh
# ============================================================================

set -e  # Exit on error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}  Homefy Development Setup${NC}"
echo -e "${GREEN}========================================${NC}"
echo ""

# ============================================================================
# Check Prerequisites
# ============================================================================
echo -e "${YELLOW}Checking prerequisites...${NC}"

# Check Docker
if ! command -v docker &> /dev/null; then
    echo -e "${RED}Error: Docker is not installed${NC}"
    echo "Please install Docker Desktop from https://www.docker.com/products/docker-desktop"
    exit 1
fi
echo -e "${GREEN}✓ Docker found${NC}"

# Check Docker Compose
if ! command -v docker-compose &> /dev/null; then
    echo -e "${RED}Error: Docker Compose is not installed${NC}"
    echo "Please install Docker Compose"
    exit 1
fi
echo -e "${GREEN}✓ Docker Compose found${NC}"

# Check Node.js
if ! command -v node &> /dev/null; then
    echo -e "${RED}Error: Node.js is not installed${NC}"
    echo "Please install Node.js 18+ from https://nodejs.org"
    exit 1
fi
NODE_VERSION=$(node -v | cut -d'v' -f2 | cut -d'.' -f1)
if [ "$NODE_VERSION" -lt 18 ]; then
    echo -e "${RED}Error: Node.js version must be 18 or higher${NC}"
    exit 1
fi
echo -e "${GREEN}✓ Node.js $(node -v) found${NC}"

# Check Python
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}Error: Python 3 is not installed${NC}"
    echo "Please install Python 3.11+ from https://www.python.org"
    exit 1
fi
PYTHON_VERSION=$(python3 --version | cut -d' ' -f2 | cut -d'.' -f1,2)
echo -e "${GREEN}✓ Python $PYTHON_VERSION found${NC}"

# ============================================================================
# Create .env file
# ============================================================================
echo ""
echo -e "${YELLOW}Setting up environment variables...${NC}"

if [ ! -f .env ]; then
    cp .env.example .env
    echo -e "${GREEN}✓ Created .env file from .env.example${NC}"
    echo -e "${YELLOW}  Please update .env with your actual configuration${NC}"

    # Generate secret keys
    SECRET_KEY=$(python3 -c "import secrets; print(secrets.token_urlsafe(32))")
    JWT_SECRET_KEY=$(python3 -c "import secrets; print(secrets.token_urlsafe(32))")

    # Update .env with generated keys (macOS compatible)
    if [[ "$OSTYPE" == "darwin"* ]]; then
        sed -i '' "s|your_super_secret_key_here_change_this_in_production|$SECRET_KEY|g" .env
        sed -i '' "s|your_jwt_secret_key_here_change_this_in_production|$JWT_SECRET_KEY|g" .env
    else
        sed -i "s|your_super_secret_key_here_change_this_in_production|$SECRET_KEY|g" .env
        sed -i "s|your_jwt_secret_key_here_change_this_in_production|$JWT_SECRET_KEY|g" .env
    fi

    echo -e "${GREEN}✓ Generated SECRET_KEY and JWT_SECRET_KEY${NC}"
else
    echo -e "${GREEN}✓ .env file already exists${NC}"
fi

# ============================================================================
# Install Backend Dependencies
# ============================================================================
echo ""
echo -e "${YELLOW}Installing backend dependencies...${NC}"

if [ -f backend/requirements.txt ]; then
    cd backend

    # Create virtual environment if it doesn't exist
    if [ ! -d venv ]; then
        python3 -m venv venv
        echo -e "${GREEN}✓ Created Python virtual environment${NC}"
    fi

    # Activate virtual environment
    source venv/bin/activate

    # Install dependencies
    pip install --upgrade pip
    pip install -r requirements.txt

    if [ -f requirements-dev.txt ]; then
        pip install -r requirements-dev.txt
    fi

    echo -e "${GREEN}✓ Backend dependencies installed${NC}"

    deactivate
    cd ..
else
    echo -e "${YELLOW}⚠ backend/requirements.txt not found, skipping${NC}"
fi

# ============================================================================
# Install Frontend Dependencies
# ============================================================================
echo ""
echo -e "${YELLOW}Installing frontend dependencies...${NC}"

if [ -f frontend/package.json ]; then
    cd frontend
    npm install
    echo -e "${GREEN}✓ Frontend dependencies installed${NC}"
    cd ..
else
    echo -e "${YELLOW}⚠ frontend/package.json not found, skipping${NC}"
fi

# ============================================================================
# Pull Docker Images
# ============================================================================
echo ""
echo -e "${YELLOW}Pulling Docker images...${NC}"
docker-compose pull
echo -e "${GREEN}✓ Docker images pulled${NC}"

# ============================================================================
# Build Docker Images
# ============================================================================
echo ""
echo -e "${YELLOW}Building Docker images...${NC}"
docker-compose build
echo -e "${GREEN}✓ Docker images built${NC}"

# ============================================================================
# Setup Git Hooks (Optional)
# ============================================================================
echo ""
echo -e "${YELLOW}Setting up Git hooks...${NC}"

if [ -d .git ]; then
    # Create pre-commit hook
    cat > .git/hooks/pre-commit << 'EOF'
#!/bin/bash
# Run linters before commit
echo "Running pre-commit checks..."

# Backend linting
if [ -d backend ]; then
    cd backend
    if [ -f venv/bin/activate ]; then
        source venv/bin/activate
        black --check . || exit 1
        flake8 . || exit 1
        deactivate
    fi
    cd ..
fi

# Frontend linting
if [ -d frontend ]; then
    cd frontend
    npm run lint || exit 1
    cd ..
fi

echo "Pre-commit checks passed!"
EOF
    chmod +x .git/hooks/pre-commit
    echo -e "${GREEN}✓ Git hooks configured${NC}"
else
    echo -e "${YELLOW}⚠ Not a git repository, skipping git hooks${NC}"
fi

# ============================================================================
# Final Instructions
# ============================================================================
echo ""
echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}  Setup Complete!${NC}"
echo -e "${GREEN}========================================${NC}"
echo ""
echo -e "Next steps:"
echo -e "  1. Update .env file with your configuration"
echo -e "     ${YELLOW}Required: SUPABASE_URL, SUPABASE_KEY${NC}"
echo -e "     ${YELLOW}Optional: CLAUDE_API_KEY or configure Ollama${NC}"
echo ""
echo -e "  2. Start the development environment:"
echo -e "     ${GREEN}./scripts/dev.sh${NC}"
echo ""
echo -e "  3. Access the application:"
echo -e "     Frontend: ${GREEN}http://localhost:3000${NC}"
echo -e "     Backend:  ${GREEN}http://localhost:8000${NC}"
echo -e "     API Docs: ${GREEN}http://localhost:8000/docs${NC}"
echo ""
echo -e "  4. View logs:"
echo -e "     ${GREEN}docker-compose logs -f${NC}"
echo ""
echo -e "For more information, see ${GREEN}INFRASTRUCTURE_SETUP.md${NC}"
echo ""
