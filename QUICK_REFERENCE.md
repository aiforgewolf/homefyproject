# Homefy Quick Reference Card

**Version:** 1.0 | **Date:** 2025-11-08

---

## Essential Commands

### First Time Setup
```bash
./scripts/setup.sh              # Run once after cloning
```

### Daily Development
```bash
./scripts/dev.sh                # Start all services
./scripts/dev.sh --logs         # Start and follow logs
docker-compose logs -f          # View logs
docker-compose down             # Stop all services
```

### Database Operations
```bash
./scripts/reset-db.sh           # Reset database (destructive!)
./scripts/seed-data.sh          # Load sample data
docker-compose exec postgres psql -U homefy -d homefy_db  # Connect to DB
```

### Service Access
- **Frontend:** http://localhost:3000
- **Backend API:** http://localhost:8000
- **API Docs:** http://localhost:8000/docs
- **PostgreSQL:** localhost:5432
- **Redis:** localhost:6379

### Test Accounts (after seed-data.sh)
- **Email:** demo@homefy.app
- **Password:** password123

---

## Troubleshooting One-Liners

```bash
# Port already in use
lsof -i :3000                   # Find process
kill -9 <PID>                   # Kill process

# Restart everything
docker-compose restart

# Rebuild everything
docker-compose down && docker-compose build && docker-compose up -d

# View backend logs
docker-compose logs -f backend

# View frontend logs  
docker-compose logs -f frontend

# Clean Docker completely
docker-compose down -v && docker system prune -a
```

---

## File Locations

### Configuration
- **Environment:** `.env`
- **Docker Compose:** `docker-compose.yml`
- **Backend Config:** `backend/railway.toml`
- **Frontend Config:** `frontend/vercel.json`

### Documentation
- **Setup Guide:** `INFRASTRUCTURE_SETUP.md`
- **Deployment:** `DEPLOYMENT_GUIDE.md`
- **Troubleshooting:** `TROUBLESHOOTING.md`
- **Architecture:** `architecture/SYSTEM_ARCHITECTURE.md`

### Scripts
- **Setup:** `scripts/setup.sh`
- **Development:** `scripts/dev.sh`
- **Reset DB:** `scripts/reset-db.sh`
- **Seed Data:** `scripts/seed-data.sh`

---

## CI/CD Workflows

### Automatic Triggers
- **Push to main:** Deploy to production
- **Pull request:** Run tests + create preview
- **All commits:** Lint + type check

### GitHub Secrets Required
- `RAILWAY_TOKEN`
- `VERCEL_TOKEN`
- `VERCEL_ORG_ID`
- `VERCEL_PROJECT_ID`

---

## Environment Variables (Critical)

### Required for Backend
```bash
DATABASE_URL=postgresql://...
SUPABASE_URL=https://...
SUPABASE_KEY=...
SECRET_KEY=...
JWT_SECRET_KEY=...
```

### Required for Frontend
```bash
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_SUPABASE_URL=https://...
NEXT_PUBLIC_SUPABASE_ANON_KEY=...
```

---

## Common Tasks

### Add Python Package
```bash
cd backend
source venv/bin/activate
pip install package-name
pip freeze > requirements.txt
docker-compose build backend
```

### Add NPM Package
```bash
cd frontend
npm install package-name
docker-compose build frontend
```

### Run Backend Tests
```bash
cd backend
source venv/bin/activate
pytest
pytest --cov=app
```

### Run Frontend Tests
```bash
cd frontend
npm test
npm run lint
npm run type-check
```

### Database Backup
```bash
docker-compose exec -T postgres pg_dump -U homefy homefy_db > backup.sql
```

### Database Restore
```bash
docker-compose exec -T postgres psql -U homefy -d homefy_db < backup.sql
```

---

## Deployment Commands

### Backend (Railway)
```bash
railway login
railway up
railway logs
```

### Frontend (Vercel)
```bash
vercel
vercel --prod
vercel logs
```

---

## Health Check Endpoints

```bash
# Backend health
curl http://localhost:8000/health

# Database connection
docker-compose exec postgres pg_isready -U homefy

# Redis connection
docker-compose exec redis redis-cli ping
```

---

## Getting Help

1. **Check logs:** `docker-compose logs -f`
2. **Read docs:** See documentation files listed above
3. **Search issues:** Check GitHub issues
4. **Create issue:** Include logs, error message, steps to reproduce

---

## Emergency Procedures

### Backend is Down
```bash
docker-compose logs backend
docker-compose restart backend
# If fails: docker-compose build backend && docker-compose up -d backend
```

### Frontend Won't Start
```bash
docker-compose logs frontend
docker-compose restart frontend
# If fails: cd frontend && rm -rf .next && docker-compose restart frontend
```

### Database is Corrupted
```bash
docker-compose down
docker volume rm homefy_postgres_data
docker-compose up -d postgres
docker-compose exec -T postgres psql -U homefy -d homefy_db < backend/init.sql
```

### Complete Reset (DESTRUCTIVE)
```bash
docker-compose down -v
rm -rf backend/venv frontend/node_modules frontend/.next
./scripts/setup.sh
./scripts/dev.sh
```

---

**Remember:** Most issues are fixed by reading logs and checking configuration!

**Quick Help:** `docker-compose logs -f` | `docker-compose ps` | `docker stats`
