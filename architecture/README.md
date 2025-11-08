# Homefy Architecture Documentation

**Version:** 1.0
**Date:** 2025-11-07
**Status:** Active - Ready for POC Implementation

---

## Overview

This directory contains the complete architectural specifications for the Homefy AI Family Assistant POC. All documents have been designed for immediate implementation by the development team.

**Project Context:**
- **Timeline:** 3-4 weeks to POC completion
- **Scale:** 50-100 beta families → 1K-10K families (MVP)
- **Budget:** <$10/month POC, <$100/month MVP
- **Tech Stack:** Next.js 14, FastAPI, PostgreSQL + pgvector, Supabase Storage

---

## Document Index

### 1. System Architecture (`SYSTEM_ARCHITECTURE.md`)

**Purpose:** Complete system design with component interactions, authentication flows, and deployment architecture.

**Contents:**
- C4 Model diagrams (Context, Container, Component levels)
- Authentication flow (JWT strategy with refresh tokens)
- Document upload and classification flow
- Data synchronization strategy
- Technology stack justification
- Infrastructure architecture (Vercel, Railway, Supabase)
- Security architecture (defense in depth)

**Who Should Read:**
- Technical Architect (you)
- Backend Developer
- Frontend Developer
- DevOps Engineer
- Security Specialist

**Key Takeaways:**
- Modular monolith architecture (simple, cost-effective)
- JWT authentication with 15-min access tokens, 7-day refresh tokens
- Document classification via background tasks (async processing)
- Polling-based data sync (no WebSockets for POC)
- All deployments on free/cheap tiers

---

### 2. Database Schema (`DATABASE_SCHEMA.sql`)

**Purpose:** Complete PostgreSQL schema with all tables, relationships, indexes, and seed data.

**Contents:**
- 15+ tables covering users, households, documents, tasks, finances
- Foreign key relationships and constraints
- Performance indexes (composite, partial, GIN, vector indexes)
- Triggers for automatic timestamp updates
- Views for common queries
- Seed data for categories
- Example queries

**Who Should Read:**
- Backend Developer (primary implementer)
- Technical Architect
- QA Engineer (for test data)

**Key Features:**
- UUID primary keys (distributed-friendly)
- Soft deletes (is_deleted flag)
- JSONB for flexible metadata
- pgvector for semantic search (future)
- Comprehensive indexes for all common queries

**Implementation:**
```bash
# Run schema on Railway PostgreSQL
psql $DATABASE_URL < architecture/DATABASE_SCHEMA.sql
```

---

### 3. API Design Guidelines (`API_DESIGN_GUIDELINES.md`)

**Purpose:** RESTful API standards, naming conventions, error handling, and complete endpoint reference.

**Contents:**
- URL structure and naming conventions (kebab-case, plural nouns)
- HTTP method usage (GET, POST, PUT, PATCH, DELETE)
- Request/response format standards
- Error handling with consistent error codes
- Authentication patterns (JWT Bearer tokens)
- Pagination strategies (offset-based, cursor-based)
- Filtering, sorting, and search conventions
- Rate limiting specifications
- Complete API endpoint reference (50+ endpoints)

**Who Should Read:**
- Backend Developer (primary implementer)
- Frontend Developer (API consumer)
- Technical Architect
- QA Engineer (for API testing)

**Key Standards:**
- All endpoints prefixed with `/api/`
- JSON for all requests/responses
- Consistent error structure with machine-readable codes
- Pre-signed URLs for file downloads
- Rate limiting: 5 req/min (auth), 100 req/min (general)

**Example:**
```http
GET /api/documents?category=receipt&sort=-uploaded_at&page=1&per_page=20
Authorization: Bearer <access_token>

Response (200 OK):
{
  "success": true,
  "data": [...],
  "pagination": {"total": 150, "page": 1, ...}
}
```

---

### 4. Architecture Decision Records (ADRs)

**Purpose:** Document key technology decisions with rationale, alternatives, and consequences.

#### ADR-001: LLM Selection (`ADR-001-LLM-Selection.md`)

**Decision:** Use Anthropic Claude Haiku API for document classification

**Rationale:**
- Best cost/performance: $0.002 per document (10x cheaper than GPT-4V)
- High accuracy: Expected 85-95% for document understanding
- Fast: 1-3 second response time
- No infrastructure overhead
- Proven reliability (99.9% uptime)

**Alternatives Considered:**
- Ollama (free, but requires GPU server ~$30/month)
- GPT-4 Vision (10x more expensive)
- Google Cloud Vision (more complex, similar cost)

**Implementation Path:**
- Primary: Claude Haiku in production
- Fallback: Ollama for local development
- Abstraction layer for easy provider switching

**Cost Estimate:**
- POC: $1/month (500 docs)
- MVP: $20/month (10K docs)

---

#### ADR-002: Vector Database Strategy (`ADR-002-Vector-Database-Strategy.md`)

