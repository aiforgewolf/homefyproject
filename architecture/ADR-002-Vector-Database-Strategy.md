# ADR-002: Vector Database Strategy for Semantic Search

**Status:** Accepted
**Date:** 2025-11-07
**Decision Makers:** Technical Architect, Backend Developer, AI/ML Engineer
**Impacts:** Database architecture, search capabilities, infrastructure costs

---

## Context

Homefy will eventually need semantic search capabilities to allow users to find documents using natural language queries like:
- "Find my passport"
- "Show me tax documents from 2023"
- "Where's the receipt for the laptop I bought?"

This requires:
1. Generating vector embeddings of document content (text from OCR)
2. Storing these embeddings in a vector database
3. Performing similarity search queries

### Requirements

**Functional:**
- Store 1536-dimensional vectors (OpenAI ada-002 embedding size)
- Support cosine similarity search
- Handle 1K-100K documents (POC → MVP scale)
- Query response time <500ms for p95

**Non-Functional:**
- Cost: Minimize infrastructure costs during POC
- Simplicity: Avoid additional database/service management
- Migration path: Easy to scale up later if needed

**Timeline:**
- POC (Week 1-4): Schema setup only, no implementation
- MVP Phase 2: Implement semantic search feature

---

## Options Considered

### Option 1: pgvector (PostgreSQL Extension)

**Description:** Use pgvector extension in our existing PostgreSQL database.

**Pros:**
- ✅ **Zero additional cost** - Uses existing PostgreSQL instance
- ✅ **No new infrastructure** - One database for everything
- ✅ **Mature and stable** - 10K+ GitHub stars, battle-tested
- ✅ **ACID guarantees** - Transactional consistency with main data
- ✅ **Simple deployment** - Just enable extension
- ✅ **SQL queries** - Use familiar SQL syntax
- ✅ **Sufficient performance** - Sub-second queries for 100K vectors
- ✅ **Hybrid queries** - Easy to combine vector + metadata filters

**Cons:**
- ❌ **Slower than specialized DBs** - 2-5x slower than Pinecone/Weaviate
- ❌ **Limited scale** - Performance degrades beyond 1M vectors
- ❌ **Resource sharing** - Competes for resources with OLTP queries
- ❌ **Basic features** - No built-in clustering, reranking, etc.

**Cost:**
- POC: $0 (included in Railway PostgreSQL)
- MVP: $0-10/month (may need larger instance)
- **Total Year 1:** ~$0-120

**Performance:**
- Query latency: 100-500ms for 100K vectors
- Indexing: IVFFlat for speed, HNSW for accuracy (future)
- Throughput: 100-500 queries/second

**Example Query:**
```sql
SELECT id, filename,
       1 - (embedding <=> '[query_vector]'::vector) AS similarity
FROM document_embeddings
WHERE document_id IN (
  SELECT id FROM documents WHERE household_id = 'xxx'
)
ORDER BY embedding <=> '[query_vector]'::vector
LIMIT 10;
```

---

### Option 2: Pinecone (Managed Vector DB)

**Description:** Use Pinecone, a specialized managed vector database.

**Pros:**
- ✅ **Best performance** - Optimized for vector search
- ✅ **Easy scaling** - Handles millions of vectors easily
- ✅ **Managed service** - No infrastructure management
- ✅ **Advanced features** - Metadata filtering, namespaces, hybrid search
- ✅ **Great DX** - Simple API, good documentation

**Cons:**
- ❌ **Cost** - $70/month minimum (Starter plan)
- ❌ **Additional service** - Another dependency to manage
- ❌ **Data sync** - Must keep in sync with PostgreSQL
- ❌ **No transactions** - Eventual consistency between DBs
- ❌ **Vendor lock-in** - Proprietary service

**Cost:**
- POC: $70/month (no free tier for production)
- MVP: $70-200/month
- **Total Year 1:** ~$840-2,400

**Performance:**
- Query latency: 20-100ms
- Indexing: Real-time
- Throughput: 1000s queries/second

---

### Option 3: Weaviate (Open Source Vector DB)

**Description:** Self-host Weaviate, an open-source vector database.

**Pros:**
- ✅ **Open source** - No licensing costs
- ✅ **High performance** - Fast vector search
- ✅ **Advanced features** - Hybrid search, GraphQL, multi-tenancy
- ✅ **Flexible deployment** - Can self-host or use cloud
- ✅ **No vendor lock-in** - Can move anywhere

