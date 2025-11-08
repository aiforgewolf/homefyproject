# Homefy API Design Guidelines

**Version:** 1.0
**Date:** 2025-11-07
**Status:** Active

---

## Table of Contents
1. [RESTful API Principles](#restful-api-principles)
2. [URL Structure & Naming Conventions](#url-structure--naming-conventions)
3. [HTTP Methods](#http-methods)
4. [Request Format](#request-format)
5. [Response Format](#response-format)
6. [Error Handling](#error-handling)
7. [Authentication](#authentication)
8. [Pagination](#pagination)
9. [Filtering, Sorting, and Search](#filtering-sorting-and-search)
10. [Versioning](#versioning)
11. [Rate Limiting](#rate-limiting)
12. [API Documentation](#api-documentation)

---

## RESTful API Principles

### Core Principles

1. **Resource-Oriented:** URLs represent resources (nouns), not actions (verbs)
2. **Stateless:** Each request contains all necessary information
3. **HTTP Methods:** Use standard HTTP methods correctly (GET, POST, PUT, PATCH, DELETE)
4. **Status Codes:** Return appropriate HTTP status codes
5. **JSON Format:** All requests and responses use JSON
6. **Idempotency:** GET, PUT, DELETE operations are idempotent

### Base URL

```
Production:  https://homefy-api.railway.app/api
Staging:     https://homefy-api-staging.railway.app/api
Development: http://localhost:8000/api
```

---

## URL Structure & Naming Conventions

### General Rules

1. **Use kebab-case for URLs:** `/api/expense-categories` (not camelCase or snake_case)
2. **Use plural nouns for resources:** `/api/documents` (not `/api/document`)
3. **Use hierarchical structure for relationships:** `/api/households/{id}/members`
4. **Keep URLs short and descriptive:** Max 3-4 levels deep
5. **Avoid verbs in URLs:** Use HTTP methods to represent actions

### Correct Examples

```
✅ GET    /api/documents
✅ POST   /api/documents
✅ GET    /api/documents/{id}
✅ PUT    /api/documents/{id}
✅ DELETE /api/documents/{id}
✅ PATCH  /api/tasks/{id}/complete
✅ GET    /api/households/{id}/members
```

### Incorrect Examples

```
❌ GET    /api/getDocuments
❌ POST   /api/document/create
❌ GET    /api/document/{id}
❌ DELETE /api/deleteDocument/{id}
❌ GET    /api/tasks/get-by-status
```

### Resource Naming Patterns

| Pattern | Example | Use Case |
|---------|---------|----------|
| Collection | `GET /api/documents` | List all resources |
| Specific resource | `GET /api/documents/{id}` | Get single resource |
| Nested resource | `GET /api/households/{id}/members` | Get related resources |
| Action on resource | `PATCH /api/tasks/{id}/complete` | Non-CRUD operation |
| Filtered collection | `GET /api/documents?category=receipt` | Filter resources |

---

## HTTP Methods

### Standard CRUD Operations

| Method | Operation | Idempotent | Safe | Body |
|--------|-----------|------------|------|------|
| **GET** | Retrieve resource(s) | ✅ | ✅ | No |
| **POST** | Create new resource | ❌ | ❌ | Yes |
| **PUT** | Replace entire resource | ✅ | ❌ | Yes |
| **PATCH** | Update partial resource | ❌ | ❌ | Yes |
| **DELETE** | Delete resource | ✅ | ❌ | No |

### Usage Guidelines

#### GET - Retrieve Resources

```http
GET /api/documents
GET /api/documents/{id}
GET /api/tasks?status=pending&priority=high
```

- Must not modify server state
- Should be cacheable
- Can include query parameters for filtering

#### POST - Create Resources

```http
POST /api/documents
Content-Type: application/json

{
  "household_id": "uuid",
  "filename": "receipt.jpg",
  "category_id": "uuid"
}
```

- Creates a new resource
- Returns `201 Created` with `Location` header
- Returns created resource in response body

#### PUT - Replace Resource

```http
PUT /api/documents/{id}
Content-Type: application/json

{
  "title": "Updated title",
  "description": "Updated description",
  "category_id": "new-uuid"
}
```

- Replaces entire resource
- Idempotent (same request multiple times = same result)
- Returns `200 OK` with updated resource

#### PATCH - Partial Update

```http
PATCH /api/documents/{id}
Content-Type: application/json

{
  "title": "New title only"
}
```

- Updates only specified fields
- Returns `200 OK` with updated resource
- Preferred over PUT for partial updates

#### DELETE - Remove Resource

```http
DELETE /api/documents/{id}
```

- Soft deletes resource (sets `is_deleted = true`)
- Returns `204 No Content` (no body)
- Idempotent (deleting again returns same result)

### Special Action Endpoints

For actions that don't fit CRUD, use PATCH with descriptive sub-resources:

```http
PATCH /api/tasks/{id}/complete
PATCH /api/tasks/{id}/assign
POST  /api/documents/{id}/classify
POST  /api/expenses/bulk-import
```

---

## Request Format

### Content Type

All requests with body must use `Content-Type: application/json`

```http
POST /api/tasks
Content-Type: application/json

{
  "title": "Pay electricity bill",
  "due_date": "2025-11-15"
}
```

### File Uploads

Use `multipart/form-data` for file uploads:

```http
POST /api/documents/upload
Content-Type: multipart/form-data

------WebKitFormBoundary
Content-Disposition: form-data; name="file"; filename="receipt.jpg"
Content-Type: image/jpeg

[binary data]
------WebKitFormBoundary
Content-Disposition: form-data; name="household_id"

uuid-value
------WebKitFormBoundary--
```

### Request Body Schema

Use consistent naming:
- **snake_case** for JSON keys (matches Python backend)
- **ISO 8601** for dates: `"2025-11-07"`, `"2025-11-07T10:30:00Z"`
- **UUIDs** for IDs: `"123e4567-e89b-12d3-a456-426614174000"`

```json
{
  "title": "String",
  "description": "String (optional)",
  "due_date": "2025-11-07",
  "priority": "high",
  "household_id": "uuid",
  "assigned_to": "uuid",
  "tags": ["tag1", "tag2"]
}
```

---

## Response Format

### Standard Success Response

All successful responses follow this structure:

```json
{
  "success": true,
  "data": {
    "id": "uuid",
    "title": "Document title",
    "created_at": "2025-11-07T10:30:00Z"
  }
}
```

For list responses:

```json
{
  "success": true,
  "data": [
    {"id": "uuid-1", "title": "Item 1"},
    {"id": "uuid-2", "title": "Item 2"}
  ],
  "pagination": {
    "total": 50,
    "page": 1,
    "per_page": 20,
    "total_pages": 3
  }
}
```

### HTTP Status Codes

Use appropriate status codes:

| Code | Meaning | Use Case |
|------|---------|----------|
| **200** | OK | Successful GET, PUT, PATCH |
| **201** | Created | Successful POST (resource created) |
| **204** | No Content | Successful DELETE |
| **400** | Bad Request | Invalid input, validation error |
| **401** | Unauthorized | Missing or invalid authentication |
| **403** | Forbidden | Authenticated but not authorized |
| **404** | Not Found | Resource doesn't exist |
| **409** | Conflict | Resource conflict (duplicate) |
| **422** | Unprocessable Entity | Validation error (detailed) |
| **429** | Too Many Requests | Rate limit exceeded |
| **500** | Internal Server Error | Unexpected server error |
| **503** | Service Unavailable | Temporary server issue |

### Response Headers

Include helpful headers:

```http
HTTP/1.1 201 Created
Content-Type: application/json
Location: /api/documents/uuid-123
X-Request-ID: req-abc-123
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 95
X-RateLimit-Reset: 1699999999
```

---

## Error Handling

### Error Response Structure

All errors follow a consistent format:

```json
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Validation failed",
    "details": [
      {
        "field": "due_date",
        "message": "Due date must be in the future",
        "code": "INVALID_DATE"
      }
    ],
    "request_id": "req-abc-123",
    "timestamp": "2025-11-07T10:30:00Z"
  }
}
```

### Error Codes

Use consistent, machine-readable error codes:

| Code | HTTP Status | Description |
|------|-------------|-------------|
| `VALIDATION_ERROR` | 400, 422 | Input validation failed |
| `AUTHENTICATION_REQUIRED` | 401 | No auth token provided |
| `INVALID_TOKEN` | 401 | Token expired or invalid |
| `PERMISSION_DENIED` | 403 | User lacks permission |
| `RESOURCE_NOT_FOUND` | 404 | Resource doesn't exist |
| `DUPLICATE_RESOURCE` | 409 | Resource already exists |
| `RATE_LIMIT_EXCEEDED` | 429 | Too many requests |
| `FILE_TOO_LARGE` | 413 | File exceeds size limit |
| `INVALID_FILE_TYPE` | 400 | File type not allowed |
| `CLASSIFICATION_FAILED` | 500 | AI classification error |
| `INTERNAL_ERROR` | 500 | Unexpected server error |

### Validation Errors (422)

```json
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Validation failed",
    "details": [
      {
        "field": "email",
        "message": "Invalid email format",
        "code": "INVALID_FORMAT",
        "value": "notanemail"
      },
      {
        "field": "password",
        "message": "Password must be at least 8 characters",
        "code": "TOO_SHORT",
        "min_length": 8
      }
    ]
  }
}
```

### Authentication Errors (401)

```json
{
  "success": false,
  "error": {
    "code": "INVALID_TOKEN",
    "message": "Access token has expired",
    "timestamp": "2025-11-07T10:30:00Z"
  }
}
```

### Not Found Errors (404)

```json
{
  "success": false,
  "error": {
    "code": "RESOURCE_NOT_FOUND",
    "message": "Document not found",
    "resource_type": "document",
    "resource_id": "uuid-123"
  }
}
```

---

## Authentication

### JWT Bearer Token

All authenticated endpoints require JWT token in header:

```http
GET /api/documents
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

### Authentication Flow

```
1. POST /api/auth/register → {access_token, refresh_token, user}
2. POST /api/auth/login    → {access_token, refresh_token, user}
3. Include token in all requests
4. POST /api/auth/refresh  → {access_token, refresh_token} (when token expires)
5. POST /api/auth/logout   → Invalidate tokens
```

### Token Expiration

- **Access Token:** 15 minutes
- **Refresh Token:** 7 days

### Handling Expired Tokens

Client should:
1. Receive `401 INVALID_TOKEN` error
2. Call `POST /api/auth/refresh` with refresh token
3. Retry original request with new access token
4. If refresh fails → redirect to login

---

## Pagination

### Query Parameters

```http
GET /api/documents?page=2&per_page=20
```

| Parameter | Default | Max | Description |
|-----------|---------|-----|-------------|
| `page` | 1 | - | Page number (1-indexed) |
| `per_page` | 20 | 100 | Items per page |

### Response Format

```json
{
  "success": true,
  "data": [...],
  "pagination": {
    "total": 150,
    "page": 2,
    "per_page": 20,
    "total_pages": 8,
    "has_next": true,
    "has_prev": true,
    "next_page": 3,
    "prev_page": 1
  }
}
```

### Cursor-Based Pagination (Future)

For real-time feeds, use cursor-based:

```http
GET /api/documents?cursor=eyJpZCI6InV1aWQifQ&limit=20
```

```json
{
  "data": [...],
  "pagination": {
    "next_cursor": "eyJpZCI6InV1aWQifQ",
    "has_more": true
  }
}
```

---

## Filtering, Sorting, and Search

### Filtering

Use query parameters with field names:

```http
GET /api/documents?category=receipt&status=ready
GET /api/tasks?status=pending&priority=high&assigned_to=uuid
GET /api/expenses?start_date=2025-11-01&end_date=2025-11-30
```

**Date Ranges:**
```http
GET /api/expenses?date_from=2025-11-01&date_to=2025-11-30
```

**Multiple Values (OR):**
```http
GET /api/tasks?status=pending,in_progress
```

**Numeric Ranges:**
```http
GET /api/expenses?amount_min=50&amount_max=200
```

### Sorting

Use `sort` parameter with field name and direction:

```http
GET /api/documents?sort=-uploaded_at
GET /api/tasks?sort=due_date
GET /api/expenses?sort=-amount,expense_date
```

- Prefix with `-` for descending order
- No prefix or `+` for ascending order
- Comma-separated for multiple fields

### Search

Use `q` parameter for full-text search:

```http
GET /api/documents?q=receipt+groceries
GET /api/tasks?q=bill+payment
```

For advanced search (future):
```http
GET /api/documents/search?q=tax+documents&date_from=2024-01-01
```

### Combining Filters, Sort, Search, Pagination

```http
GET /api/expenses?
  category=groceries&
  date_from=2025-11-01&
  date_to=2025-11-30&
  sort=-expense_date&
  page=2&
  per_page=20
```

---

## Versioning

### URL Versioning (Not Used in POC)

For future major versions:

```http
GET /api/v2/documents
```

**POC Strategy:** No versioning initially. When needed:
- Add version to URL: `/api/v2/`
- Maintain backward compatibility for at least 6 months
- Deprecation warnings in response headers

### API Evolution

**Non-Breaking Changes (Safe):**
- Adding new optional fields
- Adding new endpoints
- Adding new query parameters
- Adding new error codes

**Breaking Changes (Require New Version):**
- Removing fields
- Renaming fields
- Changing field types
- Changing authentication method
- Removing endpoints

---

## Rate Limiting

### Limits by Endpoint Type

| Endpoint Type | Limit | Window |
|---------------|-------|--------|
| Authentication (`/api/auth/*`) | 5 requests | 1 minute |
| File Upload (`/api/documents/upload`) | 10 uploads | 1 minute |
| General API | 100 requests | 1 minute |
| Search/Analytics | 20 requests | 1 minute |

### Rate Limit Headers

```http
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 87
X-RateLimit-Reset: 1699999999
```

### Rate Limit Exceeded Response

```http
HTTP/1.1 429 Too Many Requests
Retry-After: 45

{
  "success": false,
  "error": {
    "code": "RATE_LIMIT_EXCEEDED",
    "message": "Too many requests. Please try again in 45 seconds.",
    "retry_after": 45,
    "limit": 100,
    "window": "1 minute"
  }
}
```

---

## API Documentation

### OpenAPI/Swagger

All endpoints documented with OpenAPI 3.0 spec:

- **Development:** http://localhost:8000/docs
- **Production:** https://homefy-api.railway.app/docs

### Endpoint Documentation Template

Each endpoint must document:

```yaml
/api/documents/{id}:
  get:
    summary: Get document by ID
    description: Retrieve a single document with full details
    tags:
      - Documents
    parameters:
      - name: id
        in: path
        required: true
        schema:
          type: string
          format: uuid
    responses:
      200:
        description: Successful response
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/DocumentResponse'
      404:
        description: Document not found
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/ErrorResponse'
    security:
      - BearerAuth: []
```

---

## Complete API Endpoint Reference

### Authentication

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| POST | `/api/auth/register` | Register new user | No |
| POST | `/api/auth/login` | Login user | No |
| POST | `/api/auth/refresh` | Refresh access token | Refresh token |
| POST | `/api/auth/logout` | Logout user | Yes |
| POST | `/api/auth/forgot-password` | Request password reset (future) | No |
| POST | `/api/auth/reset-password` | Reset password (future) | No |

### Users

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| GET | `/api/users/me` | Get current user profile | Yes |
| PATCH | `/api/users/me` | Update current user profile | Yes |
| DELETE | `/api/users/me` | Delete account (future) | Yes |

### Households

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| GET | `/api/households` | List user's households | Yes |
| POST | `/api/households` | Create new household | Yes |
| GET | `/api/households/{id}` | Get household details | Yes |
| PATCH | `/api/households/{id}` | Update household | Yes |
| DELETE | `/api/households/{id}` | Delete household | Yes (owner) |
| GET | `/api/households/{id}/members` | List household members | Yes |
| POST | `/api/households/{id}/members` | Add member by invite code | Yes |
| DELETE | `/api/households/{id}/members/{user_id}` | Remove member | Yes (owner/admin) |

### Documents

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| GET | `/api/documents` | List documents | Yes |
| POST | `/api/documents/upload` | Upload document | Yes |
| GET | `/api/documents/{id}` | Get document details | Yes |
| PATCH | `/api/documents/{id}` | Update document metadata | Yes |
| DELETE | `/api/documents/{id}` | Delete document (soft) | Yes |
| POST | `/api/documents/{id}/classify` | Trigger classification | Yes |
| GET | `/api/documents/categories` | List categories | Yes |

### Tasks

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| GET | `/api/tasks` | List tasks | Yes |
| POST | `/api/tasks` | Create task | Yes |
| GET | `/api/tasks/{id}` | Get task details | Yes |
| PATCH | `/api/tasks/{id}` | Update task | Yes |
| DELETE | `/api/tasks/{id}` | Delete task | Yes |
| PATCH | `/api/tasks/{id}/complete` | Mark task complete | Yes |
| PATCH | `/api/tasks/{id}/assign` | Assign task to user | Yes |
| GET | `/api/tasks/categories` | List task categories | Yes |

### Expenses

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| GET | `/api/expenses` | List expenses | Yes |
| POST | `/api/expenses` | Create expense | Yes |
| GET | `/api/expenses/{id}` | Get expense details | Yes |
| PATCH | `/api/expenses/{id}` | Update expense | Yes |
| DELETE | `/api/expenses/{id}` | Delete expense | Yes |
| GET | `/api/expenses/categories` | List expense categories | Yes |

### Income

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| GET | `/api/income` | List income entries | Yes |
| POST | `/api/income` | Create income entry | Yes |
| GET | `/api/income/{id}` | Get income details | Yes |
| PATCH | `/api/income/{id}` | Update income | Yes |
| DELETE | `/api/income/{id}` | Delete income | Yes |

### Budgets

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| GET | `/api/budgets` | Get household budgets | Yes |
| POST | `/api/budgets` | Set category budget | Yes |
| PATCH | `/api/budgets/{id}` | Update budget | Yes |
| DELETE | `/api/budgets/{id}` | Delete budget | Yes |
| GET | `/api/budgets/monthly-summary` | Get monthly summary | Yes |

### Analytics

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| GET | `/api/analytics/spending` | Spending by category | Yes |
| GET | `/api/analytics/trends` | Spending trends over time | Yes |
| GET | `/api/analytics/budget-vs-actual` | Budget vs actual comparison | Yes |

---

## FastAPI Implementation Examples

### Example: Document List Endpoint

```python
from fastapi import APIRouter, Depends, Query
from typing import List, Optional
from datetime import date

router = APIRouter(prefix="/api/documents", tags=["Documents"])

@router.get("", response_model=DocumentListResponse)
async def list_documents(
    # Filtering
    category: Optional[str] = Query(None, description="Filter by category slug"),
    status: Optional[str] = Query(None, description="Filter by classification status"),
    start_date: Optional[date] = Query(None, description="Filter by uploaded after date"),
    end_date: Optional[date] = Query(None, description="Filter by uploaded before date"),

    # Search
    q: Optional[str] = Query(None, description="Search in filename and title"),

    # Sorting
    sort: str = Query("-uploaded_at", description="Sort field (prefix - for desc)"),

    # Pagination
    page: int = Query(1, ge=1, description="Page number"),
    per_page: int = Query(20, ge=1, le=100, description="Items per page"),

    # Authentication
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    List all documents for the current user's household.

    - **category**: Filter by category slug (e.g., 'receipt', 'invoice')
    - **status**: Filter by classification status (e.g., 'ready', 'processing')
    - **start_date**: Show documents uploaded after this date
    - **end_date**: Show documents uploaded before this date
    - **q**: Search term for filename or title
    - **sort**: Sort field with optional - prefix for descending
    - **page**: Page number (1-indexed)
    - **per_page**: Number of items per page (max 100)
    """

    # Build query
    query = db.query(Document).filter(
        Document.household_id == current_user.household_id,
        Document.is_deleted == False
    )

    # Apply filters
    if category:
        query = query.join(DocumentCategory).filter(DocumentCategory.slug == category)
    if status:
        query = query.filter(Document.classification_status == status)
    if start_date:
        query = query.filter(Document.uploaded_at >= start_date)
    if end_date:
        query = query.filter(Document.uploaded_at <= end_date)
    if q:
        query = query.filter(
            or_(
                Document.filename.ilike(f"%{q}%"),
                Document.title.ilike(f"%{q}%")
            )
        )

    # Apply sorting
    sort_field, sort_dir = parse_sort_param(sort)
    if sort_dir == "desc":
        query = query.order_by(desc(getattr(Document, sort_field)))
    else:
        query = query.order_by(asc(getattr(Document, sort_field)))

    # Get total count
    total = query.count()

    # Apply pagination
    offset = (page - 1) * per_page
    documents = query.offset(offset).limit(per_page).all()

    # Build response
    return DocumentListResponse(
        success=True,
        data=documents,
        pagination=PaginationMeta(
            total=total,
            page=page,
            per_page=per_page,
            total_pages=(total + per_page - 1) // per_page
        )
    )
```

---

**Document Status:** ✅ Complete - Ready for implementation
**Last Updated:** 2025-11-07
**Next Review:** After POC completion (Week 4)