**Decision:** Use pgvector (PostgreSQL extension) for semantic search

**Rationale:**
- Zero additional cost (uses existing PostgreSQL)
- Sufficient performance for MVP scale (<500ms for 100K vectors)
- Operational simplicity (one database instead of two)
- ACID guarantees with main data
- Clear migration path to Pinecone/Qdrant if needed

**Alternatives Considered:**
- Pinecone ($70/month minimum)
- Weaviate (requires server ~$50/month)
- Qdrant (similar to Weaviate)

**Migration Trigger:**
- Query latency p95 > 500ms
- Document count > 500K
- User complaints about search slowness

**Cost Savings:** $70-200/month vs dedicated vector DB

---

#### ADR-003: Storage Solution (`ADR-003-Storage-Solution.md`)

**Decision:** Use Supabase Storage for file uploads

**Rationale:**
- Free tier covers POC (1GB)
- Simple integration (pre-built security, CDN)
- Built-in image transformations
- S3-compatible (easy migration path)
- Same ecosystem as potential future features

**Alternatives Considered:**
- AWS S3 ($1/month, more complex setup)
- Cloudflare R2 ($0 egress, newer service)
- Self-hosted MinIO (too complex, $50/month)

**Cost Estimate:**
- POC: $0 (under free tier)
- MVP (100GB): $7/month
- MVP (1TB): $71/month

**Migration Path:** If costs exceed $50/month, migrate to Cloudflare R2 ($15/month for 1TB)

---

### 5. Scalability Strategy (`SCALABILITY_STRATEGY.md`)

**Purpose:** Performance targets, optimization strategies, and scaling roadmap from POC to 100K users.

**Contents:**
- Growth projections (100 → 100,000 families)
- Performance targets (response time, throughput, uptime)
- Database optimization (indexes, connection pooling, read replicas)
- API performance (pagination, compression, async/await)
- Storage scaling (compression, archival, CDN)
- AI classification optimization (batching, caching, prompt engineering)
- Caching strategy (Redis layers)
- Infrastructure scaling (vertical → horizontal)
- Cost optimization (reduce by 60% through smart caching)
- Monitoring and alerts

**Who Should Read:**
- Technical Architect
- Backend Developer
- DevOps Engineer
- Product Manager (for cost projections)

**Key Performance Targets:**

| Metric | POC | MVP | Scale (12mo) |
|--------|-----|-----|--------------|
| Response Time (p95) | <500ms | <400ms | <300ms |
| Document Upload | <3s | <2s | <1.5s |
| AI Classification | <5s | <4s | <3s |
| Uptime | 95% | 99% | 99.5% |

**Cost Projections:**

| Phase | Users | Monthly Cost | Cost/User |
|-------|-------|--------------|-----------|
| POC | 100 | $1 | $0.01 |
| MVP | 1,000 | $37 | $0.04 |
| Growth | 10,000 | $390 | $0.04 |
| Scale | 100,000 | $2,599 | $0.03 |

**Optimization Strategies:**
- LLM costs: Reduce 60% via batching, caching, prompt optimization
- Storage costs: Reduce 40% via compression, archival
- Database costs: Reduce 50% via caching, materialized views

---

## Implementation Priorities

### Week 1: Foundation (Must Complete)

**Backend:**
1. ✅ Deploy PostgreSQL on Railway
2. ✅ Run `DATABASE_SCHEMA.sql` to create tables
3. ✅ Setup FastAPI project structure (see `SYSTEM_ARCHITECTURE.md`)
4. ✅ Implement authentication endpoints (`/api/auth/*`)
5. ✅ Setup Supabase Storage bucket

**Frontend:**
1. ✅ Initialize Next.js 14 project
2. ✅ Setup design system from `/mockup/`
3. ✅ Implement authentication flow (login, register)
4. ✅ Create base components (Button, Input, Card, Modal)

**DevOps:**
1. ✅ Deploy backend to Railway
2. ✅ Deploy frontend to Vercel
3. ✅ Setup environment variables
4. ✅ Configure CI/CD (GitHub Actions)

---

### Week 2: Core Features (Documents)

**Backend:**
1. ✅ Implement document CRUD endpoints
2. ✅ Integrate Supabase Storage
3. ✅ File upload validation
4. ✅ Setup Claude Haiku API integration

**Frontend:**
1. ✅ Build document upload component (drag-drop)
2. ✅ Build document list view
3. ✅ Implement file preview

**AI/ML:**
1. ✅ Implement classification service
2. ✅ Create classification prompts
3. ✅ Setup background task processing

---

### Week 3: Tasks & Finance

**Backend:**
1. ✅ Implement task management endpoints
2. ✅ Implement finance tracking endpoints
3. ✅ Add filtering and pagination

**Frontend:**
1. ✅ Build task management UI
2. ✅ Build finance tracking UI
3. ✅ Implement calendar view

