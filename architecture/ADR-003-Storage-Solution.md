# ADR-003: File Storage Solution for Documents

**Status:** Accepted
**Date:** 2025-11-07
**Decision Makers:** Technical Architect, Backend Developer, DevOps Engineer
**Impacts:** File storage, costs, deployment complexity, data security

---

## Context

Homefy requires secure, reliable storage for user-uploaded documents (images, PDFs). Files can be:
- Receipts, bills, tax documents (images: JPG, PNG)
- Multi-page documents (PDFs)
- Medical records, personal identification

### Requirements

**Functional:**
- Store images (JPG, PNG) and PDFs up to 10MB each
- Serve files securely (pre-signed URLs)
- Handle 50-100 users uploading 5-10 docs/month during POC
- Scale to 1K-10K users for MVP (5K-100K documents)

**Non-Functional:**
- Cost: Minimize storage costs (<$10/month during POC)
- Security: Files must be private, not publicly accessible
- Performance: <2s upload time, <1s download time
- Reliability: 99.9%+ uptime, data durability

**Storage Estimate:**
- POC: 100 users × 10 docs × 2MB avg = **2GB**
- MVP: 10K users × 50 docs × 2MB avg = **1TB**

---

## Options Considered

### Option 1: Supabase Storage

**Description:** Use Supabase's managed storage (built on AWS S3).

**Pros:**
- ✅ **Free tier:** 1GB storage free (sufficient for POC)
- ✅ **Easy integration:** Simple API, good documentation
- ✅ **Security built-in:** Row-level security, pre-signed URLs
- ✅ **CDN included:** Global edge caching (fast downloads)
- ✅ **Automatic backups:** Built-in redundancy
- ✅ **Image transformations:** Resize, optimize images on-the-fly
- ✅ **PostgreSQL integration:** Same ecosystem as our database

**Cons:**
- ❌ **Storage limits:** 1GB free, then $0.021/GB/month
- ❌ **Vendor lock-in:** Supabase-specific API (though S3-compatible)
- ❌ **Bandwidth costs:** $0.09/GB egress (after free tier)
- ❌ **Limited control:** Less flexibility than raw S3

**Cost:**
- POC (2GB): $0 (under free tier) or ~$0.02/month
- MVP (100GB): $2.10/month storage + ~$5/month bandwidth = **$7/month**
- MVP (1TB): $21/month storage + ~$50/month bandwidth = **$71/month**

**Performance:**
- Upload: <2s for 5MB file
- Download: <1s (CDN-cached)
- Uptime: 99.9% SLA

**Example Usage:**
```python
from supabase import create_client

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

# Upload file
def upload_document(file: bytes, filename: str, household_id: str):
    path = f"{household_id}/{uuid4()}-{filename}"
    response = supabase.storage.from_("documents").upload(path, file)
    return response

# Generate pre-signed URL (expires in 1 hour)
def get_download_url(file_path: str):
    url = supabase.storage.from_("documents").create_signed_url(
        file_path,
        expires_in=3600
    )
    return url
```

---

### Option 2: AWS S3 Direct

**Description:** Use AWS S3 directly for storage.

**Pros:**
- ✅ **Industry standard:** Most reliable, battle-tested
- ✅ **Very cheap storage:** $0.023/GB/month (Standard)
- ✅ **Flexible:** Full control, many features
- ✅ **Scalable:** Handles petabytes easily
- ✅ **No vendor lock-in:** Standard S3 API
- ✅ **Lifecycle policies:** Auto-archive old files

**Cons:**
- ❌ **Complexity:** Must configure buckets, IAM, CORS, etc.
- ❌ **No free tier:** Pay from day one
- ❌ **DevOps overhead:** Must manage security, backups, monitoring
- ❌ **Bandwidth costs:** $0.09/GB egress (expensive)
- ❌ **No CDN included:** Must set up CloudFront separately
- ❌ **More code:** More integration work than Supabase

**Cost:**
- POC (2GB): $0.05/month storage + ~$1/month requests = **$1/month**
- MVP (100GB): $2.30/month storage + ~$5/month bandwidth = **$7/month**
- MVP (1TB): $23/month storage + ~$50/month bandwidth = **$73/month**

**Performance:** Similar to Supabase (S3-based)

---

### Option 3: Cloudflare R2

**Description:** Cloudflare's S3-compatible object storage.

**Pros:**
- ✅ **Zero egress fees:** No bandwidth charges (huge savings)
- ✅ **S3-compatible:** Easy migration from S3
- ✅ **Cheap storage:** $0.015/GB/month
- ✅ **Cloudflare CDN:** Built-in edge caching
- ✅ **No vendor lock-in:** S3 API compatible

**Cons:**
- ❌ **Newer service:** Less mature than S3 (launched 2022)
- ❌ **Setup complexity:** Must configure Cloudflare account, buckets
- ❌ **DevOps overhead:** Similar to S3
- ❌ **Free tier limited:** 10GB storage, 1M Class A ops/month