**Cons:**
- ❌ **Infrastructure required** - Must manage server (~$20-50/month)
- ❌ **DevOps overhead** - Setup, monitoring, backups
- ❌ **Data sync** - Must keep in sync with PostgreSQL
- ❌ **Complexity** - More complex than pgvector
- ❌ **Learning curve** - New technology to learn

**Cost:**
- POC: $20-50/month (server rental)
- MVP: $50-150/month (larger instance)
- **Total Year 1:** ~$600-1,800

**Performance:**
- Query latency: 50-200ms
- Indexing: Real-time
- Throughput: 500-1000 queries/second

---

### Option 4: Qdrant (Open Source Vector DB)

**Description:** Self-host Qdrant, a modern vector database with Rust performance.

**Pros:**
- ✅ **Open source** - Free to use
- ✅ **Excellent performance** - Written in Rust, very fast
- ✅ **Modern API** - REST + gRPC
- ✅ **Good filtering** - Strong metadata filtering
- ✅ **Active development** - Growing community

**Cons:**
- ❌ **Infrastructure required** - Must manage server (~$20-50/month)
- ❌ **Newer technology** - Less mature than alternatives
- ❌ **DevOps overhead** - Setup, monitoring, backups
- ❌ **Data sync** - Must keep in sync with PostgreSQL

**Cost:** Similar to Weaviate (~$600-1,800/year)
**Performance:** Similar to Weaviate

---

### Option 5: Chroma (Embedded Vector DB)

**Description:** Use Chroma, an embedded vector database.

**Pros:**
- ✅ **Simple** - Embedded in application
- ✅ **Free** - No infrastructure costs
- ✅ **Good for development** - Easy local testing

**Cons:**
- ❌ **Not production-ready** - Limited scale, no HA
- ❌ **Single instance** - Can't distribute load
- ❌ **Limited features** - Basic functionality only

**Cost:** $0
**Not suitable for production use**

---

## Decision

**Chosen Option: pgvector (Option 1)** for POC and MVP, with planned migration path to dedicated vector DB if needed.

### Rationale

1. **Start Simple, Scale Later**
   - POC needs database schema, not implementation
   - pgvector provides easy path to add semantic search in MVP Phase 2
   - Can migrate to specialized DB later if performance becomes issue
   - Avoids premature optimization

2. **Zero Additional Cost**
   - Railway PostgreSQL already provisioned
   - No additional service fees ($70-200/month savings vs Pinecone)
   - Cost savings critical during POC/early MVP

3. **Operational Simplicity**
   - One database to manage instead of two
   - No data synchronization complexity
   - No additional deployment/monitoring
   - Reduces DevOps burden on small team

4. **Sufficient Performance for MVP Scale**
   - pgvector handles 100K vectors with sub-500ms queries
   - MVP target: 1K-10K families = 50K-500K documents
   - Performance acceptable for this scale
   - Can add HNSW indexes if needed (PostgreSQL 16+)

5. **ACID Guarantees & Hybrid Queries**
   - Transactional consistency between documents and embeddings
   - Easy to combine vector search with filters (household_id, date, category)
   - SQL familiarity for team

6. **Clear Migration Path**
   - If scaling issues arise (>500K documents, >500ms latency):
     - Migrate to Pinecone (managed, $70/month)
     - Or self-host Qdrant/Weaviate ($50/month)
   - Abstraction layer makes migration straightforward

### Implementation

**Database Schema (Already in DATABASE_SCHEMA.sql):**
```sql
CREATE TABLE document_embeddings (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    document_id UUID NOT NULL REFERENCES documents(id) ON DELETE CASCADE,
    embedding vector(1536),  -- OpenAI ada-002 dimension
    content_text TEXT,       -- OCR-extracted text
    chunk_index INTEGER DEFAULT 0,
    created_at TIMESTAMPTZ DEFAULT NOW(),

    CONSTRAINT unique_document_chunk UNIQUE (document_id, chunk_index)
);

-- IVFFlat index for fast approximate search
CREATE INDEX idx_document_embeddings_embedding
ON document_embeddings
USING ivfflat (embedding vector_cosine_ops)
WITH (lists = 100);  -- Adjust based on data volume
```