---

### Week 4: Polish & Deployment

**All Teams:**
1. ✅ Bug fixing
2. ✅ Performance optimization
3. ✅ Testing
4. ✅ Production deployment
5. ✅ Documentation

---

## Quick Reference

### Technology Stack Summary

| Layer | Technology | Purpose |
|-------|------------|---------|
| **Frontend** | Next.js 14 | React framework with App Router |
| **UI** | Tailwind CSS | Utility-first styling |
| **State** | React Query + Context | Server state + local state |
| **Backend** | FastAPI | Python async web framework |
| **Database** | PostgreSQL 15 | Relational database |
| **Vector Search** | pgvector | Semantic search (future) |
| **Storage** | Supabase Storage | File uploads |
| **AI** | Claude Haiku | Document classification |
| **Cache** | Redis (future) | Query caching |
| **Deployment** | Vercel + Railway | Hosting |

---

### Critical Indexes

**Documents (most queried):**
```sql
CREATE INDEX idx_documents_household_active
ON documents(household_id, is_deleted, uploaded_at DESC)
WHERE is_deleted = FALSE;
```

**Tasks (frequent filters):**
```sql
CREATE INDEX idx_tasks_household_active
ON tasks(household_id, is_deleted, status, due_date)
WHERE is_deleted = FALSE;
```

**Expenses (analytics queries):**
```sql
CREATE INDEX idx_expenses_household_date
ON expenses(household_id, is_deleted, expense_date DESC)
WHERE is_deleted = FALSE;
```

---

### Key API Endpoints

**Authentication:**
```
POST   /api/auth/register
POST   /api/auth/login
POST   /api/auth/refresh
POST   /api/auth/logout
```

**Documents:**
```
GET    /api/documents
POST   /api/documents/upload
GET    /api/documents/{id}
PATCH  /api/documents/{id}
DELETE /api/documents/{id}
```

**Tasks:**
```
GET    /api/tasks
POST   /api/tasks
PATCH  /api/tasks/{id}/complete
```

**Finances:**
```
GET    /api/expenses
POST   /api/expenses
GET    /api/budgets/monthly-summary
```

---

### Environment Variables

**Backend (.env):**
```bash
DATABASE_URL=postgresql://...
SUPABASE_URL=https://xxx.supabase.co
SUPABASE_KEY=xxx
JWT_SECRET_KEY=xxx
CLAUDE_API_KEY=sk-xxx
```

**Frontend (.env.local):**
```bash
NEXT_PUBLIC_API_BASE_URL=https://homefy-api.railway.app
NEXT_PUBLIC_SUPABASE_URL=https://xxx.supabase.co
```

---

## Architecture Review Schedule

| Milestone | Timeline | Review Focus |
|-----------|----------|--------------|
| **POC Complete** | Week 4 | All ADRs, performance metrics, cost actual vs estimate |
| **MVP Launch** | Month 3 | Scalability concerns, optimization opportunities |
| **Growth Phase** | Month 6 | Infrastructure needs, potential refactoring |
| **Scale Phase** | Month 12 | Migration to microservices (if needed), advanced scaling |

---

## Success Criteria

### POC Success (Week 4)
- ✅ All 3 core features working (documents, tasks, finance)
- ✅ AI classification accuracy ≥80%
- ✅ API response time p95 <500ms
- ✅ Zero critical security vulnerabilities
- ✅ Total cost <$10/month

### MVP Success (Month 3)
- ✅ 1,000 active families
- ✅ 99% uptime
- ✅ Cost per user <$0.05/month
- ✅ Classification accuracy ≥85%
- ✅ User satisfaction NPS >30

---

## Getting Help

**Questions about Architecture?**
- Read relevant ADR for decision rationale
- Check `SYSTEM_ARCHITECTURE.md` for component interactions
- Review `API_DESIGN_GUIDELINES.md` for standards

**Need to Make a Change?**
- Small changes: Document in code comments
- Medium changes: Update relevant architecture doc
- Major changes: Create new ADR, get approval

**Performance Issues?**
- Check `SCALABILITY_STRATEGY.md` for optimization strategies
- Review database indexes
- Add monitoring to identify bottleneck

---

## Change Log

| Date | Version | Changes | Author |
|------|---------|---------|--------|
| 2025-11-07 | 1.0 | Initial architecture documentation | Technical Architect |

---

## Next Steps

1. **Backend Team:** Start with `DATABASE_SCHEMA.sql` and authentication implementation
2. **Frontend Team:** Initialize Next.js project and design system integration
3. **AI/ML Team:** Setup Claude Haiku API and test classification prompts
4. **DevOps Team:** Provision infrastructure (Railway, Vercel, Supabase)
5. **All Teams:** Daily standups to track progress against timeline

---

**Status:** ✅ Architecture Complete - Ready for Implementation

**Let's build something amazing!** 🚀
