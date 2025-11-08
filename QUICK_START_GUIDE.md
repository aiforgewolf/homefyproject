# Quick Start Guide - Homefy POC
## Get Building in 5 Minutes

**New to the project? Start here.**

---

## What Are We Building?

**Homefy** - An AI-powered family assistant that helps busy families organize:
- Documents (with automatic AI classification)
- Tasks (with calendar views)
- Finances (with budget tracking)

**POC Goal:** Prove AI document classification works and saves users time.

**Timeline:** 3-4 weeks to working POC

---

## Essential Reading (15 minutes)

**Read these in order:**

1. **PM_SUMMARY.md** (5 min) - Executive summary of the plan
2. **Your role section in PROJECT_PLAN.md** (5 min) - Your Week 1-4 tasks
3. **WEEK_1_IMPLEMENTATION_GUIDE.md** (5 min) - Day-by-day build plan

**Optional (if you want deep context):**
- GEMINI.md - Full project overview
- POC_DELIVERABLES.md - Detailed user stories and metrics
- PERSON_LIFE_STRUCTURE.md - Target user persona

---

## Your First Day

### All Team Members

1. **Clone repository:**
   ```bash
   git clone <repo-url>
   cd homefyproject
   ```

2. **Read documentation:**
   - PM_SUMMARY.md
   - Your role's section in PROJECT_PLAN.md
   - WEEK_1_IMPLEMENTATION_GUIDE.md

