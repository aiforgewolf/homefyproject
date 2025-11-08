# Homefy Troubleshooting Guide

**Version:** 1.0
**Last Updated:** 2025-11-08
**Purpose:** Quick solutions to common development and deployment issues

---

## Table of Contents

1. [Quick Diagnostics](#quick-diagnostics)
2. [Docker Issues](#docker-issues)
3. [Database Issues](#database-issues)
4. [Backend Issues](#backend-issues)
5. [Frontend Issues](#frontend-issues)
6. [Deployment Issues](#deployment-issues)
7. [Performance Issues](#performance-issues)
8. [Security Issues](#security-issues)

---

## Quick Diagnostics

### Health Check Commands

Run these first to identify which service is failing:

```bash
# Check all services status
docker-compose ps

# Test backend health
curl http://localhost:8000/health

# Test frontend
curl http://localhost:3000

# Test database
docker-compose exec postgres pg_isready -U homefy

# Test Redis
docker-compose exec redis redis-cli ping

# View all logs
docker-compose logs --tail=50
```

### Common Quick Fixes

```bash
# Fix 1: Restart everything
docker-compose down && docker-compose up -d

# Fix 2: Rebuild everything
docker-compose down && docker-compose build && docker-compose up -d

# Fix 3: Reset database
./scripts/reset-db.sh

# Fix 4: Clean Docker
docker-compose down -v
docker system prune -a
docker-compose up -d --build
```

---

## Docker Issues

### Issue: Port Already in Use

**Error:**
```
Error starting userland proxy: listen tcp4 0.0.0.0:3000: bind: address already in use
```

**Solution:**

```bash
# Find process using the port
lsof -i :3000
# or on Linux
netstat -nlp | grep :3000

# Kill the process
kill -9 <PID>

# Or change port in docker-compose.yml
ports:
  - "3001:3000"  # Use different host port
```

### Issue: Docker Daemon Not Running

**Error:**
```
Cannot connect to the Docker daemon at unix:///var/run/docker.sock
```

**Solution:**

```bash
# macOS: Start Docker Desktop
open -a Docker

# Linux: Start Docker service
sudo systemctl start docker
sudo systemctl enable docker

# Verify Docker is running
docker info
```

### Issue: Out of Disk Space

**Error:**
```
no space left on device
```

**Solution:**

```bash
# Check Docker disk usage
docker system df

# Clean up unused resources
docker system prune -a --volumes

# Remove specific items
docker image prune -a
docker volume prune
docker container prune

# macOS: Increase Docker Desktop disk limit
# Docker Desktop → Settings → Resources → Disk image size
```

### Issue: Container Keeps Restarting

**Error:** Container shows "Restarting" status

**Solution:**

```bash
# View container logs
docker-compose logs <service-name>

# Check last 100 lines
docker-compose logs --tail=100 <service-name>

# Follow logs in real-time
docker-compose logs -f <service-name>

# Inspect container
docker inspect homefy-<service-name>

# Common causes:
# 1. Application crash on startup
# 2. Missing environment variables
# 3. Database not ready
# 4. Port already in use
```

### Issue: Slow Build Times

**Solution:**

```bash
# Use BuildKit for faster builds
export DOCKER_BUILDKIT=1
export COMPOSE_DOCKER_CLI_BUILD=1

# Clear build cache if needed
docker builder prune

# Use layer caching effectively
# - Copy requirements.txt first
# - Install dependencies
# - Copy source code last
```

---

## Database Issues

### Issue: Database Connection Failed

**Error:**
```
psycopg2.OperationalError: could not connect to server: Connection refused
```

**Solution:**

```bash
# 1. Check if PostgreSQL is running
docker-compose ps postgres

# 2. Check PostgreSQL logs
docker-compose logs postgres

# 3. Verify connection settings
echo $DATABASE_URL
# Should be: postgresql://homefy:password@postgres:5432/homefy_db

# 4. Test connection
docker-compose exec postgres psql -U homefy -d homefy_db

# 5. Restart PostgreSQL
docker-compose restart postgres

# 6. Recreate if needed
docker-compose down
docker-compose up -d postgres
```

### Issue: pgvector Extension Not Found

**Error:**
```
ERROR: extension "pgvector" does not exist
```

**Solution:**

```bash
# 1. Verify using correct image
# In docker-compose.yml:
# image: ankane/pgvector:latest

# 2. Recreate database with correct image
docker-compose down -v
docker-compose up -d postgres

# 3. Enable extension manually
docker-compose exec postgres psql -U homefy -d homefy_db
CREATE EXTENSION IF NOT EXISTS vector;
\dx  # List extensions

# 4. Re-run init.sql
docker-compose exec -T postgres psql -U homefy -d homefy_db < backend/init.sql
```

### Issue: Permission Denied on Tables

**Error:**
```
permission denied for table users
```

**Solution:**

```bash
# Grant permissions
docker-compose exec postgres psql -U homefy -d homefy_db << 'EOF'
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO homefy;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO homefy;
GRANT ALL PRIVILEGES ON ALL FUNCTIONS IN SCHEMA public TO homefy;
EOF
```

### Issue: Database Full / Disk Space

**Error:**
```
ERROR: could not extend file: No space left on device
```

**Solution:**

```bash
# 1. Check volume size
docker volume inspect homefy_postgres_data

# 2. Clean old data
docker-compose exec postgres psql -U homefy -d homefy_db
VACUUM FULL;

# 3. Backup and recreate
docker-compose exec -T postgres pg_dump -U homefy homefy_db > backup.sql
docker-compose down -v
docker-compose up -d postgres
docker-compose exec -T postgres psql -U homefy -d homefy_db < backup.sql
```

### Issue: Slow Queries

**Solution:**

```bash
# 1. Enable query logging
docker-compose exec postgres psql -U homefy -d homefy_db
ALTER SYSTEM SET log_statement = 'all';
ALTER SYSTEM SET log_min_duration_statement = 1000; -- Log queries > 1s
SELECT pg_reload_conf();

# 2. View slow queries
SELECT query, calls, total_time, mean_time
FROM pg_stat_statements
ORDER BY total_time DESC
LIMIT 10;

# 3. Analyze tables
ANALYZE;

# 4. Check missing indexes
SELECT schemaname, tablename, attname, n_distinct, correlation
FROM pg_stats
WHERE schemaname = 'public'
  AND n_distinct > 100
  AND correlation < 0.1;
```

### Issue: Connection Pool Exhausted

**Error:**
```
FATAL: sorry, too many clients already
```

**Solution:**

```bash
# 1. Check current connections
docker-compose exec postgres psql -U homefy -d homefy_db
SELECT count(*) FROM pg_stat_activity;

# 2. Kill idle connections
SELECT pg_terminate_backend(pid)
FROM pg_stat_activity
WHERE state = 'idle'
  AND state_change < NOW() - INTERVAL '10 minutes';

# 3. Increase max_connections (temporary)
ALTER SYSTEM SET max_connections = 50;
SELECT pg_reload_conf();

# 4. Implement connection pooling in backend
# Use SQLAlchemy pool settings:
# pool_size=5, max_overflow=10
```

---

## Backend Issues

### Issue: Module Not Found

**Error:**
```
ModuleNotFoundError: No module named 'app'
```

**Solution:**

```bash
# 1. Rebuild backend image
docker-compose build backend

# 2. Check if requirements installed
docker-compose exec backend pip list

# 3. Install missing package
docker-compose exec backend pip install <package-name>

# 4. Update requirements.txt
cd backend
pip freeze > requirements.txt
docker-compose build backend
```

### Issue: Import Error / Circular Imports

**Error:**
```
ImportError: cannot import name 'X' from partially initialized module 'Y'
```

**Solution:**

```python
# 1. Check import order in __init__.py files

# 2. Use TYPE_CHECKING for type hints
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models import User

# 3. Move imports inside functions if needed
def get_user():
    from app.models import User
    return User.query.first()

# 4. Review dependency graph
# Ensure no circular dependencies
```

### Issue: 500 Internal Server Error

**Solution:**

```bash
# 1. Check backend logs
docker-compose logs backend

# 2. Enable debug mode (development only)
# In .env:
DEBUG=true
docker-compose restart backend

# 3. Check Sentry for detailed error
# https://sentry.io

# 4. Test endpoint directly
curl -v http://localhost:8000/api/your-endpoint

# 5. Common causes:
# - Database connection failed
# - Missing environment variable
# - Unhandled exception
# - Invalid data format
```

### Issue: JWT Token Invalid

**Error:**
```
Could not validate credentials
```

**Solution:**

```bash
# 1. Check JWT_SECRET_KEY matches
echo $JWT_SECRET_KEY

# 2. Verify token not expired
# Check token at https://jwt.io

# 3. Clear tokens and re-login
# Delete access_token from localStorage
# Use /api/auth/logout endpoint

# 4. Regenerate secret (will invalidate all tokens)
python3 -c "import secrets; print(secrets.token_urlsafe(32))"
# Update .env and restart
```

### Issue: Supabase Upload Fails

**Error:**
```
StorageException: Invalid API key
```

**Solution:**

```bash
# 1. Verify credentials
echo $SUPABASE_URL
echo $SUPABASE_KEY

# 2. Test Supabase connection
curl https://YOUR_PROJECT.supabase.co/storage/v1/bucket \
  -H "Authorization: Bearer YOUR_SERVICE_KEY"

# 3. Check bucket exists
# Go to Supabase Dashboard → Storage
# Create bucket: homefy-documents
# Make it public or private as needed

# 4. Verify permissions
# Check bucket policies in Supabase
```

### Issue: Slow API Response

**Solution:**

```bash
# 1. Enable profiling
# Add to endpoint:
import time
start = time.time()
# ... your code ...
print(f"Took {time.time() - start:.2f}s")

# 2. Check database query performance
# Enable query logging (see Database Issues)

# 3. Add caching
from functools import lru_cache

@lru_cache(maxsize=128)
def expensive_function():
    # ...

# 4. Use async/await properly
# Ensure all I/O operations are async

# 5. Add indices to database
# See database schema for recommended indices
```

---

## Frontend Issues

### Issue: Module Not Found (Frontend)

**Error:**
```
Module not found: Can't resolve 'xyz'
```

**Solution:**

```bash
# 1. Clear cache and reinstall
cd frontend
rm -rf node_modules package-lock.json .next
npm install

# 2. Rebuild Docker image
docker-compose build frontend

# 3. Check import path
# Use relative paths or alias (@/ for src/)

# 4. Restart dev server
docker-compose restart frontend
```

### Issue: Hydration Error

**Error:**
```
Hydration failed because the initial UI does not match what was rendered on the server
```

**Solution:**

```jsx
// 1. Ensure server and client render same content

// 2. Use useEffect for client-only code
useEffect(() => {
  // This only runs on client
}, []);

// 3. Disable SSR for problematic components
const DynamicComponent = dynamic(
  () => import('./Component'),
  { ssr: false }
);

// 4. Check for browser-only APIs
if (typeof window !== 'undefined') {
  // Browser-only code
}

// 5. Verify data fetching is consistent
```

### Issue: API Connection Failed

**Error:**
```
Network Error / Failed to fetch
```

**Solution:**

```bash
# 1. Check NEXT_PUBLIC_API_URL
echo $NEXT_PUBLIC_API_URL
# Should match backend URL

# 2. Test backend is accessible
curl http://localhost:8000/health

# 3. Check CORS configuration
# Backend should allow frontend origin

# 4. Verify in browser console
# Network tab → Check request details

# 5. Test with curl
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"test"}'
```

### Issue: Build Fails

**Error:**
```
Build failed with errors
```

**Solution:**

```bash
# 1. Check build logs
docker-compose logs frontend

# 2. Run type check
cd frontend
npm run type-check

# 3. Run linter
npm run lint

# 4. Fix common issues:
# - Missing dependencies
# - Type errors
# - Import errors
# - Syntax errors

# 5. Clear cache
rm -rf .next
npm run build
```

### Issue: Slow Page Load

**Solution:**

```bash
# 1. Analyze bundle size
cd frontend
npm run analyze

# 2. Use dynamic imports
const HeavyComponent = dynamic(() => import('./Heavy'));

# 3. Optimize images
# Use Next.js Image component
import Image from 'next/image';

# 4. Enable code splitting
# Next.js does this automatically for pages

# 5. Use production build
npm run build
npm start
```

---

## Deployment Issues

### Issue: Railway Deploy Fails

**Error:** Build fails on Railway

**Solution:**

```bash
# 1. Check Railway logs
railway logs

# 2. Verify Dockerfile syntax
# Test build locally:
cd backend
docker build -t test-backend .

# 3. Check environment variables
railway variables

# 4. Verify build settings
# Should use Dockerfile, not Nixpacks

# 5. Check resource limits
# Free tier: 512MB RAM, 1GB disk
```

### Issue: Vercel Deploy Fails

**Error:** Build fails on Vercel

**Solution:**

```bash
# 1. Check Vercel logs
vercel logs

# 2. Verify build locally
cd frontend
npm run build

# 3. Check environment variables
# Vercel Dashboard → Settings → Environment Variables

# 4. Verify build settings
# Framework: Next.js
# Root Directory: frontend
# Build Command: npm run build

# 5. Check deployment status
vercel inspect <deployment-url>
```

### Issue: Database Migration Failed

**Error:** Schema changes not applied

**Solution:**

```bash
# 1. Connect to production database
railway connect postgres

# 2. Check current schema
\dt

# 3. Backup first!
pg_dump homefy_db > backup_before_migration.sql

# 4. Run migration
\i backend/migrations/001_add_table.sql

# 5. Verify changes
SELECT * FROM new_table LIMIT 1;

# 6. If failed, rollback
psql homefy_db < backup_before_migration.sql
```

### Issue: Environment Variables Not Loaded

**Error:** Variables undefined in production

**Solution:**

```bash
# Railway:
# 1. Go to project → Variables
# 2. Add/update variables
# 3. Redeploy

# Vercel:
# 1. Project → Settings → Environment Variables
# 2. Ensure added to correct environment (Production/Preview)
# 3. Redeploy

# Verify:
# Check runtime logs for variable values
```

---

## Performance Issues

### Issue: High Memory Usage

**Solution:**

```bash
# 1. Monitor usage
docker stats

# 2. Check for memory leaks
# Backend: Use memory profiler
pip install memory_profiler
# Add @profile decorator

# 3. Optimize Docker images
# Use multi-stage builds
# Clean up in same layer

# 4. Set memory limits
services:
  backend:
    deploy:
      resources:
        limits:
          memory: 512M

# 5. Restart services periodically
# Railway/Vercel auto-restart
```

### Issue: Slow Database Queries

**Solution:**

```sql
-- 1. Enable query statistics
CREATE EXTENSION IF NOT EXISTS pg_stat_statements;

-- 2. Find slow queries
SELECT query, calls, total_time, mean_time
FROM pg_stat_statements
ORDER BY mean_time DESC
LIMIT 10;

-- 3. Explain query plan
EXPLAIN ANALYZE SELECT * FROM documents WHERE household_id = 'xxx';

-- 4. Add missing indexes
CREATE INDEX idx_table_column ON table(column);

-- 5. Optimize query
-- Use JOINs instead of subqueries
-- Limit result set
-- Use prepared statements
```

### Issue: High CPU Usage

**Solution:**

```bash
# 1. Identify process
docker stats

# 2. Profile application
# Python: cProfile
# Node: node --prof

# 3. Optimize code
# Reduce loops
# Cache results
# Use async/await

# 4. Scale horizontally
# Add more instances (Railway Pro)

# 5. Use CDN
# Offload static assets to Vercel edge
```

---

## Security Issues

### Issue: CORS Error

**Error:**
```
Access to fetch blocked by CORS policy
```

**Solution:**

```python
# Backend: Update CORS settings
# In app/main.py

origins = [
    "http://localhost:3000",
    "https://homefy-app.vercel.app",
    "https://*.vercel.app",  # Preview deployments
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### Issue: Unauthorized Access

**Error:**
```
401 Unauthorized
```

**Solution:**

```bash
# 1. Check token in request
# Browser DevTools → Network → Headers
# Should have: Authorization: Bearer <token>

# 2. Verify token not expired
# Decode at https://jwt.io
# Check 'exp' claim

# 3. Check JWT_SECRET_KEY matches
# Backend and frontend must use same secret

# 4. Clear tokens and re-login
localStorage.removeItem('access_token');
# Login again
```

### Issue: SQL Injection Vulnerability

**Solution:**

```python
# NEVER do this:
query = f"SELECT * FROM users WHERE email = '{email}'"

# ALWAYS use parameterized queries:
query = "SELECT * FROM users WHERE email = :email"
result = db.execute(query, {"email": email})

# Or use ORM (SQLAlchemy):
user = db.query(User).filter(User.email == email).first()
```

### Issue: XSS Vulnerability

**Solution:**

```jsx
// React auto-escapes, but be careful with:

// NEVER use dangerouslySetInnerHTML with user input
// DO sanitize if needed:
import DOMPurify from 'dompurify';

const clean = DOMPurify.sanitize(dirty);
<div dangerouslySetInnerHTML={{ __html: clean }} />

// Set CSP headers
// In next.config.js:
headers: {
  'Content-Security-Policy': "default-src 'self'"
}
```

---

## Getting More Help

### Self-Service Resources

1. **Check logs first**
   ```bash
   docker-compose logs -f
   docker-compose logs backend
   docker-compose logs frontend
   ```

2. **Review documentation**
   - `/architecture/SYSTEM_ARCHITECTURE.md`
   - `/INFRASTRUCTURE_SETUP.md`
   - `/DEPLOYMENT_GUIDE.md`

3. **Search existing issues**
   - GitHub issues
   - Stack Overflow
   - Platform documentation

### Create Support Ticket

Include this information:

```markdown
**Environment:**
- OS: macOS/Windows/Linux
- Docker version: `docker --version`
- Node version: `node --version`
- Python version: `python3 --version`

**Issue:**
- Clear description
- Steps to reproduce
- Expected vs actual behavior

**Logs:**
```
Paste relevant logs here
```

**Screenshots:**
Attach if applicable
```

### Emergency Contacts

**Production Issues:**
1. Check health endpoints
2. Review monitoring (Sentry)
3. Check platform status pages
4. Implement rollback if needed
5. Document incident for post-mortem

---

**Remember:** Most issues can be solved by reading logs carefully and checking configuration. Take your time to understand the error before making changes.

Happy troubleshooting!
