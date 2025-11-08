# Homefy Infrastructure Setup Guide

**Version:** 1.0
**Last Updated:** 2025-11-08
**Target Audience:** Developers, DevOps Engineers

---

## Table of Contents

1. [Overview](#overview)
2. [Prerequisites](#prerequisites)
3. [Local Development Setup](#local-development-setup)
4. [Environment Configuration](#environment-configuration)
5. [Database Setup](#database-setup)
6. [Docker Configuration](#docker-configuration)
7. [Running the Application](#running-the-application)
8. [Common Tasks](#common-tasks)
9. [Troubleshooting](#troubleshooting)

---

## Overview

Homefy uses a modern containerized architecture with:

- **Backend:** FastAPI (Python 3.11+)
- **Frontend:** Next.js 14 (Node.js 18+)
- **Database:** PostgreSQL 15 with pgvector extension
- **Cache:** Redis 7
- **Deployment:** Railway (backend) + Vercel (frontend)

### Architecture Diagram

```
┌─────────────┐     ┌─────────────┐     ┌──────────────┐
│   Next.js   │────►│   FastAPI   │────►│ PostgreSQL   │
│  Frontend   │     │   Backend   │     │  + pgvector  │
│  (Port 3000)│     │  (Port 8000)│     │  (Port 5432) │
└─────────────┘     └─────────────┘     └──────────────┘
                            │
                            ▼
                    ┌──────────────┐
                    │    Redis     │
                    │  (Port 6379) │
                    └──────────────┘
```

---

## Prerequisites

### Required Software

1. **Docker Desktop** (Latest version)
   - Download: https://www.docker.com/products/docker-desktop
   - Includes Docker Engine and Docker Compose
   - Minimum: 4GB RAM, 20GB disk space

2. **Node.js** (v18 or higher)
   - Download: https://nodejs.org
   - Verify: `node --version`

3. **Python** (v3.11 or higher)
   - Download: https://www.python.org
   - Verify: `python3 --version`

4. **Git**
   - Download: https://git-scm.com
   - Verify: `git --version`

### Optional Tools

- **VS Code** with extensions:
  - Docker
  - Python
  - ESLint
  - Prettier
- **Postman** or **Insomnia** for API testing
- **pgAdmin** or **TablePlus** for database management

### External Services

You'll need accounts for:

1. **Supabase** (Free tier)
   - Sign up: https://supabase.com
   - Used for: Document file storage
   - Get: Project URL and API keys

2. **Anthropic Claude** (Optional, for AI features)
   - Sign up: https://console.anthropic.com
   - Get: API key
   - Alternative: Use Ollama locally (free)

3. **Sentry** (Optional, for error tracking)
   - Sign up: https://sentry.io
   - Get: DSN key

---

## Local Development Setup

### Quick Start (5 minutes)

```bash
# 1. Clone the repository
git clone <repository-url>
cd homefyproject

# 2. Run the setup script
./scripts/setup.sh

# 3. Update .env with your credentials
# Edit .env and add your Supabase credentials

# 4. Start the development environment
./scripts/dev.sh

# 5. Access the application
# Frontend: http://localhost:3000
# Backend:  http://localhost:8000/docs
```

### Detailed Setup Steps

#### Step 1: Clone and Setup

```bash
# Clone repository
git clone <repository-url>
cd homefyproject

# Run setup script
./scripts/setup.sh
```

The setup script will:
- Check all prerequisites
- Create `.env` file from template
- Generate secure secret keys
- Install backend Python dependencies
- Install frontend Node.js dependencies
- Pull and build Docker images
- Configure Git hooks

#### Step 2: Configure Environment Variables

Edit the `.env` file and update these required values:

```bash
# Required: Supabase Configuration
SUPABASE_URL=https://xxxxx.supabase.co
SUPABASE_KEY=your_service_key_here
SUPABASE_ANON_KEY=your_anon_key_here

# Required: AI Provider (choose one)
# Option 1: Use Ollama locally (free)
AI_PROVIDER=ollama
OLLAMA_BASE_URL=http://localhost:11434

# Option 2: Use Claude API
AI_PROVIDER=claude
CLAUDE_API_KEY=sk-ant-xxxxx

# Optional: Error tracking
SENTRY_DSN=https://xxxxx@sentry.io/xxxxx
```

**Getting Supabase Credentials:**

1. Go to https://app.supabase.com
2. Create a new project (free tier)
3. Go to Settings > API
4. Copy:
   - Project URL → `SUPABASE_URL`
   - `service_role` key → `SUPABASE_KEY`
   - `anon` key → `SUPABASE_ANON_KEY`

**Setting up Ollama (Optional):**

```bash
# Install Ollama
curl https://ollama.ai/install.sh | sh

# Pull vision model
ollama pull llama3.2-vision

# Verify it's running
curl http://localhost:11434/api/tags
```

#### Step 3: Start Development Environment

```bash
# Start all services
./scripts/dev.sh

# Or with options:
./scripts/dev.sh --build      # Rebuild images first
./scripts/dev.sh --logs       # Follow logs after starting
```

#### Step 4: Verify Services

The script will wait for all services to be ready. You should see:

```
✓ PostgreSQL: Ready
✓ Redis:      Ready
✓ Backend:    Ready
✓ Frontend:   Ready

Services:
  Frontend:     http://localhost:3000
  Backend:      http://localhost:8000
  API Docs:     http://localhost:8000/docs
```

#### Step 5: Load Sample Data (Optional)

```bash
# Load test users and sample data
./scripts/seed-data.sh
```

This creates:
- Test user: `demo@homefy.app` / `password123`
- Sample household with documents, tasks, and expenses

---

## Environment Configuration

### Environment Variables Reference

#### Backend (.env)

```bash
# Database
DATABASE_URL=postgresql://user:pass@host:port/db

# Redis
REDIS_URL=redis://host:port/db

# Security
SECRET_KEY=<generated-by-setup-script>
JWT_SECRET_KEY=<generated-by-setup-script>
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7

# Storage
SUPABASE_URL=https://xxxxx.supabase.co
SUPABASE_KEY=your_key
SUPABASE_BUCKET_NAME=homefy-documents

# AI Provider
AI_PROVIDER=ollama|claude|openai
OLLAMA_BASE_URL=http://localhost:11434
CLAUDE_API_KEY=sk-ant-xxxxx
OPENAI_API_KEY=sk-xxxxx

# Application
ENVIRONMENT=development|production
DEBUG=true|false

# Monitoring
SENTRY_DSN=https://xxxxx@sentry.io/xxxxx
SENTRY_ENVIRONMENT=development

# CORS
CORS_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
```

#### Frontend (.env.local)

```bash
# API Configuration
NEXT_PUBLIC_API_URL=http://localhost:8000

# Supabase (for client-side uploads)
NEXT_PUBLIC_SUPABASE_URL=https://xxxxx.supabase.co
NEXT_PUBLIC_SUPABASE_ANON_KEY=your_anon_key

# Monitoring
NEXT_PUBLIC_SENTRY_DSN=https://xxxxx@sentry.io/xxxxx
```

### Security Best Practices

1. **Never commit `.env` to version control**
   - `.env` is in `.gitignore`
   - Use `.env.example` as template

2. **Generate strong secrets**
   ```bash
   python3 -c "import secrets; print(secrets.token_urlsafe(32))"
   ```

3. **Rotate secrets regularly**
   - JWT secrets: Every 90 days
   - API keys: When compromised

4. **Use different secrets per environment**
   - Development, staging, and production should have unique keys

---

## Database Setup

### Database Schema

The database is automatically initialized with `/backend/init.sql`:

- **17 tables:** Users, households, documents, tasks, expenses, etc.
- **40+ indexes:** Optimized for query performance
- **3 views:** Common query patterns
- **Extensions:** uuid-ossp, pgvector
- **Seed data:** Categories for documents, tasks, and expenses

### Database Management

#### Accessing PostgreSQL

```bash
# Using Docker Compose
docker-compose exec postgres psql -U homefy -d homefy_db

# Using psql directly
psql -h localhost -U homefy -d homefy_db

# Using GUI tools
# Host:     localhost
# Port:     5432
# Database: homefy_db
# User:     homefy
# Password: (from .env POSTGRES_PASSWORD)
```

#### Common Database Commands

```sql
-- List all tables
\dt

-- Describe a table
\d users

-- Count records
SELECT COUNT(*) FROM users;

-- View categories
SELECT * FROM document_categories;

-- View recent documents
SELECT * FROM v_active_documents ORDER BY uploaded_at DESC LIMIT 10;
```

#### Resetting Database

```bash
# WARNING: Deletes all data!
./scripts/reset-db.sh

# Without confirmation prompt
./scripts/reset-db.sh --no-confirm
```

#### Backing Up Database

```bash
# Create backup
docker-compose exec -T postgres pg_dump -U homefy homefy_db > backup.sql

# Restore backup
docker-compose exec -T postgres psql -U homefy -d homefy_db < backup.sql
```

#### Running Migrations (Future)

```bash
# When using Alembic for migrations
cd backend
source venv/bin/activate

# Generate migration
alembic revision --autogenerate -m "Description"

# Apply migration
alembic upgrade head

# Rollback migration
alembic downgrade -1
```

---

## Docker Configuration

### Docker Compose Services

```yaml
services:
  postgres:   # PostgreSQL + pgvector
  redis:      # Redis cache
  backend:    # FastAPI application
  frontend:   # Next.js application
```

### Docker Commands Reference

```bash
# Start services
docker-compose up -d

# Stop services
docker-compose down

# View logs
docker-compose logs -f
docker-compose logs -f backend
docker-compose logs -f frontend

# Rebuild services
docker-compose build
docker-compose build backend

# Restart services
docker-compose restart
docker-compose restart backend

# Execute commands in container
docker-compose exec backend bash
docker-compose exec postgres psql -U homefy

# View resource usage
docker-compose stats

# Clean up
docker-compose down -v  # Remove volumes (WARNING: deletes data)
docker system prune -a  # Clean up unused Docker resources
```

### Development vs Production Dockerfiles

#### Development (Dockerfile.dev)
- Hot-reload enabled
- Debug tools included
- Mounted volumes for code
- Verbose logging

#### Production (Dockerfile)
- Multi-stage build
- Optimized image size
- Security hardening
- Production-ready server (Gunicorn)

### Docker Best Practices

1. **Use .dockerignore**
   - Excludes unnecessary files from build context
   - Faster builds

2. **Layer caching**
   - Copy requirements first
   - Install dependencies
   - Copy source code last

3. **Multi-stage builds**
   - Smaller final images
   - Separation of build and runtime

4. **Health checks**
   - All services have health checks
   - Docker can auto-restart unhealthy containers

---

## Running the Application

### Development Mode

```bash
# Start all services
./scripts/dev.sh

# Or manually
docker-compose up -d

# Follow logs
docker-compose logs -f
```

### Accessing Services

- **Frontend:** http://localhost:3000
- **Backend API:** http://localhost:8000
- **API Documentation:** http://localhost:8000/docs
- **API Redoc:** http://localhost:8000/redoc
- **PostgreSQL:** localhost:5432
- **Redis:** localhost:6379

### Testing the Backend

```bash
# Using the interactive API docs
open http://localhost:8000/docs

# Using curl
curl http://localhost:8000/health

# Register a user
curl -X POST http://localhost:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "password123",
    "full_name": "Test User"
  }'
```

### Testing the Frontend

```bash
# Frontend should be accessible at:
open http://localhost:3000

# Hot reload is enabled - edit files and see changes instantly
```

### Running Tests

#### Backend Tests

```bash
# Inside backend directory
cd backend
source venv/bin/activate

# Run all tests
pytest

# Run with coverage
pytest --cov=app --cov-report=html

# Run specific test file
pytest tests/test_auth.py

# Run with verbose output
pytest -v
```

#### Frontend Tests

```bash
# Inside frontend directory
cd frontend

# Run unit tests
npm test

# Run with coverage
npm test -- --coverage

# Run E2E tests (Playwright)
npm run test:e2e

# Run linter
npm run lint

# Run type check
npm run type-check
```

---

## Common Tasks

### Adding a New Dependency

#### Backend (Python)

```bash
cd backend
source venv/bin/activate

# Install package
pip install package-name

# Update requirements
pip freeze > requirements.txt

# Rebuild Docker image
docker-compose build backend
```

#### Frontend (Node.js)

```bash
cd frontend

# Install package
npm install package-name

# Rebuild Docker image
docker-compose build frontend
```

### Viewing Logs

```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f backend
docker-compose logs -f frontend

# Last 100 lines
docker-compose logs --tail=100 backend

# Since timestamp
docker-compose logs --since 2024-01-01T00:00:00 backend
```

### Inspecting Containers

```bash
# List running containers
docker-compose ps

# Execute shell in container
docker-compose exec backend bash
docker-compose exec frontend sh

# Inspect container
docker inspect homefy-backend

# View container processes
docker-compose top
```

### Database Operations

```bash
# Reset database
./scripts/reset-db.sh

# Load sample data
./scripts/seed-data.sh

# Backup database
docker-compose exec -T postgres pg_dump -U homefy homefy_db > backup_$(date +%Y%m%d).sql

# Connect to database
docker-compose exec postgres psql -U homefy -d homefy_db
```

### Cleaning Up

```bash
# Stop services
docker-compose down

# Remove volumes (WARNING: deletes data)
docker-compose down -v

# Remove images
docker-compose down --rmi all

# Clean up Docker system
docker system prune -a --volumes
```

---

## Troubleshooting

### Common Issues

#### 1. Port Already in Use

**Error:** `Bind for 0.0.0.0:3000 failed: port is already allocated`

**Solution:**
```bash
# Find process using port
lsof -i :3000
# or
netstat -ano | grep :3000

# Kill the process
kill -9 <PID>

# Or change port in docker-compose.yml
```

#### 2. Database Connection Failed

**Error:** `could not connect to server: Connection refused`

**Solution:**
```bash
# Check if PostgreSQL is running
docker-compose ps postgres

# View PostgreSQL logs
docker-compose logs postgres

# Restart PostgreSQL
docker-compose restart postgres

# Verify connection
docker-compose exec postgres pg_isready -U homefy
```

#### 3. Backend Won't Start

**Error:** `ModuleNotFoundError: No module named 'app'`

**Solution:**
```bash
# Rebuild backend image
docker-compose build backend

# Check logs
docker-compose logs backend

# Verify requirements installed
docker-compose exec backend pip list
```

#### 4. Frontend Build Errors

**Error:** `Module not found` or `Cannot find module`

**Solution:**
```bash
# Clear node_modules and reinstall
cd frontend
rm -rf node_modules package-lock.json
npm install

# Rebuild frontend image
docker-compose build frontend

# Clear Next.js cache
rm -rf frontend/.next
```

#### 5. pgvector Extension Error

**Error:** `extension "pgvector" does not exist`

**Solution:**
```bash
# Use the correct image with pgvector
# Verify docker-compose.yml uses: ankane/pgvector:latest

# Recreate database
docker-compose down -v
docker-compose up -d postgres
```

#### 6. Supabase Upload Fails

**Error:** `Supabase authentication failed`

**Solution:**
```bash
# Verify credentials in .env
cat .env | grep SUPABASE

# Test credentials
curl https://YOUR_PROJECT.supabase.co/storage/v1/bucket \
  -H "Authorization: Bearer YOUR_SUPABASE_KEY"

# Check bucket exists in Supabase dashboard
```

### Performance Issues

#### Slow Database Queries

```bash
# Enable query logging
docker-compose exec postgres psql -U homefy -d homefy_db
ALTER SYSTEM SET log_statement = 'all';
SELECT pg_reload_conf();

# View slow queries
SELECT * FROM pg_stat_statements ORDER BY total_time DESC LIMIT 10;
```

#### High Memory Usage

```bash
# Check container resource usage
docker stats

# Limit container resources in docker-compose.yml
services:
  backend:
    deploy:
      resources:
        limits:
          memory: 512M
```

### Getting Help

1. **Check logs first:** `docker-compose logs -f`
2. **Verify services:** `docker-compose ps`
3. **Review documentation:** This file and `/architecture/`
4. **Search issues:** Check existing GitHub issues
5. **Ask for help:** Create detailed issue with:
   - Error message
   - Steps to reproduce
   - Environment info (`docker --version`, `node --version`)
   - Relevant logs

---

## Next Steps

After successful setup:

1. **Read the deployment guide:** `/DEPLOYMENT_GUIDE.md`
2. **Review architecture:** `/architecture/SYSTEM_ARCHITECTURE.md`
3. **Check API documentation:** http://localhost:8000/docs
4. **Start development:** `/WEEK_1_IMPLEMENTATION_GUIDE.md`

---

**Questions or Issues?**

- Check `/TROUBLESHOOTING.md` for detailed solutions
- Review `/architecture/` for system design
- Open an issue on GitHub with detailed information

Happy coding!