**Python Service (Future - MVP Phase 2):**
```python
from pgvector.sqlalchemy import Vector
import openai

class SemanticSearchService:
    async def index_document(self, document_id: str, file_url: str):
        # 1. Extract text from document (OCR)
        text = await self.ocr_service.extract_text(file_url)

        # 2. Generate embedding
        embedding = await self.generate_embedding(text)

        # 3. Store in database
        db_embedding = DocumentEmbedding(
            document_id=document_id,
            embedding=embedding,
            content_text=text
        )
        self.db.add(db_embedding)
        await self.db.commit()

    async def generate_embedding(self, text: str) -> list[float]:
        response = openai.Embedding.create(
            input=text,
            model="text-embedding-ada-002"
        )
        return response['data'][0]['embedding']

    async def search(self, query: str, household_id: str, limit: int = 10):
        # 1. Generate query embedding
        query_embedding = await self.generate_embedding(query)

        # 2. Perform vector search with household filter
        results = await self.db.execute(
            """
            SELECT d.*,
                   1 - (de.embedding <=> :query_embedding::vector) AS similarity
            FROM documents d
            JOIN document_embeddings de ON d.id = de.document_id
            WHERE d.household_id = :household_id
              AND d.is_deleted = FALSE
            ORDER BY de.embedding <=> :query_embedding::vector
            LIMIT :limit
            """,
            {
                "query_embedding": query_embedding,
                "household_id": household_id,
                "limit": limit
            }
        )
        return results.fetchall()
```

**Index Tuning:**
```sql
-- For small datasets (<10K vectors): Use IVFFlat with lists = 10-50
CREATE INDEX CONCURRENTLY idx_embeddings_small
ON document_embeddings USING ivfflat (embedding vector_cosine_ops)
WITH (lists = 50);

-- For medium datasets (10K-100K vectors): Use IVFFlat with lists = 100-500
CREATE INDEX CONCURRENTLY idx_embeddings_medium
ON document_embeddings USING ivfflat (embedding vector_cosine_ops)
WITH (lists = 100);

-- For large datasets (>100K vectors): Consider HNSW (PostgreSQL 16+)
-- CREATE INDEX idx_embeddings_hnsw
-- ON document_embeddings USING hnsw (embedding vector_cosine_ops);
```

---

## Consequences

### Positive

- **Zero cost increase:** No additional infrastructure needed
- **Simple architecture:** One database for all data
- **Fast implementation:** Can add semantic search in 1-2 weeks
- **Transactional consistency:** Embeddings always in sync with documents
- **Hybrid queries:** Easy to combine vector + metadata filters
- **Familiar technology:** Team already knows PostgreSQL

### Negative

- **Performance ceiling:** May struggle beyond 500K-1M vectors
- **Resource contention:** Vector queries compete with OLTP workload
- **Limited features:** No built-in reranking, clustering, etc.
- **Manual scaling:** Need to monitor and tune indexes manually

### Risks & Mitigation

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| Performance degradation at scale | Medium | Medium | Monitor query latency, plan migration to Pinecone if >500ms p95 |
| Resource contention with OLTP | Low | Medium | Use read replicas for search, separate connection pools |
| Index maintenance overhead | Low | Low | Automate index rebuilds, monitor index bloat |
| Embedding costs (OpenAI API) | Medium | Medium | Batch embeddings, cache common queries, consider local embeddings |

**Migration Trigger Points:**
- Query latency p95 > 500ms consistently
- Document count > 500K
- Search traffic > 1000 queries/minute
- User complaints about search slowness

**Migration Plan:**
1. Abstract vector search behind service interface
2. When trigger point hit, evaluate Pinecone vs self-hosted Qdrant
3. Implement dual-write to both databases during migration
4. Gradually shift read traffic to new database
5. Deprecate pgvector once migration complete

---

## Review Timeline

- **Week 4 (POC):** Verify schema is set up correctly
- **Month 3 (MVP Phase 2):** Implement semantic search, measure performance
- **Month 6:** Review performance at scale, decide if migration needed
- **Month 12:** Reassess based on growth trajectory

---

## Future Considerations

**Embedding Model Evolution:**
- Currently: OpenAI ada-002 (1536 dimensions, $0.0001/1K tokens)
- Future: Consider local embeddings (sentence-transformers) to eliminate API costs
- pgvector supports any dimension, easy to swap models

**Advanced Features (Future):**
- **Hybrid search:** Combine vector + full-text search (PostgreSQL supports both)
- **Reranking:** Use cross-encoder to rerank top results
- **Multi-modal search:** Search by image similarity (future)
- **Semantic caching:** Cache embeddings for common queries

**Scaling Beyond pgvector:**
- If migration needed, Pinecone is first choice (managed, reliable)
- If cost-sensitive, self-host Qdrant (best performance/cost)
- Keep abstraction layer to make migration painless

---

**Decision Made By:** Technical Architect
**Approved By:** Backend Developer, AI/ML Engineer
**Implementation Owner:** AI/ML Engineer (Phase 2), Backend Developer