**Cost:**
- POC (2GB): $0 (under free tier)
- MVP (100GB): $1.50/month storage + $0 egress = **$1.50/month**
- MVP (1TB): $15/month storage + $0 egress = **$15/month**

**Performance:**
- Upload: <2s
- Download: <1s (CDN-cached)
- Uptime: 99.9% (relatively new, less proven)

---

### Option 4: Self-Hosted MinIO

**Description:** Self-host MinIO (S3-compatible) on Railway or VPS.

**Pros:**
- ✅ **Full control:** Own the infrastructure
- ✅ **S3-compatible:** Easy migration path
- ✅ **No per-GB fees:** Fixed server cost

**Cons:**
- ❌ **Infrastructure cost:** $20-50/month for server
- ❌ **DevOps overhead:** Must manage server, backups, monitoring
- ❌ **Complexity:** Most complex option
- ❌ **Reliability concerns:** Single point of failure (unless multi-node)
- ❌ **Bandwidth costs:** Server bandwidth limits
- ❌ **No CDN:** Must set up separately

**Cost:**
- POC: $20/month (minimum server)
- MVP: $50-100/month (larger server + bandwidth)

**Not recommended for POC/MVP - too complex, too expensive**

---

### Option 5: PostgreSQL Database (BYTEA)

**Description:** Store files directly in PostgreSQL as binary data.

**Pros:**
- ✅ **Simple:** No additional service
- ✅ **Transactional:** ACID guarantees with metadata

**Cons:**
- ❌ **Database bloat:** Significantly increases DB size
- ❌ **Performance issues:** Slows down queries, backups
- ❌ **No CDN:** Slower file serving
- ❌ **Expensive:** Railway charges more for larger DB
- ❌ **Backup overhead:** Backups include all files (slow, expensive)

**Not recommended - anti-pattern for file storage**

---

## Decision

**Chosen Option: Supabase Storage (Option 1)** for POC and early MVP, with migration path to Cloudflare R2 if costs become an issue.

### Rationale

1. **Free Tier Perfect for POC**
   - 1GB free storage covers entire POC (2GB needed, but can manage)
   - Zero cost during validation phase
   - Can start immediately with no payment method

2. **Simplest Integration**
   - Simple API, excellent documentation
   - Pre-built security (RLS, pre-signed URLs)
   - No AWS account, IAM, bucket policies to configure
   - Reduces time to market by 1-2 days vs S3

3. **Built-in CDN & Image Optimization**
   - Global edge caching (faster downloads)
   - Image transformations (resize, compress) on-the-fly
   - No need to set up CloudFront separately

4. **Same Ecosystem as PostgreSQL**
   - Already using Supabase for potential future features
   - Consistent auth model if we add Supabase Auth later
   - Single vendor relationship (simpler billing)

5. **Acceptable Cost Scaling**
   - At 100GB (early MVP): ~$7/month (same as S3)
   - At 1TB (mature MVP): ~$71/month (vs $73 S3)
   - If costs become issue, migrate to R2 ($15/month for 1TB)

6. **Migration Path Clear**
   - If storage costs exceed $50/month, migrate to Cloudflare R2
   - S3-compatible API makes migration straightforward
   - Can implement abstraction layer for easy swap

### Implementation

**Storage Bucket Setup:**
```typescript
// Supabase console configuration
Bucket name: homefy-documents
Public: false (private bucket)
File size limit: 10MB
Allowed MIME types: image/jpeg, image/png, application/pdf

// Security policies (RLS)
// Users can only access files from their household
CREATE POLICY "Users can upload to own household"
ON storage.objects FOR INSERT
WITH CHECK (
  auth.uid() IN (
    SELECT user_id FROM household_members
    WHERE household_id = (storage.foldername(name))[1]::uuid
  )
);

CREATE POLICY "Users can read own household files"
ON storage.objects FOR SELECT
USING (
  auth.uid() IN (
    SELECT user_id FROM household_members
    WHERE household_id = (storage.foldername(name))[1]::uuid
  )
);
```

