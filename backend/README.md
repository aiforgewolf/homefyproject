# Homefy Backend API

FastAPI-based REST API for the Homefy AI Family Assistant application.

## Features

- **Authentication**: JWT-based authentication with access and refresh tokens
- **Document Management**: Upload, classify, and manage household documents
- **Task Management**: Create, assign, and track household tasks
- **Finance Tracking**: Track expenses, income, and budgets
- **AI Classification**: Automatic document classification using Claude Haiku or Ollama
- **Household Management**: Multi-user household support with role-based access

## Tech Stack

- **Framework**: FastAPI 0.104+
- **Database**: PostgreSQL 15+ with async SQLAlchemy 2.0
- **Authentication**: JWT tokens with python-jose
- **File Storage**: Supabase Storage
- **AI/ML**: Anthropic Claude Haiku API (with Ollama alternative)
- **Validation**: Pydantic v2
- **Testing**: pytest with async support

## Project Structure

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI app initialization
│   ├── core/
│   │   ├── config.py        # Settings and environment
│   │   ├── security.py      # JWT, password hashing
│   │   └── database.py      # Database connection
│   ├── models/              # SQLAlchemy models
│   │   ├── user.py
│   │   ├── document.py
│   │   ├── task.py
│   │   ├── finance.py
│   │   └── category.py
│   ├── schemas/             # Pydantic schemas
│   │   ├── auth.py
│   │   ├── document.py
│   │   ├── task.py
│   │   └── finance.py
│   ├── api/
│   │   └── v1/
│   │       ├── auth.py      # Authentication endpoints
│   │       ├── documents.py # Document CRUD
│   │       ├── tasks.py     # Task management
│   │       └── finance.py   # Expenses/income
│   ├── services/            # Business logic
│   │   ├── auth_service.py
│   │   ├── document_service.py
│   │   ├── storage_service.py
│   │   └── ai_classification.py
│   └── utils/
│       ├── dependencies.py  # FastAPI dependencies
│       └── exceptions.py    # Custom exceptions
├── tests/
├── alembic/                 # Database migrations
├── requirements.txt
└── README.md
```

## Setup Instructions

### Prerequisites

- Python 3.11 or higher
- PostgreSQL 15+
- Supabase account (for file storage)
- Anthropic API key (for Claude Haiku) OR Ollama installed locally

### 1. Clone Repository

```bash
cd backend
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables

```bash
cp .env.example .env
```

Edit `.env` and fill in your values:

```bash
# Generate a secure secret key
openssl rand -hex 32

# Required variables:
SECRET_KEY="your-generated-secret-key"
DATABASE_URL="postgresql+asyncpg://user:password@localhost:5432/homefy"
SUPABASE_URL="https://your-project.supabase.co"
SUPABASE_KEY="your-supabase-service-role-key"
ANTHROPIC_API_KEY="sk-ant-api03-your-key-here"
```

### 5. Set Up Database

Create a PostgreSQL database:

```bash
createdb homefy
```

Run the database schema:

```bash
psql homefy < ../architecture/DATABASE_SCHEMA.sql
```

Or use Alembic migrations:

```bash
alembic upgrade head
```

### 6. Run the Application

**Development mode (with auto-reload):**

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Production mode:**

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

The API will be available at:
- API: http://localhost:8000
- Interactive Docs (Swagger): http://localhost:8000/docs
- Alternative Docs (ReDoc): http://localhost:8000/redoc

## API Documentation

### Authentication

#### Register User
```http
POST /api/v1/auth/register
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "SecurePass123",
  "full_name": "John Doe"
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "access_token": "eyJ...",
    "refresh_token": "eyJ...",
    "token_type": "bearer",
    "expires_in": 900
  },
  "user": {
    "id": "uuid",
    "email": "user@example.com",
    "full_name": "John Doe",
    "is_active": true
  }
}
```

#### Login
```http
POST /api/v1/auth/login
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "SecurePass123"
}
```

#### Get Current User
```http
GET /api/v1/auth/me
Authorization: Bearer <access_token>
```

#### Refresh Token
```http
POST /api/v1/auth/refresh
Content-Type: application/json

{
  "refresh_token": "eyJ..."
}
```

#### Logout
```http
POST /api/v1/auth/logout
Content-Type: application/json

{
  "refresh_token": "eyJ..."
}
```

### Documents (TODO - Implement)

```http
GET    /api/v1/documents              # List documents
POST   /api/v1/documents/upload       # Upload document
GET    /api/v1/documents/{id}         # Get document
PATCH  /api/v1/documents/{id}         # Update document
DELETE /api/v1/documents/{id}         # Delete document
POST   /api/v1/documents/{id}/classify # Trigger classification
```

