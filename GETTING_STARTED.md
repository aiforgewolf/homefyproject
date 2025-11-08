# Getting Started with Homefy Development

**Quick Start Guide for Developers**

---

## Architecture Documentation

All architectural decisions and specifications are in `/architecture/`:

**Start Here:**
1. `/architecture/README.md` - Overview and quick reference
2. `/architecture/ARCHITECTURE_SUMMARY.md` - Executive summary

**For Implementation:**
3. `/architecture/SYSTEM_ARCHITECTURE.md` - Complete system design
4. `/architecture/DATABASE_SCHEMA.sql` - Production-ready database schema
5. `/architecture/API_DESIGN_GUIDELINES.md` - RESTful API standards

**Decision Rationale:**
6. `/architecture/ADR-001-LLM-Selection.md` - Why Claude Haiku
7. `/architecture/ADR-002-Vector-Database-Strategy.md` - Why pgvector
8. `/architecture/ADR-003-Storage-Solution.md` - Why Supabase Storage

**Performance & Scaling:**
9. `/architecture/SCALABILITY_STRATEGY.md` - Optimization roadmap

---

## For Backend Developers

**Priority Reading:**
1. `/architecture/DATABASE_SCHEMA.sql` - Copy-paste this into PostgreSQL
2. `/architecture/API_DESIGN_GUIDELINES.md` - All endpoint specs
3. `/architecture/SYSTEM_ARCHITECTURE.md` - See "Component Architecture" section

**Start Here:**
```bash
# 1. Setup PostgreSQL (Railway)
# Create account at railway.app, create PostgreSQL service

# 2. Run schema
psql $DATABASE_URL < architecture/DATABASE_SCHEMA.sql

# 3. Initialize FastAPI project
mkdir backend
cd backend
python -m venv venv
source venv/bin/activate
pip install fastapi uvicorn sqlalchemy psycopg2-binary pydantic python-jose bcrypt

# 4. Start implementing endpoints following API_DESIGN_GUIDELINES.md
```

**Key Files:**
- Database schema: `/architecture/DATABASE_SCHEMA.sql`
- API standards: `/architecture/API_DESIGN_GUIDELINES.md`
- Authentication flow: `/architecture/SYSTEM_ARCHITECTURE.md` (Authentication Flow section)

---

## For Frontend Developers

**Priority Reading:**
1. `/architecture/API_DESIGN_GUIDELINES.md` - All API endpoints
2. `/architecture/SYSTEM_ARCHITECTURE.md` - See "Frontend Component Architecture" section
3. `/mockup/` directory - Design system and UI specs

**Start Here:**
```bash
# 1. Initialize Next.js project
npx create-next-app@latest homefy-frontend --typescript --tailwind --app

# 2. Install dependencies
cd homefy-frontend
npm install axios @tanstack/react-query react-hook-form zod

# 3. Setup design tokens from /mockup/design-tokens/

# 4. Start building authentication flow
```

**Key Files:**
- Design system: `/mockup/documentation/`
- API client patterns: `/architecture/SYSTEM_ARCHITECTURE.md` (Frontend Component Architecture)
- API endpoints: `/architecture/API_DESIGN_GUIDELINES.md`

---

## For AI/ML Engineers

**Priority Reading:**
1. `/architecture/ADR-001-LLM-Selection.md` - LLM choice and rationale
2. `/architecture/SYSTEM_ARCHITECTURE.md` - See "Document Upload and Classification Flow"
3. `/architecture/SCALABILITY_STRATEGY.md` - See "AI Classification Optimization"

**Start Here:**
```bash
# 1. Get Claude API key from console.anthropic.com

# 2. Test classification locally
pip install anthropic

# 3. Implement classification service following ADR-001
```

**Key Files:**
- LLM decision: `/architecture/ADR-001-LLM-Selection.md`
- Classification flow: `/architecture/SYSTEM_ARCHITECTURE.md`
- Cost optimization: `/architecture/SCALABILITY_STRATEGY.md`

---

## For DevOps Engineers

**Priority Reading:**
1. `/architecture/SYSTEM_ARCHITECTURE.md` - See "Infrastructure Architecture" section
2. `/architecture/SCALABILITY_STRATEGY.md` - Scaling roadmap
3. `/PROJECT_PLAN.md` - See Week 1 DevOps tasks

**Start Here:**
```bash
# 1. Create accounts:
#    - Railway (backend + database)
#    - Vercel (frontend)
#    - Supabase (storage)
#    - GitHub (CI/CD)

# 2. Deploy PostgreSQL on Railway
# 3. Create Supabase project and storage bucket
# 4. Setup GitHub Actions for CI/CD
```

**Key Files:**
- Infrastructure setup: `/architecture/SYSTEM_ARCHITECTURE.md` (Infrastructure Architecture)
- Environment variables: `/architecture/README.md` (Environment Variables section)
- Deployment guide: Coming in Week 1

---

## Team Collaboration

**Daily Standups:**
- What I completed yesterday
- What I'm working on today
- Any blockers

**Documentation Updates:**
- Small changes: Document in code comments
- Medium changes: Update architecture docs
- Major changes: Create ADR, get approval

**Questions:**
- Check relevant architecture doc first
- Ask in team channel with reference to specific doc section
- Technical Architect available for architecture questions

---

## Quick Links

- **Project Plan:** `/PROJECT_PLAN.md`
- **Architecture:** `/architecture/README.md`
- **Design System:** `/mockup/documentation/`
- **Team Guide:** `/agents/TEAM_GUIDE.md`

---

## Next Steps

1. Read `/architecture/README.md` (10 minutes)
2. Read role-specific architecture docs (30-60 minutes)
3. Setup development environment (2-4 hours)
4. Start Week 1 tasks from `/PROJECT_PLAN.md`

---

**Status:** Ready to start development
**Timeline:** 3-4 weeks to POC
**Let's build!** 🚀
