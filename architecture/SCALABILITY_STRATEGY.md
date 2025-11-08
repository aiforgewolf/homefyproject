# Homefy Scalability & Performance Strategy

**Version:** 1.0
**Date:** 2025-11-07
**Status:** Active
**Author:** Technical Architect

---

## Table of Contents
1. [Overview](#overview)
2. [Growth Projections](#growth-projections)
3. [Performance Targets](#performance-targets)
4. [Database Optimization](#database-optimization)
5. [API Performance](#api-performance)
6. [Storage Scaling](#storage-scaling)
7. [AI Classification Optimization](#ai-classification-optimization)
8. [Caching Strategy](#caching-strategy)
9. [Infrastructure Scaling](#infrastructure-scaling)
10. [Cost Optimization](#cost-optimization)
11. [Monitoring & Alerts](#monitoring--alerts)

---

## Overview

Homefy's architecture must support growth from:
- **POC:** 50-100 beta families, ~500 documents
- **MVP (3 months):** 1,000 families, ~50,000 documents
- **Growth (12 months):** 10,000 families, ~500,000 documents
- **Scale (24 months):** 100,000 families, ~5,000,000 documents

This document outlines strategies to maintain performance and control costs as the system scales.

---

## Growth Projections

### User & Data Growth

| Metric | POC (Week 4) | MVP (Month 3) | Growth (Month 12) | Scale (Month 24) |
|--------|--------------|---------------|-------------------|------------------|
| **Families** | 100 | 1,000 | 10,000 | 100,000 |
| **Total Users** | 200 | 2,500 | 25,000 | 250,000 |
| **Documents** | 500 | 50,000 | 500,000 | 5,000,000 |
| **Tasks** | 1,000 | 100,000 | 1,000,000 | 10,000,000 |
| **Expenses** | 2,000 | 200,000 | 2,000,000 | 20,000,000 |
| **Storage (GB)** | 1 | 100 | 1,000 | 10,000 |
| **Daily API Calls** | 1K | 100K | 1M | 10M |

### Traffic Patterns

**Expected Daily Traffic (Month 12):**
- **Peak hours:** 6-9 AM, 6-10 PM (2-3x average)
- **Weekend spike:** 1.5x weekday average
- **Monthly spike:** Last week of month (bill payments) = 2x average

**Request Distribution:**
- 60% reads (GET)
- 30% writes (POST, PUT, PATCH)
- 10% deletes (soft delete)

---

## Performance Targets

### Response Time (p95)

| Endpoint Type | POC Target | MVP Target | Scale Target |
|---------------|------------|------------|--------------|
| **Authentication** | <500ms | <300ms | <200ms |
| **Document List** | <500ms | <400ms | <300ms |
| **Document Upload** | <3s | <2s | <1.5s |
| **Document Classification** | <5s | <4s | <3s |
| **Task Operations** | <300ms | <200ms | <150ms |
| **Finance Queries** | <500ms | <400ms | <300ms |
| **Analytics** | <2s | <1s | <800ms |
| **Search (Semantic)** | N/A | <1s | <500ms |

### Throughput

| Phase | Requests/Second | Concurrent Users |
|-------|-----------------|------------------|
| **POC** | 10 | 50 |
| **MVP** | 100 | 500 |
| **Growth** | 1,000 | 5,000 |
| **Scale** | 10,000 | 50,000 |

### Uptime & Reliability

- **POC:** 95% uptime (acceptable downtime for updates)
- **MVP:** 99% uptime (8 hours downtime/month acceptable)
- **Growth:** 99.5% uptime (4 hours downtime/month)
- **Scale:** 99.9% uptime (43 minutes downtime/month)

---

## Database Optimization

### Query Optimization

**Critical Queries to Optimize:**

1. **Document List by Household**
```sql
-- Optimized query with composite index
SELECT d.*, dc.name AS category_name, u.full_name AS uploaded_by
FROM documents d
LEFT JOIN document_categories dc ON d.category_id = dc.id
LEFT JOIN users u ON d.uploaded_by = u.id
WHERE d.household_id = :household_id
  AND d.is_deleted = FALSE
ORDER BY d.uploaded_at DESC
LIMIT 20 OFFSET :offset;

-- Required index (already in schema)
CREATE INDEX idx_documents_household_active
ON documents(household_id, is_deleted, uploaded_at DESC)
WHERE is_deleted = FALSE;
```

2. **Task List with Filters**
```sql
-- Optimized query with covering index
SELECT t.*, tc.name AS category, u.full_name AS assigned_to
FROM tasks t
LEFT JOIN task_categories tc ON t.category_id = tc.id
LEFT JOIN users u ON t.assigned_to = u.id
WHERE t.household_id = :household_id
  AND t.is_deleted = FALSE
  AND t.status IN (:statuses)
ORDER BY t.due_date, t.priority
LIMIT 50;

-- Composite index for common filters
CREATE INDEX idx_tasks_household_status_due
ON tasks(household_id, status, due_date)
WHERE is_deleted = FALSE;
```

3. **Monthly Expense Summary**
```sql
-- Use materialized view for analytics
CREATE MATERIALIZED VIEW mv_monthly_expense_summary AS
SELECT
    household_id,
    category_id,
    DATE_TRUNC('month', expense_date) AS month,
    COUNT(*) AS transaction_count,
    SUM(amount) AS total_amount,
    AVG(amount) AS avg_amount
FROM expenses
WHERE is_deleted = FALSE
GROUP BY household_id, category_id, DATE_TRUNC('month', expense_date);

-- Refresh strategy: Daily at 2 AM
CREATE INDEX idx_mv_expense_summary ON mv_monthly_expense_summary(household_id, month);

-- Refresh job (PostgreSQL cron or application job)
REFRESH MATERIALIZED VIEW CONCURRENTLY mv_monthly_expense_summary;
```

### Connection Pooling

**PgBouncer Configuration (Future - Month 6+):**

```ini
[databases]
homefy = host=postgres.railway.internal port=5432 dbname=homefy

[pgbouncer]
pool_mode = transaction
max_client_conn = 1000
default_pool_size = 25
reserve_pool_size = 5
reserve_pool_timeout = 3
```

**SQLAlchemy Configuration:**

```python
from sqlalchemy import create_engine
from sqlalchemy.pool import QueuePool

engine = create_engine(
    DATABASE_URL,
    poolclass=QueuePool,
    pool_size=20,          # Connections to maintain
    max_overflow=10,       # Additional connections when needed
    pool_pre_ping=True,    # Verify connections before using
    pool_recycle=3600,     # Recycle connections every hour
    echo=False             # Disable query logging in production
)
```

### Read Replicas (Month 12+)

**Strategy:**
- Use read replicas for analytics, search, and reporting
- Write to primary, read from replicas
- Implement read/write splitting in application

```python
# Read-write splitting
class DatabaseRouter:
    def get_session(self, read_only: bool = False):
        if read_only:
            return replica_session  # Read replica
        return master_session       # Primary database

# Usage
@router.get("/api/analytics/spending")
async def get_spending(db: Session = Depends(get_read_db)):
    # Use read replica for analytics
    return analytics_service.get_spending(db)
```

### Database Partitioning (Month 18+)

**Partition large tables by household_id:**

```sql
-- Partition expenses table (when >10M rows)
CREATE TABLE expenses_partitioned (
    LIKE expenses INCLUDING ALL
) PARTITION BY HASH (household_id);

-- Create partitions (adjust based on household count)
CREATE TABLE expenses_p0 PARTITION OF expenses_partitioned
    FOR VALUES WITH (MODULUS 10, REMAINDER 0);
CREATE TABLE expenses_p1 PARTITION OF expenses_partitioned
    FOR VALUES WITH (MODULUS 10, REMAINDER 1);
-- ... up to p9

-- Migrate data
INSERT INTO expenses_partitioned SELECT * FROM expenses;
```

### Index Maintenance

**Automated Index Maintenance (Weekly):**

```sql
-- Reindex to prevent bloat
REINDEX INDEX CONCURRENTLY idx_documents_household_active;
REINDEX INDEX CONCURRENTLY idx_tasks_household_status_due;

-- Vacuum to reclaim space
VACUUM ANALYZE documents;
VACUUM ANALYZE tasks;
VACUUM ANALYZE expenses;

-- Check index usage
SELECT schemaname, tablename, indexname, idx_scan
FROM pg_stat_user_indexes
WHERE idx_scan < 100  -- Unused indexes
ORDER BY idx_scan;
```

---

## API Performance

### Pagination Best Practices

**Cursor-based pagination for large datasets:**

```python
# Instead of offset-based (slow for large offsets)
@router.get("/api/documents")
async def list_documents(
    cursor: Optional[str] = None,
    limit: int = 20
):
    query = db.query(Document).filter(...)

    if cursor:
        # Decode cursor (base64 encoded last_id + last_timestamp)
        last_id, last_timestamp = decode_cursor(cursor)
        query = query.filter(
            or_(
                Document.uploaded_at < last_timestamp,
                and_(
                    Document.uploaded_at == last_timestamp,
                    Document.id < last_id
                )
            )
        )

    documents = query.order_by(
        desc(Document.uploaded_at),
        desc(Document.id)
    ).limit(limit + 1).all()

    has_more = len(documents) > limit
    if has_more:
        documents = documents[:limit]

    next_cursor = None
    if has_more and documents:
        next_cursor = encode_cursor(
            documents[-1].id,
            documents[-1].uploaded_at
        )

    return {
        "data": documents,
        "pagination": {
            "next_cursor": next_cursor,
            "has_more": has_more
        }
    }
```

### Response Compression

**Enable gzip compression:**

```python
from fastapi.middleware.gzip import GZipMiddleware

app.add_middleware(GZipMiddleware, minimum_size=1000)
```

### Async/Await for I/O

**Use async for all I/O operations:**

```python
# Good: Async I/O
@router.post("/api/documents/upload")
async def upload_document(
    file: UploadFile,
    current_user: User = Depends(get_current_user)
):
    # Upload to storage (async)
    file_url = await storage_service.upload(file)

    # Save to database (async)
    document = await document_service.create(file_url, current_user)

    # Classify in background (don't await)
    asyncio.create_task(classification_service.classify(document.id))

    return document

# Bad: Blocking I/O
def upload_document_blocking():
    file_url = storage_service.upload_sync(file)  # Blocks thread
    document = document_service.create_sync(file_url)
    classification_service.classify_sync(document.id)  # Blocks request
    return document
```

### Background Tasks

**Use background tasks for non-critical operations:**

```python
from fastapi import BackgroundTasks

@router.post("/api/documents/upload")
async def upload_document(
    file: UploadFile,
    background_tasks: BackgroundTasks,
    current_user: User = Depends(get_current_user)
):
    # Upload and create document (synchronous)
    file_url = await storage_service.upload(file)
    document = await document_service.create(file_url, current_user)

    # Classify in background (doesn't block response)
    background_tasks.add_task(
        classification_service.classify,
        document.id
    )

    # Send notification in background
    background_tasks.add_task(
        notification_service.send,
        user_id=current_user.id,
        message="Document uploaded successfully"
    )

    return document
```

---

## Storage Scaling

### File Size Optimization

**Image Compression:**

```python
from PIL import Image
from io import BytesIO

async def compress_image(file: UploadFile, quality: int = 85) -> bytes:
    """Compress image before upload to save storage and bandwidth"""

    image_data = await file.read()
    image = Image.open(BytesIO(image_data))

    # Resize if too large (max 2048px on longest side)
    max_size = 2048
    if max(image.size) > max_size:
        image.thumbnail((max_size, max_size), Image.Resampling.LANCZOS)

    # Convert to RGB if necessary (RGBA -> RGB)
    if image.mode in ('RGBA', 'LA', 'P'):
        background = Image.new('RGB', image.size, (255, 255, 255))
        background.paste(image, mask=image.split()[-1] if image.mode == 'RGBA' else None)
        image = background

    # Compress
    output = BytesIO()
    image.save(output, format='JPEG', quality=quality, optimize=True)
    return output.getvalue()
```

**Client-side compression (future):**
- Use browser-side compression before upload
- Reduces upload time and bandwidth
- Libraries: `browser-image-compression`, `compressorjs`

### Storage Lifecycle

**Archive old documents (Month 12+):**

```python
# Move documents older than 1 year to cheaper storage tier
async def archive_old_documents():
    cutoff_date = datetime.now() - timedelta(days=365)

    old_documents = await db.query(Document).filter(
        Document.uploaded_at < cutoff_date,
        Document.is_archived == False
    ).all()

    for doc in old_documents:
        # Move to archive storage (S3 Glacier, etc.)
        await storage_service.move_to_archive(doc.file_url)
        doc.is_archived = True

    await db.commit()
```

### CDN Optimization

**Cloudflare CDN (if migrating from Supabase):**

```
┌──────────┐       ┌──────────┐       ┌──────────┐
│  Client  │──────►│Cloudflare│──────►│ Storage  │
│          │       │   CDN    │       │ (R2/S3)  │
└──────────┘       └──────────┘       └──────────┘
                        │
                        │ Cache Hit (90%)
                        │ < 50ms response
                        ▼
                   ┌──────────┐
                   │   Edge   │
                   │  Cache   │
                   └──────────┘
```

**Cache Configuration:**
```
Cache-Control: public, max-age=31536000, immutable  # 1 year for documents
Cache-Control: public, max-age=3600                 # 1 hour for thumbnails
```

---

## AI Classification Optimization

### Batch Processing

**Process multiple documents in one API call:**

```python
async def classify_documents_batch(document_ids: List[str]):
    """Classify multiple documents in single LLM API call"""

    documents = await db.query(Document).filter(
        Document.id.in_(document_ids)
    ).all()

    # Create batch prompt
    batch_prompt = build_batch_classification_prompt(documents)

    # Single API call for multiple documents (saves $$)
    response = await claude_client.messages.create(
        model="claude-haiku-20250110",
        max_tokens=2000,
        messages=[{"role": "user", "content": batch_prompt}]
    )

    # Parse batch response
    classifications = parse_batch_response(response.content)

    # Update all documents
    for doc_id, classification in classifications.items():
        await update_document_classification(doc_id, classification)
```

### Prompt Optimization

**Reduce token usage:**

```python
# Bad: Verbose prompt (500 tokens)
VERBOSE_PROMPT = """
Please carefully analyze the provided document image.
Classify it into one of the following categories...
[Long explanation of each category]...
Also extract metadata if applicable...
[Detailed instructions for each field]...
"""

# Good: Concise prompt (100 tokens)
CONCISE_PROMPT = """
Classify document:
Categories: receipt, invoice, bill, bank_statement, tax, medical, id, other

Extract (if financial):
- date (YYYY-MM-DD)
- amount (number)
- merchant (string)

JSON response only.
"""

# Result: 5x token reduction = 5x cost reduction
```

### Caching Classification Results

**Cache by file hash (avoid re-classifying duplicates):**

```python
import hashlib

async def classify_with_cache(document: Document):
    # Calculate file hash
    file_content = await storage_service.get_file(document.file_url)
    file_hash = hashlib.sha256(file_content).hexdigest()

    # Check cache
    cached = await redis.get(f"classification:{file_hash}")
    if cached:
        return json.loads(cached)

    # Classify
    result = await classification_service.classify(document)

    # Cache result (30 days)
    await redis.setex(
        f"classification:{file_hash}",
        2592000,  # 30 days
        json.dumps(result)
    )

    return result
```

### Fallback to Cheaper Models

**Use cheaper model for simple classifications:**

```python
async def smart_classify(document: Document):
    # Simple classification: filename + file type
    simple_result = filename_classifier.classify(document.filename)

    if simple_result.confidence > 0.8:
        # High confidence from simple classifier, skip LLM (save $$)
        return simple_result

    # Low confidence, use LLM
    return await llm_classifier.classify(document)
```

---

## Caching Strategy

### Redis Caching Architecture

```
┌────────────┐
│   Client   │
└──────┬─────┘
       │
       ▼
┌────────────────────────────────────────┐
│         FastAPI Application            │
│                                        │
│  ┌──────────────────────────────────┐ │
│  │      Cache Middleware            │ │
│  │  Check Redis before DB query     │ │
│  └──────────────┬───────────────────┘ │
│                 │                      │
│         Cache Miss      Cache Hit     │
│                 │            │         │
│                 ▼            │         │
│  ┌──────────────────────┐   │         │
│  │    PostgreSQL        │   │         │
│  │   (Source of Truth)  │   │         │
│  └──────────────┬───────┘   │         │
│                 │            │         │
│                 │  Write to Cache      │
│                 ▼            │         │
│  ┌─────────────────────────┐│         │
│  │        Redis            ││         │
│  │   (Cache Layer)         ││         │
│  │  - Session data         ││         │
│  │  - Query results        ││         │
│  │  - API rate limits      ││         │
│  └─────────────────────────┘│         │
│                              │         │
└──────────────────────────────┴─────────┘
```

### Cache Key Strategy

```python
from functools import wraps
import json
import hashlib

def cache_result(ttl: int = 3600):
    """Decorator to cache function results in Redis"""

    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            # Generate cache key from function name + args
            key_data = f"{func.__name__}:{json.dumps(args)}:{json.dumps(kwargs)}"
            cache_key = f"cache:{hashlib.md5(key_data.encode()).hexdigest()}"

            # Check cache
            cached = await redis.get(cache_key)
            if cached:
                return json.loads(cached)

            # Execute function
            result = await func(*args, **kwargs)

            # Cache result
            await redis.setex(cache_key, ttl, json.dumps(result))

            return result

        return wrapper
    return decorator

# Usage
@cache_result(ttl=300)  # Cache for 5 minutes
async def get_household_documents(household_id: str, filters: dict):
    return await db.query(Document).filter(...).all()
```

### What to Cache

| Data Type | TTL | Strategy | Invalidation |
|-----------|-----|----------|--------------|
| **User sessions** | 7 days | Redis | On logout |
| **Document list** | 5 minutes | Redis | On create/update/delete |
| **Task list** | 2 minutes | Redis | On create/update/complete |
| **Budget summary** | 1 hour | Redis | On expense create |
| **Analytics** | 24 hours | Redis | On new day |
| **Category lists** | 1 week | Redis | On category change |
| **API rate limits** | 1 minute | Redis | Rolling window |

### Cache Invalidation

```python
class CacheService:
    async def invalidate_document_cache(self, household_id: str):
        """Invalidate all document-related caches for household"""

        patterns = [
            f"cache:get_household_documents:{household_id}:*",
            f"cache:get_document_count:{household_id}",
            f"cache:get_recent_documents:{household_id}"
        ]

        for pattern in patterns:
            keys = await redis.keys(pattern)
            if keys:
                await redis.delete(*keys)

# Usage
@router.post("/api/documents")
async def create_document(...):
    document = await document_service.create(...)

    # Invalidate cache
    await cache_service.invalidate_document_cache(document.household_id)

    return document
```

---

## Infrastructure Scaling

### Vertical Scaling (Railway)

**POC → MVP:**
- Railway Free Tier: 512MB RAM, 1 vCPU
- Upgrade to Starter: $5/month (1GB RAM, 1 vCPU)

**MVP → Growth:**
- Pro Plan: $20/month (4GB RAM, 2 vCPU)
- Database: Increase to 2GB RAM, 1 vCPU ($10/month)

**Growth → Scale:**
- Custom Plan: 8GB+ RAM, 4+ vCPU ($50+/month)
- Read replicas: Add as needed

### Horizontal Scaling (Future - Month 18+)

**Load Balancer → Multiple API Instances:**

```
┌────────────┐
│   Client   │
└──────┬─────┘
       │
       ▼
┌─────────────────┐
│ Load Balancer   │
│  (Railway/AWS)  │
└────────┬────────┘
         │
    ┌────┴────┬────────┬────────┐
    ▼         ▼        ▼        ▼
┌────────┐┌────────┐┌────────┐┌────────┐
│ API #1 ││ API #2 ││ API #3 ││ API #4 │
└────┬───┘└────┬───┘└────┬───┘└────┬───┘
     │         │         │         │
     └─────────┴─────────┴─────────┘
                    │
                    ▼
          ┌──────────────────┐
          │   PostgreSQL     │
          │  (Primary + RR)  │
          └──────────────────┘
```

### Auto-scaling Configuration (AWS/GCP - Future)

```yaml
# Kubernetes HPA (Horizontal Pod Autoscaler)
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: homefy-api
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: homefy-api
  minReplicas: 2
  maxReplicas: 10
  metrics:
  - type: Resource
    resource:
      name: cpu
      target:
        type: Utilization
        averageUtilization: 70
  - type: Resource
    resource:
      name: memory
      target:
        type: Utilization
        averageUtilization: 80
```

---

## Cost Optimization

### Cost Breakdown & Projections

| Service | POC | MVP (Month 3) | Growth (Month 12) | Scale (Month 24) |
|---------|-----|---------------|-------------------|------------------|
| **Backend (Railway)** | $0 | $5 | $20 | $100 |
| **Database (Railway)** | $0 | $0 | $10 | $50 |
| **Storage (Supabase)** | $0 | $7 | $71 | $500 |
| **LLM API (Claude)** | $1 | $20 | $200 | $1,500 |
| **Redis (Upstash)** | $0 | $0 | $10 | $50 |
| **Monitoring (Sentry)** | $0 | $0 | $29 | $99 |
| **CDN/Bandwidth** | $0 | $5 | $50 | $300 |
| **Total/Month** | **$1** | **$37** | **$390** | **$2,599** |
| **Cost/User/Month** | $0.01 | $0.01 | $0.02 | $0.01 |

### Cost Optimization Strategies

**1. LLM API Costs (Biggest cost driver)**

```python
# Reduce classification costs by 60%:

# Before: $0.002/document
- Use concise prompts (reduce input tokens)
- Batch processing (10 docs/call instead of 1)
- Cache results by file hash (avoid re-classification)
- Fallback to simple classifier when confidence high

# After: $0.0008/document (60% reduction)
```

**2. Storage Costs**

```python
# Reduce storage costs by 40%:

- Compress images before upload (quality=85 instead of 100)
- Resize large images (max 2048px instead of original)
- Archive old documents to cheaper tier (S3 Glacier)
- Implement deduplication (same file uploaded twice)

# Result: 100GB → 60GB effective storage
```

**3. Database Costs**

```python
# Reduce database load by 50%:

- Implement Redis caching (5min TTL for lists)
- Use materialized views for analytics
- Pagination with cursor (avoid large offsets)
- Connection pooling (reuse connections)

# Result: Database queries reduced by 50%
```

---

## Monitoring & Alerts

### Key Metrics to Track

**Performance Metrics:**
```python
# Use Prometheus + Grafana or Sentry Performance

from prometheus_client import Counter, Histogram, Gauge

# Request metrics
request_count = Counter('api_requests_total', 'Total API requests', ['endpoint', 'method', 'status'])
request_duration = Histogram('api_request_duration_seconds', 'Request duration', ['endpoint'])

# Database metrics
db_query_duration = Histogram('db_query_duration_seconds', 'Query duration', ['query_name'])
db_connection_pool = Gauge('db_connection_pool_size', 'Connection pool size')

# Business metrics
documents_uploaded = Counter('documents_uploaded_total', 'Documents uploaded')
classifications_performed = Counter('classifications_total', 'Classifications', ['category'])
tasks_completed = Counter('tasks_completed_total', 'Tasks completed')
```

**Cost Metrics:**
```python
# Track costs in real-time

llm_cost = Counter('llm_api_cost_usd', 'LLM API costs')
storage_cost = Gauge('storage_cost_usd_monthly', 'Monthly storage cost')
total_monthly_cost = Gauge('total_cost_usd_monthly', 'Total monthly cost')
```

### Alert Thresholds

```yaml
alerts:
  # Performance
  - name: API_SLOW
    condition: p95_latency > 500ms
    severity: warning
    action: Investigate slow queries

  - name: API_DOWN
    condition: error_rate > 5%
    severity: critical
    action: Page on-call engineer

  # Resources
  - name: DATABASE_CONNECTIONS_HIGH
    condition: connection_pool_usage > 80%
    severity: warning
    action: Scale up connection pool

  - name: STORAGE_FULL
    condition: storage_usage > 80%
    severity: warning
    action: Review storage usage, consider cleanup

  # Costs
  - name: LLM_COST_SPIKE
    condition: daily_llm_cost > $50
    severity: warning
    action: Review classification volume

  - name: MONTHLY_COST_EXCEEDED
    condition: monthly_cost > budget * 1.2
    severity: critical
    action: Investigate cost drivers
```

### Dashboards

**Key Dashboard Metrics:**

1. **API Performance Dashboard**
   - Request rate (req/sec)
   - Response time (p50, p95, p99)
   - Error rate (%)
   - Active users

2. **Database Dashboard**
   - Query performance (top 10 slowest)
   - Connection pool usage
   - Cache hit rate
   - Table sizes

3. **Business Metrics Dashboard**
   - Daily active users
   - Documents uploaded/day
   - Tasks created/completed
   - Expenses logged

4. **Cost Dashboard**
   - Daily LLM API spend
   - Storage usage & cost
   - Infrastructure costs
   - Cost per user

---

## Scaling Roadmap

### POC → MVP (Month 0-3)

**Focus:** Stability and basic performance
- ✅ Implement database indexes (already in schema)
- ✅ Add basic caching (Redis for sessions)
- ✅ Optimize LLM prompts (reduce tokens)
- ✅ Enable response compression (gzip)
- ✅ Monitor costs and performance

### MVP → Growth (Month 3-12)

**Focus:** Handle 10x user growth
- Add Redis for query caching
- Implement materialized views for analytics
- Add connection pooling (PgBouncer)
- Migrate to Cloudflare R2 (if storage costs >$50/month)
- Implement cursor-based pagination
- Add read replicas for analytics

### Growth → Scale (Month 12-24)

**Focus:** Handle 100x user growth
- Horizontal scaling (multiple API instances)
- Database partitioning (by household_id)
- CDN for static assets
- Advanced caching strategies
- Implement background job queue (Celery/RQ)
- Consider microservices for AI classification

---

## Summary

Homefy's architecture is designed to:
1. **Start simple:** Use managed services, avoid premature optimization
2. **Monitor closely:** Track performance and costs from day one
3. **Scale incrementally:** Add optimizations as needed, not before
4. **Maintain low cost/user:** Target $0.01-0.02 per user per month

**Key Success Metrics:**
- Response time p95 < 500ms across all phases
- Cost per user < $0.02/month
- 99%+ uptime from MVP onwards
- LLM classification < $0.001/document

---

**Document Status:** ✅ Complete
**Last Updated:** 2025-11-07
**Next Review:** Month 3 (MVP completion)
