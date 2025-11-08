# Homefy Deployment Guide

**Version:** 1.0
**Last Updated:** 2025-11-08
**Target Platforms:** Railway (Backend) + Vercel (Frontend)

---

## Table of Contents

1. [Overview](#overview)
2. [Prerequisites](#prerequisites)
3. [Deployment Architecture](#deployment-architecture)
4. [Railway Deployment (Backend)](#railway-deployment-backend)
5. [Vercel Deployment (Frontend)](#vercel-deployment-frontend)
6. [Environment Variables Setup](#environment-variables-setup)
7. [Database Migration](#database-migration)
8. [CI/CD Setup](#cicd-setup)
9. [Monitoring and Logging](#monitoring-and-logging)
10. [Rollback Procedures](#rollback-procedures)

---

## Overview

Homefy uses a modern JAMstack deployment strategy:

- **Backend + Database:** Railway (all-in-one platform)
- **Frontend:** Vercel (optimized for Next.js)
- **Storage:** Supabase (file storage)
- **Monitoring:** Sentry (error tracking)
- **CI/CD:** GitHub Actions

### Cost Estimate

**Free Tier (POC - 50-100 users):**
- Railway: $0 (500 hours/month)
- Vercel: $0 (unlimited deployments)
- Supabase: $0 (1GB storage, 50GB bandwidth)
- **Total: $0/month**

**Paid Tier (Production - 1K-10K users):**
- Railway: ~$20/month (Hobby plan)
- Vercel: $0-20/month (Pro if needed)
- Supabase: $25/month (Pro plan)
- Claude API: ~$10-50/month (usage-based)
- **Total: ~$55-115/month**

---

## Prerequisites

### Required Accounts

1. **GitHub Account**
   - Repository must be on GitHub
   - GitHub Actions enabled

2. **Railway Account**
   - Sign up: https://railway.app
   - Link GitHub account
   - Free tier: 500 hours/month

3. **Vercel Account**
   - Sign up: https://vercel.com
   - Link GitHub account
   - Free tier: Unlimited deployments

4. **Supabase Account**
   - Sign up: https://supabase.com
   - Create project
   - Create storage bucket: `homefy-documents`

5. **Sentry Account** (Optional)
   - Sign up: https://sentry.io
   - Create new project
   - Get DSN key

### Required Tools

- Git CLI
- Railway CLI (optional): `npm install -g @railway/cli`
- Vercel CLI (optional): `npm install -g vercel`

---

## Deployment Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     Production Setup                         │
│                                                              │
│  ┌────────────────┐                                         │
│  │  Vercel CDN    │  ◄── Users access frontend              │
│  │  (Frontend)    │                                         │
│  └───────┬────────┘                                         │
│          │ HTTPS API Calls                                  │
│          ▼                                                   │
│  ┌────────────────┐         ┌──────────────────┐           │
│  │  Railway       │────────►│  Railway         │           │
│  │  (Backend API) │         │  (PostgreSQL)    │           │
│  └───────┬────────┘         └──────────────────┘           │
│          │                                                   │
│          │ File Upload/Download                             │
│          ▼                                                   │
│  ┌────────────────┐                                         │
│  │  Supabase      │                                         │
│  │  (Storage)     │                                         │
│  └────────────────┘                                         │
│                                                              │
│  All traffic over HTTPS with automatic SSL certificates     │
└──────────────────────────────────────────────────────────────┘
```

---

## Railway Deployment (Backend)

### Step 1: Create Railway Project

```bash
# Option A: Using Railway Dashboard
1. Go to https://railway.app/dashboard
2. Click "New Project"
3. Select "Deploy from GitHub repo"
4. Choose your repository
5. Railway will detect the Dockerfile

# Option B: Using Railway CLI
railway login
railway init
railway up
```

### Step 2: Add PostgreSQL Database

```bash
# In Railway Dashboard:
1. Click on your project
2. Click "+ New"
3. Select "Database" → "PostgreSQL"
4. Railway auto-creates DATABASE_URL

# Enable pgvector extension:
1. Connect to database using Railway's psql
2. Run: CREATE EXTENSION IF NOT EXISTS vector;
```

### Step 3: Configure Environment Variables

In Railway Dashboard → Variables:

```bash
# Database (auto-configured by Railway)
DATABASE_URL=${DATABASE_URL}

# Application
ENVIRONMENT=production
DEBUG=false

# Security (generate new secrets!)
SECRET_KEY=<generate-with-openssl-rand-hex-32>
JWT_SECRET_KEY=<generate-with-openssl-rand-hex-32>
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=15
REFRESH_TOKEN_EXPIRE_DAYS=7

# Storage
SUPABASE_URL=https://xxxxx.supabase.co
SUPABASE_KEY=<your-service-key>
SUPABASE_BUCKET_NAME=homefy-documents

# AI Provider
AI_PROVIDER=claude
CLAUDE_API_KEY=<your-claude-key>

# Monitoring
SENTRY_DSN=<your-sentry-dsn>
SENTRY_ENVIRONMENT=production

# CORS
CORS_ORIGINS=https://homefy-app.vercel.app
```

### Step 4: Configure Build Settings

Railway should auto-detect settings, but verify:

- **Build Command:** Uses `Dockerfile`
- **Start Command:** Defined in Dockerfile
- **Health Check Path:** `/health`
- **Port:** Automatically detected

### Step 5: Deploy

```bash
# Railway auto-deploys on git push to main
git push origin main

# Or trigger manual deploy in Railway Dashboard
# Or use CLI:
railway up
```

### Step 6: Run Database Migrations

```bash
# Connect to Railway PostgreSQL
railway connect postgres

# Run init.sql
\i backend/init.sql

# Or copy-paste the SQL from init.sql
```

### Step 7: Verify Deployment

```bash
# Test health endpoint
curl https://your-app.railway.app/health

# Test API docs
open https://your-app.railway.app/docs

# Check logs
railway logs
```

---

## Vercel Deployment (Frontend)

### Step 1: Create Vercel Project

```bash
# Option A: Using Vercel Dashboard
1. Go to https://vercel.com/dashboard
2. Click "Add New..." → "Project"
3. Import your Git repository
4. Vercel auto-detects Next.js

# Option B: Using Vercel CLI
cd frontend
vercel
# Follow prompts
```

### Step 2: Configure Build Settings

Vercel auto-detects Next.js, but verify:

- **Framework Preset:** Next.js
- **Root Directory:** `frontend`
- **Build Command:** `npm run build`
- **Output Directory:** `.next`
- **Install Command:** `npm install`

### Step 3: Configure Environment Variables

In Vercel Dashboard → Settings → Environment Variables:

```bash
# API Configuration
NEXT_PUBLIC_API_URL=https://your-app.railway.app

# Supabase (client-side)
NEXT_PUBLIC_SUPABASE_URL=https://xxxxx.supabase.co
NEXT_PUBLIC_SUPABASE_ANON_KEY=<your-anon-key>

# Monitoring
NEXT_PUBLIC_SENTRY_DSN=<your-sentry-dsn>

# Other
NEXT_TELEMETRY_DISABLED=1
```

**Important:** Add these to ALL environments (Production, Preview, Development)

### Step 4: Deploy

```bash
# Vercel auto-deploys on git push to main
git push origin main

# Preview deployments for all PRs automatically created

# Or manual deploy:
cd frontend
vercel --prod
```

### Step 5: Configure Custom Domain (Optional)

```bash
# In Vercel Dashboard → Settings → Domains
1. Add your domain: homefy.app
2. Configure DNS records as shown
3. Vercel auto-provisions SSL certificate
```

### Step 6: Verify Deployment

```bash
# Test deployment
curl https://your-app.vercel.app

# Check build logs in Vercel Dashboard
# Test API connection in browser console
```

---

## Environment Variables Setup

### Generating Secure Secrets

```bash
# Generate SECRET_KEY
openssl rand -hex 32

# Generate JWT_SECRET_KEY
openssl rand -hex 32

# Or using Python
python3 -c "import secrets; print(secrets.token_urlsafe(32))"
```

### Environment-Specific Configuration

#### Development (.env)
```bash
DATABASE_URL=postgresql://homefy:password@localhost:5432/homefy_db
NEXT_PUBLIC_API_URL=http://localhost:8000
DEBUG=true
```

#### Production
```bash
DATABASE_URL=<railway-provides>
NEXT_PUBLIC_API_URL=https://homefy-api.railway.app
DEBUG=false
ENVIRONMENT=production
```

### Managing Secrets Securely

1. **Never commit secrets to Git**
   - Use `.env.example` as template
   - Add `.env` to `.gitignore`

2. **Use platform secret managers**
   - Railway: Environment Variables (encrypted)
   - Vercel: Environment Variables (encrypted)

3. **Rotate secrets regularly**
   - JWT secrets: Every 90 days
   - API keys: When compromised
   - Database passwords: Annually

4. **Use different secrets per environment**
   - Development != Production
   - Each developer has own dev secrets

---

## Database Migration

### Initial Schema Setup

```bash
# 1. Connect to Railway PostgreSQL
railway connect postgres

# 2. Enable extensions
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pgvector";

# 3. Run init.sql
\i backend/init.sql

# Or paste contents of init.sql
```

### Future Migrations (Alembic)

```bash
# Setup Alembic (one-time)
cd backend
pip install alembic
alembic init alembic

# Generate migration
alembic revision --autogenerate -m "Add new table"

# Review migration file in alembic/versions/

# Apply migration
railway run alembic upgrade head

# Or connect and run:
railway connect
alembic upgrade head
```

### Backup Before Migration

```bash
# Create backup
railway connect postgres
pg_dump homefy_db > backup_$(date +%Y%m%d).sql

# Or use Railway's automatic backups
# (Available on Pro plan)
```

---

## CI/CD Setup

### GitHub Secrets Configuration

Add these secrets to GitHub: Settings → Secrets and variables → Actions

```bash
# Railway
RAILWAY_TOKEN=<get-from-railway-settings>

# Vercel
VERCEL_TOKEN=<get-from-vercel-settings>
VERCEL_ORG_ID=<from-vercel-project-settings>
VERCEL_PROJECT_ID=<from-vercel-project-settings>

# Testing (optional)
CODECOV_TOKEN=<if-using-codecov>
```

### GitHub Actions Workflows

Already configured in:
- `.github/workflows/backend-ci.yml`
- `.github/workflows/frontend-ci.yml`

### Workflow Triggers

```yaml
# Runs on:
- Push to main → Deploy to production
- Pull request → Run tests + create preview
- Push to develop → Deploy to staging (optional)
```

### Deployment Flow

```
┌──────────────┐
│  Git Push    │
└──────┬───────┘
       │
       ▼
┌──────────────────┐
│  GitHub Actions  │
│  - Lint         │
│  - Test         │
│  - Build        │
└──────┬───────────┘
       │
       ├─► Backend → Railway Deploy
       └─► Frontend → Vercel Deploy
              │
              ▼
       ┌──────────────┐
       │ Health Check │
       └──────────────┘
```

### Manual Deployment

```bash
# Backend (Railway)
railway up

# Frontend (Vercel)
cd frontend
vercel --prod

# Or trigger via GitHub Actions
# Go to Actions → workflow → Run workflow
```

---

## Monitoring and Logging

### Application Monitoring (Sentry)

```bash
# 1. Create Sentry project
# https://sentry.io → Create Project → Python/JavaScript

# 2. Get DSN
# Settings → Client Keys (DSN)

# 3. Add to environment variables
SENTRY_DSN=https://xxxxx@sentry.io/xxxxx

# 4. Configure in code (already done)
# Backend: app/core/config.py
# Frontend: next.config.js
```

### Platform Logging

#### Railway Logs
```bash
# View live logs
railway logs

# View logs in dashboard
# Project → Deployments → View Logs
```

#### Vercel Logs
```bash
# View in dashboard
# Project → Deployments → Function Logs

# Real-time logs
vercel logs
```

### Health Checks

```bash
# Backend health
curl https://homefy-api.railway.app/health

# Expected response:
{
  "status": "healthy",
  "database": "connected",
  "redis": "connected"
}

# Frontend health
curl https://homefy-app.vercel.app/api/health
```

### Performance Monitoring

#### Vercel Analytics (Built-in)
- Automatically enabled
- View in Vercel Dashboard → Analytics
- Metrics: Page views, performance, Core Web Vitals

#### Railway Metrics
- View in Railway Dashboard → Metrics
- Metrics: CPU, Memory, Network, Response times

### Alerts Configuration

#### Sentry Alerts
1. Go to Sentry → Alerts
2. Create new alert rule
3. Configure conditions (e.g., error rate > 10/min)
4. Set notification channel (email, Slack)

#### Railway Alerts
- Available on Pro plan
- Configure in Settings → Notifications

---

## Rollback Procedures

### Backend Rollback (Railway)

```bash
# Option 1: Railway Dashboard
1. Go to Project → Deployments
2. Find last working deployment
3. Click "Redeploy"

# Option 2: Git Revert
git revert HEAD
git push origin main
# Railway auto-deploys

# Option 3: Railway CLI
railway rollback <deployment-id>
```

### Frontend Rollback (Vercel)

```bash
# Option 1: Vercel Dashboard
1. Go to Deployments
2. Find last working deployment
3. Click "Promote to Production"

# Option 2: Git Revert
git revert HEAD
git push origin main
# Vercel auto-deploys

# Option 3: Vercel CLI
vercel rollback
```

### Database Rollback

```bash
# Restore from backup
railway connect postgres
psql homefy_db < backup_20240108.sql

# Rollback Alembic migration
railway run alembic downgrade -1

# Or connect and run:
railway connect
alembic downgrade -1
```

### Incident Response Checklist

1. **Identify issue**
   - Check Sentry for errors
   - Review logs (Railway/Vercel)
   - Test health endpoints

2. **Communicate**
   - Notify team
   - Update status page (if applicable)

3. **Assess severity**
   - Critical: Rollback immediately
   - Major: Fix forward if quick
   - Minor: Schedule fix

4. **Execute rollback**
   - Follow procedures above
   - Verify services restored

5. **Post-mortem**
   - Document what happened
   - Identify root cause
   - Implement preventive measures

---

## Production Checklist

Before going live:

### Security
- [ ] All secrets rotated from development values
- [ ] HTTPS enforced everywhere
- [ ] CORS configured for production domain only
- [ ] Rate limiting enabled
- [ ] SQL injection protection verified
- [ ] XSS protection headers configured

### Performance
- [ ] Database indexes created
- [ ] CDN configured (Vercel automatic)
- [ ] Image optimization enabled
- [ ] Caching strategy implemented
- [ ] Connection pooling configured

### Monitoring
- [ ] Sentry configured and tested
- [ ] Health checks working
- [ ] Alerts configured
- [ ] Log aggregation setup
- [ ] Uptime monitoring (UptimeRobot, etc.)

### Backup & Recovery
- [ ] Database backups enabled
- [ ] Backup restoration tested
- [ ] Rollback procedures documented
- [ ] Disaster recovery plan written

### Documentation
- [ ] API documentation published
- [ ] Deployment procedures documented
- [ ] Environment variables documented
- [ ] Runbooks created for common issues

### Testing
- [ ] All tests passing
- [ ] E2E tests run against production-like environment
- [ ] Load testing completed
- [ ] Security scanning completed

---

## Cost Optimization Tips

### Railway
- Use free tier (500 hrs/month) for POC
- Optimize Docker images (multi-stage builds)
- Enable hibernation for non-critical services
- Monitor resource usage

### Vercel
- Stay on free tier (unlimited deployments)
- Optimize bundle size (reduce JS payload)
- Use static generation where possible
- Enable image optimization

### Supabase
- Free tier: 1GB storage, 50GB bandwidth
- Enable storage lifecycle policies
- Optimize image uploads (resize before upload)
- Use CDN caching

### General
- Use Ollama instead of Claude API (free, local)
- Implement aggressive caching
- Optimize database queries
- Monitor usage with platform analytics

---

## Support and Resources

### Platform Documentation
- Railway: https://docs.railway.app
- Vercel: https://vercel.com/docs
- Supabase: https://supabase.com/docs
- Sentry: https://docs.sentry.io

### Community
- Railway Discord: https://discord.gg/railway
- Vercel Discord: https://discord.gg/vercel
- Next.js Discord: https://discord.gg/nextjs

### Troubleshooting
- See `/TROUBLESHOOTING.md` for detailed solutions
- Check platform status pages
- Review deployment logs
- Contact platform support

---

**Deployment Complete!**

Your application is now live and accessible to users. Monitor closely in the first 48 hours and be ready to respond to any issues.

Good luck with your launch!