### Tasks (TODO - Implement)

```http
GET    /api/v1/tasks              # List tasks
POST   /api/v1/tasks              # Create task
GET    /api/v1/tasks/{id}         # Get task
PATCH  /api/v1/tasks/{id}         # Update task
DELETE /api/v1/tasks/{id}         # Delete task
PATCH  /api/v1/tasks/{id}/complete # Mark complete
```

### Expenses (TODO - Implement)

```http
GET    /api/v1/expenses           # List expenses
POST   /api/v1/expenses           # Create expense
GET    /api/v1/expenses/{id}      # Get expense
PATCH  /api/v1/expenses/{id}      # Update expense
DELETE /api/v1/expenses/{id}      # Delete expense
```

## Database Migrations

### Create a New Migration

```bash
alembic revision --autogenerate -m "Description of changes"
```

### Apply Migrations

```bash
alembic upgrade head
```

### Rollback Migration

```bash
alembic downgrade -1
```

## Testing

### Run All Tests

```bash
pytest
```

### Run with Coverage

```bash
pytest --cov=app --cov-report=html
```

### Run Specific Test File

```bash
pytest tests/test_auth.py
```

## Code Quality

### Format Code

```bash
black app/
isort app/
```

### Lint Code

```bash
flake8 app/
```

### Type Checking

```bash
mypy app/
```

## Deployment

### Using Docker

```bash
docker build -t homefy-backend .
docker run -p 8000:8000 --env-file .env homefy-backend
```

### Using Railway

1. Create a new project on Railway
2. Connect your GitHub repository
3. Add PostgreSQL database
4. Set environment variables
5. Deploy

### Environment Variables for Production

```bash
ENVIRONMENT=production
DEBUG=False
DATABASE_URL=<railway-postgres-url>
SECRET_KEY=<secure-secret-key>
SUPABASE_URL=<your-supabase-url>
SUPABASE_KEY=<your-supabase-key>
ANTHROPIC_API_KEY=<your-anthropic-key>
SENTRY_DSN=<your-sentry-dsn>
```

## Architecture

### Authentication Flow

1. User registers → User + Household + HouseholdMember created
2. User logs in → JWT access token (15min) + refresh token (7 days)
3. Access token expires → Refresh using refresh token
4. User logs out → Refresh token revoked

### Security

- **Password Hashing**: bcrypt with 12 rounds
- **JWT Tokens**: HS256 algorithm with secure secret key
- **CORS**: Configured for specific origins only
- **Rate Limiting**: 100 requests/minute (general), 5 requests/minute (auth)
- **Input Validation**: Pydantic schemas on all endpoints
- **SQL Injection Prevention**: Parameterized queries via SQLAlchemy

### Database Design

- **Soft Deletes**: Resources marked as deleted, not removed
- **Timestamps**: All tables have created_at and updated_at
- **Relationships**: Proper foreign keys with cascade rules
- **Indexes**: Strategic indexes on frequently queried columns
- **Triggers**: Automatic updated_at timestamp updates

## Troubleshooting

### Database Connection Issues

```bash
# Check PostgreSQL is running
pg_isready

# Test connection
psql homefy

# Check connection string in .env
echo $DATABASE_URL
```

### Import Errors

```bash
# Ensure virtual environment is activated
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

### API Not Starting

```bash
# Check port 8000 is not in use
lsof -i :8000

# Check logs for errors
uvicorn app.main:app --log-level debug
```

## Next Steps

### Week 2-3 Implementation

1. **Document Service**: Implement file upload, storage, and AI classification
2. **Task Service**: Implement task CRUD, assignment, and completion
3. **Finance Service**: Implement expense/income tracking and budgets
4. **API Endpoints**: Complete all endpoints from API design guidelines
5. **Testing**: Write unit and integration tests (70%+ coverage goal)

### Week 4 Polish

1. **Rate Limiting**: Implement per-endpoint rate limits
2. **Caching**: Add Redis caching for frequently accessed data
3. **Monitoring**: Set up Sentry error tracking
4. **Documentation**: Complete API documentation with examples
5. **Performance**: Optimize database queries and add indexes

## Contributing

1. Create a new branch for your feature
2. Write tests for new functionality
3. Ensure all tests pass
4. Format code with black and isort
5. Submit a pull request

## License

Proprietary - Homefy AI Family Assistant

## Contact

For questions or support, contact the development team.