3. **Join communication channels:**
   - #homefy-general (discussions)
   - #homefy-standup (daily updates)
   - #homefy-bugs (bug reports)
   - Your role channel (#homefy-frontend, #homefy-backend, etc.)

4. **Setup local environment:**
   - Follow setup instructions for your role (below)

5. **Post your first standup:**
   ```
   Today: Setting up dev environment, reading docs
   Blockers: None yet
   ```

---

### Role-Specific Setup

#### Frontend Developer

```bash
cd frontend
npm install
cp .env.example .env.local
# Edit .env.local with your values
npm run dev
```

**Verify:** Open http://localhost:3000 - you should see Next.js default page

**Day 1 task:** Initialize Next.js project structure (see Week 1 guide)

---

#### Backend Developer

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your database URL and secrets
uvicorn app.main:app --reload
```

**Verify:** Open http://localhost:8000/docs - you should see Swagger UI

**Day 1 task:** Setup FastAPI project structure (see Week 1 guide)

---

#### DevOps Engineer

```bash
# Install Docker Desktop (if not already installed)
# On Mac: brew install --cask docker

# Start local database
docker-compose up -d

# Verify database is running
docker ps
```

**Verify:** PostgreSQL container is running on port 5432

**Day 1 task:** Create docker-compose.yml (see Week 1 guide)

---

#### AI/ML Engineer

**Option A: Ollama (local, free)**
```bash
# Install Ollama
curl https://ollama.ai/install.sh | sh

# Pull Llama 3.2 Vision model
ollama pull llama3.2-vision

# Test it
ollama run llama3.2-vision "Describe this image: <path-to-test-image>"
```

**Option B: Claude Haiku (API, ~$0.25/1M tokens)**
```bash
# Get API key from https://console.anthropic.com/
# Add to backend/.env:
ANTHROPIC_API_KEY=sk-ant-...
```

**Day 1 task:** Setup LLM environment, test basic classification

---

#### QA Engineer

```bash
cd backend
pip install pytest pytest-cov
pytest --version

cd ../frontend
npm install --save-dev @playwright/test
npx playwright install
npx playwright --version
```

**Verify:** pytest and Playwright are installed

**Day 1 task:** Setup test infrastructure, collect test documents

---

#### UI/UX Designer

1. **Review design system:**
   - Open `/mockup/design-tokens/`
   - Review color palette, typography, spacing
   - Open `/mockup/DESIGN-OVERVIEW.md`

2. **Review Figma mockups** (if available)

3. **Prepare for Day 3 feedback:**
   - Login/Register page review
   - Form component review

**Day 1 task:** Review existing designs, prepare feedback checklist

---

#### Technical Architect

1. **Review all documentation:**
   - PROJECT_PLAN.md
   - GEMINI.md
   - POC_DELIVERABLES.md

2. **Review database schema:**
   - See PROJECT_PLAN.md Week 1 section
   - Verify schema matches user stories

3. **Be available for team questions**

**Day 1 task:** Document database schema, review team's setup

---

#### Security Specialist

1. **Review security requirements:**
   - POC_DELIVERABLES.md (security criteria)
   - PROJECT_PLAN.md (Week 1 security tasks)

2. **Create security checklist:**
   - Authentication review points
   - File upload security requirements
   - Data encryption requirements

**Day 1 task:** Define security requirements for auth and file upload

---

#### Product Manager

1. **Setup metrics dashboard:**
   - Google Analytics or Mixpanel
   - Define events to track

2. **Prepare demo script:**
   - Week 4 demo outline

3. **Be available for scope questions**

**Day 1 task:** Setup analytics, monitor team progress

---

## Week 1 Focus

**Goal:** Technical foundation + working authentication + basic document upload

**Priorities:**
1. **Day 1-2:** Project setup, authentication backend
2. **Day 3:** Authentication frontend
3. **Day 4:** Document upload backend
4. **Day 5:** Document upload frontend, deploy

**Success criteria:**
- User can register and login
- User can upload documents
- Deployed to production (Vercel + Railway)

---

## Daily Workflow

### 1. Morning (9-10am)
- Check #homefy-standup for team updates
- Post your standup:
  ```
  Yesterday: <what you completed>
  Today: <what you're working on>
  Blockers: <any blockers or "None">
  ```

### 2. Work Session (10am-5pm)
- Work on your assigned tasks
- Commit code frequently (feature branches)
- Ask questions in relevant channels (#homefy-frontend, etc.)
- Tag people when you need help (@frontend-dev @architect)

### 3. End of Day (5-6pm)
- Commit and push your work
- Update GitHub Issues or Linear tickets
- If blocked, escalate in #homefy-general

### 4. Wednesday Mid-Day
- Attend mid-week sync (30 min)
- Demo progress, discuss blockers

### 5. Friday Afternoon
- Attend end-of-week demo (1 hour)
- Demo your work, gather feedback
- Participate in retrospective
- Plan next week

---

## Communication Guidelines

### When to Post in Slack

**#homefy-standup:**
- Daily standup updates (required)

**#homefy-general:**
- Questions for the team
- Blockers that affect others
- Important announcements
- Discussions about scope/priorities

**Role-specific channels:**
- Technical questions for your domain
- Code reviews
- Pair programming requests

**#homefy-bugs:**
- Bug reports with reproduction steps
- Link to GitHub Issue

### When to Create GitHub Issue

- Bug found (with steps to reproduce)
- Feature request (with context)
- Technical debt identified

**Format:**
```
Title: [BUG] Login fails with valid credentials

Description:
- What happened: Login button shows error "Invalid credentials"
- Expected: User should be logged in
- Steps to reproduce: 1. Go to /login, 2. Enter email: test@example.com, password: password123, 3. Click Login
- Environment: Chrome 120, Mac OS
- Severity: P1 (blocks development)
```

### When to Tag Someone

- Blocking question → Tag relevant person (@backend-dev)
- Code review ready → Tag reviewer (@architect)
- Security concern → Tag @security-specialist
- Scope question → Tag @product-manager
- Technical decision → Tag @architect

### Response Time Expectations

- Standup questions: Within 1 hour
- Blocking issues: Within 30 minutes
- Non-blocking questions: Same day
- Code reviews: Within 4 hours

---

## Git Workflow

### Branch Naming

```
feature/auth-backend
feature/document-upload-ui
fix/login-validation-bug
docs/api-documentation
```

### Commit Messages

**Good:**
```
feat: implement user registration endpoint

- Add POST /api/auth/register endpoint
- Validate email format
- Hash password with bcrypt
- Return user data and JWT token
```

**Bad:**
```
update stuff
fix bug
wip
```

### Pull Request Process

1. **Create feature branch:**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Commit your work:**
   ```bash
   git add .
   git commit -m "feat: add your feature"
   git push origin feature/your-feature-name
   ```

3. **Open PR on GitHub:**
   - Title: Clear description (e.g., "Add user registration endpoint")
   - Description: What you built, why, how to test
   - Tag reviewers: @technical-architect @qa-engineer

4. **Wait for review:**
   - Address feedback
   - Push additional commits
   - Request re-review

5. **Merge:**
   - After approval and tests passing
   - Use "Squash and merge"
   - Delete branch after merge

---

## Testing Guidelines

### Backend Tests (pytest)

```bash
cd backend
pytest tests/ -v
pytest tests/ --cov=app --cov-report=html
```

**Coverage target:** 70%+ overall, 90%+ for critical paths

### Frontend Tests (Jest)

```bash
cd frontend
npm test
npm run test:coverage
```

**Coverage target:** 70%+

### E2E Tests (Playwright)

```bash
cd frontend
npx playwright test
npx playwright test --ui  # Interactive mode
```

**Run before:** Pushing to main, creating PR

---

## Deployment

### Frontend (Vercel)

**Automatic deployment:**
- Push to `main` → Deploys to production
- Open PR → Deploys preview environment

**Manual deployment:**
```bash
cd frontend
vercel --prod
```

### Backend (Railway)

**Automatic deployment:**
- Push to `main` → Deploys to production

**Manual deployment:**
- Push to `main` branch
- Railway detects changes and redeploys

### Check Deployment Status

- Vercel: https://vercel.com/dashboard
- Railway: https://railway.app/dashboard

---

## Common Issues & Solutions

### "Database connection failed"

**Solution:**
```bash
# Verify Docker container is running
docker ps

# Restart database
docker-compose down
docker-compose up -d

# Check connection string in .env
DATABASE_URL=postgresql://user:password@localhost:5432/homefy
```

### "Module not found" (Frontend)

**Solution:**
```bash
# Clear node_modules and reinstall
rm -rf node_modules package-lock.json
npm install
```

### "Import error" (Backend)

**Solution:**
```bash
# Verify virtual environment is activated
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

### "Tests failing locally but passing in CI"

**Solution:**
- Ensure you're on latest `main` branch
- Clear test cache: `pytest --cache-clear`
- Check environment variables match CI

### "Can't access deployed backend API"

**Solution:**
- Check Railway logs for errors
- Verify environment variables are set in Railway dashboard
- Check API URL is correct in frontend .env

---

## Key Files Reference

**Documentation:**
- `/GEMINI.md` - Project overview
- `/PROJECT_PLAN.md` - Full 4-week plan
- `/POC_DELIVERABLES.md` - User stories, metrics, success criteria
- `/WEEK_1_IMPLEMENTATION_GUIDE.md` - Day-by-day Week 1 plan
- `/PM_SUMMARY.md` - Product Manager summary
- `/QUICK_START_GUIDE.md` - This file

**Design:**
- `/mockup/design-tokens/` - Colors, typography, spacing
- `/mockup/DESIGN-OVERVIEW.md` - Design system overview

**Code:**
- `/frontend/` - Next.js application
- `/backend/` - FastAPI application

**Infrastructure:**
- `/docker-compose.yml` - Local database setup
- `/.github/workflows/` - CI/CD pipelines

---

## Success Metrics (Reminder)

**POC is successful if:**
- AI classifies documents with 80%+ accuracy
- User can upload → classify → view documents
- User can create tasks and view in calendar
- User can log expenses and view budget
- App is mobile-responsive and accessible
- 70%+ test coverage, no P0 bugs
- Deployed to production with public URLs

**We can ship with:**
- Some low-priority bugs (P2/P3)
- Missing nice-to-haves (dark mode, etc.)
- Basic UI (not pixel-perfect)
- 5-10 beta users (not thousands)

---

## Need Help?

**Technical questions:**
- Frontend → #homefy-frontend, @frontend-dev
- Backend → #homefy-backend, @backend-dev
- Infrastructure → @devops-engineer
- AI/ML → @ai-ml-engineer
- Architecture → @technical-architect

**Product questions:**
- Scope, priorities → @product-manager
- Design, UX → @ui-ux-designer

**Urgent blockers:**
- Tag @product-manager and @technical-architect in #homefy-general

**Security concerns:**
- Tag @security-specialist immediately

---

## Weekly Milestones

**Week 1:** Foundation (auth + document upload)
**Week 2:** AI Classification (setup LLM, classification, metadata extraction)
**Week 3:** Tasks + Finance (task management, expense tracking, budgets)
**Week 4:** Polish + Deploy (bug fixes, testing, optimization, demo)

**End Goal:** Working POC with 3 core features, ready for beta users.

---

## Let's Ship! 🚀

**Remember:**
- Read docs first (PM_SUMMARY.md, WEEK_1_IMPLEMENTATION_GUIDE.md)
- Daily standups in #homefy-standup
- Ask questions early and often
- Ship small, iterate fast
- Have fun building!

**Welcome to the team! Let's build something families will love.**