**Backend Service:**
```python
from supabase import create_client, Client
from fastapi import UploadFile, HTTPException
import os
from uuid import uuid4

class StorageService:
    def __init__(self):
        self.supabase: Client = create_client(
            os.getenv("SUPABASE_URL"),
            os.getenv("SUPABASE_SERVICE_KEY")
        )
        self.bucket = "homefy-documents"

    async def upload_file(
        self,
        file: UploadFile,
        household_id: str
    ) -> str:
        """Upload file to Supabase Storage"""

        # Generate unique filename
        file_ext = Path(file.filename).suffix
        unique_filename = f"{uuid4()}{file_ext}"
        file_path = f"{household_id}/{unique_filename}"

        # Read file content
        file_content = await file.read()

        # Upload to Supabase
        response = self.supabase.storage.from_(self.bucket).upload(
            file_path,
            file_content,
            file_options={
                "content-type": file.content_type,
                "cache-control": "3600",
                "upsert": "false"
            }
        )

        if response.get("error"):
            raise HTTPException(500, f"Upload failed: {response['error']}")

        return file_path

    async def get_file_url(
        self,
        file_path: str,
        expires_in: int = 3600
    ) -> str:
        """Generate pre-signed URL for file access"""

        response = self.supabase.storage.from_(self.bucket).create_signed_url(
            file_path,
            expires_in
        )

        if response.get("error"):
            raise HTTPException(404, "File not found")

        return response["signedURL"]

    async def delete_file(self, file_path: str) -> bool:
        """Delete file from storage"""

        response = self.supabase.storage.from_(self.bucket).remove([file_path])

        return not response.get("error")

    async def get_file_metadata(self, file_path: str) -> dict:
        """Get file metadata (size, type, etc.)"""

        response = self.supabase.storage.from_(self.bucket).list(
            path=os.path.dirname(file_path),
            search=os.path.basename(file_path)
        )

        if not response or response.get("error"):
            raise HTTPException(404, "File not found")

        return response[0] if response else None
```

**Image Optimization (Supabase Transform):**
```python
def get_thumbnail_url(file_path: str) -> str:
    """Get optimized thumbnail URL"""

    base_url = f"{SUPABASE_URL}/storage/v1/object/public/{bucket}/{file_path}"

    # Add transformation parameters
    return f"{base_url}?width=200&height=200&resize=cover&quality=80"
```

**Abstraction Layer (for future migration):**
```python
from abc import ABC, abstractmethod

class FileStorage(ABC):
    @abstractmethod
    async def upload(self, file: UploadFile, path: str) -> str:
        pass

    @abstractmethod
    async def get_url(self, path: str, expires_in: int) -> str:
        pass

    @abstractmethod
    async def delete(self, path: str) -> bool:
        pass

class SupabaseStorage(FileStorage):
    # Implementation above
    pass

class CloudflareR2Storage(FileStorage):
    # Future implementation
    pass

# Dependency injection
def get_storage() -> FileStorage:
    return SupabaseStorage()  # Easy to swap later
```

---

## Consequences

### Positive

- **Zero cost during POC:** 1GB free tier covers testing phase
- **Fast implementation:** Can integrate in 1 day vs 2-3 days for S3
- **Built-in security:** Pre-signed URLs, RLS policies
- **CDN included:** Fast global file serving
- **Image optimization:** Automatic resizing, compression
- **Simple deployment:** No additional infrastructure

### Negative

- **Vendor lock-in:** Supabase-specific API (mitigated by abstraction layer)
- **Cost scaling:** At 1TB, costs ~$71/month (vs $15 on R2)
- **Storage limits:** Must monitor usage, upgrade plan as needed
- **Less control:** Can't fine-tune caching, lifecycle policies

### Risks & Mitigation

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| Storage costs exceed budget | Medium | Medium | Monitor usage, migrate to R2 if >$50/month |
| Vendor price increase | Low | Medium | Abstraction layer enables easy migration |
| Supabase outage | Low | High | Use Supabase's 99.9% SLA, implement retry logic |
| File loss/corruption | Very Low | Critical | Supabase uses S3 backend (11 9s durability) |
| Bandwidth costs spike | Low | Medium | Implement CDN caching, compress images |

**Migration Trigger Points:**
- Storage costs exceed $50/month consistently
- Supabase experiences repeated outages
- Need more control over caching, lifecycle policies
- User base grows to 50K+ (1TB+ storage)

**Migration Plan to Cloudflare R2:**
1. Provision R2 bucket, configure CORS
2. Implement CloudflareR2Storage class
3. Dual-write to both Supabase and R2 for 1 week
4. Migrate existing files (batch job)
5. Switch read traffic to R2
6. Deprecate Supabase storage after validation
7. **Estimated effort:** 2-3 days, zero downtime

---

## Review Timeline

- **Week 4 (POC):** Review actual storage usage vs estimate
- **Month 3 (MVP):** Monitor costs, decide if migration to R2 needed
- **Month 6:** Reassess based on user growth and costs
- **Month 12:** Review long-term storage strategy (archival, lifecycle)

---

## Future Considerations

**File Lifecycle Management:**
- Archive old documents (>1 year) to cheaper storage tier
- Implement soft delete with 30-day recovery window
- Compress images aggressively for archived files

**Advanced Features:**
- **Virus scanning:** Integrate ClamAV or VirusTotal for uploads
- **OCR processing:** Extract text from images for search
- **Document versioning:** Keep history of document updates
- **Multi-region storage:** Store files closer to users (CDN helps)

**Cost Optimization:**
- Compress images before upload (client-side)
- Implement deduplication (hash-based)
- Use lazy loading for document previews
- Cache frequently accessed files in application

---

**Decision Made By:** Technical Architect
**Approved By:** Backend Developer, DevOps Engineer
**Implementation Owner:** Backend Developer
