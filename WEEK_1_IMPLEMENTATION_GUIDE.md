# Week 1 Implementation Guide
## Homefy POC - Foundation Sprint

**Sprint Duration:** Week 1 of 4
**Goal:** Establish technical foundation + working authentication + basic document upload
**Status:** Ready to Start

---

## Week 1 Success Criteria

By end of Week 1, we must have:
- [ ] Local development environment working for all team members
- [ ] Frontend and backend projects initialized and deployed
- [ ] User authentication fully functional (register, login, logout)
- [ ] Document upload working (without AI classification)
- [ ] Design system foundation implemented
- [ ] CI/CD pipelines operational

---

## Day-by-Day Build Plan

### Day 1 (Monday): Project Setup

**DevOps Engineer:**
- [ ] Create GitHub repository structure:
  ```
  homefyproject/
  ├── frontend/
  ├── backend/
  ├── docs/
  └── .github/workflows/
  ```
- [ ] Create `docker-compose.yml` for local PostgreSQL + Redis
- [ ] Write `.env.example` files for frontend and backend
- [ ] Setup GitHub Actions workflows (placeholder)

**Backend Developer:**
- [ ] Initialize FastAPI project:
  ```bash
  cd backend
  python -m venv venv
  source venv/bin/activate
  pip install fastapi uvicorn sqlalchemy psycopg2-binary pydantic python-jose bcrypt
  pip freeze > requirements.txt
  ```
- [ ] Create project structure:
  ```
  backend/
  ├── app/
  │   ├── __init__.py
  │   ├── main.py
  │   ├── core/
  │   │   ├── config.py
  │   │   ├── security.py
  │   │   └── database.py
  │   ├── models/
  │   │   └── user.py
  │   ├── schemas/
  │   │   └── user.py
  │   ├── api/
  │   │   └── routes/
  │   └── services/
  ├── tests/
  ├── requirements.txt
  └── .env.example
  ```
- [ ] Setup basic FastAPI app with health check endpoint
- [ ] Test locally: `uvicorn app.main:app --reload`

**Frontend Developer:**
- [ ] Initialize Next.js project:
  ```bash
  npx create-next-app@latest frontend --typescript --tailwind --app --no-src
  cd frontend
  npm install axios react-query @tanstack/react-query
  ```
- [ ] Create project structure:
  ```
  frontend/
  ├── app/
  │   ├── layout.tsx
  │   ├── page.tsx
  │   ├── (auth)/
  │   │   ├── login/
  │   │   └── register/
  │   └── (dashboard)/
  │       └── documents/
  ├── components/
  │   ├── ui/
  │   └── layout/
  ├── lib/
  │   ├── api.ts
  │   └── utils.ts
  ├── hooks/
  └── types/
  ```
- [ ] Test locally: `npm run dev`

**Technical Architect:**
- [ ] Create database schema SQL:
  ```sql
  -- Users table
  CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    full_name VARCHAR(255),
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
  );

  -- Documents table
  CREATE TABLE documents (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    filename VARCHAR(500) NOT NULL,
    storage_url TEXT NOT NULL,
    file_type VARCHAR(50),
    file_size INTEGER,
    category VARCHAR(100),
    classification_confidence DECIMAL(5,2),
    metadata JSONB,
    uploaded_at TIMESTAMP DEFAULT NOW()
  );

  CREATE INDEX idx_documents_user_id ON documents(user_id);
  CREATE INDEX idx_documents_category ON documents(category);
  ```
- [ ] Review Day 1 progress, unblock team members

**End of Day 1 Checkpoint:**
- Backend running locally on port 8000
- Frontend running locally on port 3000
- Database schema documented

---

### Day 2 (Tuesday): Authentication Backend

**Backend Developer:**
- [ ] Implement database models:
  - `app/models/user.py` - User SQLAlchemy model
  - Setup database connection in `app/core/database.py`
- [ ] Implement security utilities:
  - `app/core/security.py`:
    - `hash_password(password: str) -> str`
    - `verify_password(plain_password: str, hashed: str) -> bool`
    - `create_access_token(data: dict) -> str`
    - `verify_token(token: str) -> dict`
- [ ] Implement Pydantic schemas:
  - `app/schemas/user.py`:
    - `UserCreate` (email, password, full_name)
    - `UserLogin` (email, password)
    - `UserResponse` (id, email, full_name)
    - `Token` (access_token, token_type)
- [ ] Create authentication endpoints:
  - `POST /api/auth/register`:
    ```python
    @router.post("/register", response_model=UserResponse)
    async def register(user: UserCreate, db: Session = Depends(get_db)):
        # Check if user exists
        # Hash password
        # Create user in database
        # Return user data
    ```
  - `POST /api/auth/login`:
    ```python
    @router.post("/login", response_model=Token)
    async def login(credentials: UserLogin, db: Session = Depends(get_db)):
        # Verify user exists
        # Verify password
        # Create JWT token
        # Return token
    ```
  - `GET /api/auth/me`:
    ```python
    @router.get("/me", response_model=UserResponse)
    async def get_current_user(current_user: User = Depends(get_current_user)):
        # Return current user data
    ```
- [ ] Test endpoints with curl or Postman

**QA Engineer:**
- [ ] Write backend tests for authentication:
  - `tests/test_auth.py`:
    - Test user registration (success, duplicate email, invalid email)
    - Test login (success, wrong password, non-existent user)
    - Test token verification
    - Test protected endpoint access
- [ ] Run tests: `pytest tests/test_auth.py -v`
- [ ] Document test results

**Security Specialist:**
- [ ] Review authentication implementation:
  - Password hashing uses bcrypt with appropriate rounds (10-12)
  - JWT tokens have expiration (15 min for access token)
  - Tokens include user ID and email in payload
  - No sensitive data in JWT payload
- [ ] Define security requirements for file uploads (for Day 3)
- [ ] Create security checklist document

**End of Day 2 Checkpoint:**
- POST /api/auth/register working
- POST /api/auth/login working
- JWT tokens generated correctly
- Tests passing (70%+ coverage on auth)

---

### Day 3 (Wednesday): Authentication Frontend

**Frontend Developer:**
- [ ] Create API client:
  - `lib/api.ts`:
    ```typescript
    import axios from 'axios';

    const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

    export const api = axios.create({
      baseURL: API_BASE_URL,
      headers: { 'Content-Type': 'application/json' },
    });

    // Add token interceptor
    api.interceptors.request.use((config) => {
      const token = localStorage.getItem('access_token');
      if (token) {
        config.headers.Authorization = `Bearer ${token}`;
      }
      return config;
    });
    ```
- [ ] Implement authentication service:
  - `lib/auth.ts`:
    - `register(email, password, fullName)`
    - `login(email, password)`
    - `logout()`
    - `getCurrentUser()`
    - `isAuthenticated()`
- [ ] Create registration page:
  - `app/(auth)/register/page.tsx`:
    - Email input (validation: required, valid email format)
    - Password input (validation: min 8 chars, required)
    - Full name input (validation: required)
    - Submit button with loading state
    - Link to login page
    - Error message display
- [ ] Create login page:
  - `app/(auth)/login/page.tsx`:
    - Email input
    - Password input
    - Submit button with loading state
    - Link to registration page
    - Error message display
- [ ] Implement protected route wrapper:
  - `components/ProtectedRoute.tsx`:
    - Check if user is authenticated
    - Redirect to /login if not authenticated
    - Show loading state while checking
- [ ] Test authentication flow end-to-end

**UI/UX Designer:**
- [ ] Review implemented auth pages against design mockups
- [ ] Provide feedback on:
  - Form layout and spacing
  - Button states (default, hover, active, disabled)
  - Error message styling
  - Input field states (default, focus, error)
- [ ] Design loading states for forms
- [ ] Design success confirmation states

**QA Engineer:**
- [ ] Manual testing of auth flow:
  - Register new user (success case)
  - Register with existing email (error case)
  - Register with invalid email (validation)
  - Login with correct credentials
  - Login with wrong password
  - Access protected route without login (should redirect)
  - Logout functionality
- [ ] Write frontend tests:
  - `__tests__/auth.test.tsx`:
    - Test registration form validation
    - Test login form validation
    - Test API integration (mocked)
- [ ] Document bugs in GitHub Issues

**Mid-Week Sync:**
- [ ] Product Manager reviews progress
- [ ] Demo: Working registration and login
- [ ] Discuss any blockers or timeline adjustments

**End of Day 3 Checkpoint:**
- User can register via UI
- User can login via UI
- JWT token stored in localStorage
- Protected routes redirect unauthenticated users
- Error handling works for all auth flows

---

### Day 4 (Thursday): Document Upload Backend + Storage

**Backend Developer:**
- [ ] Setup Supabase Storage integration:
  - Create Supabase project at https://supabase.com
  - Get API URL and service key
  - Install: `pip install supabase`
  - Create `app/services/storage.py`:
    ```python
    from supabase import create_client

    class StorageService:
        def __init__(self):
            self.client = create_client(SUPABASE_URL, SUPABASE_KEY)

        def upload_file(self, file_data, filename, user_id):
            # Upload to Supabase Storage bucket
            # Return public URL

        def delete_file(self, file_path):
            # Delete from Supabase Storage
    ```
- [ ] Create Document model:
  - `app/models/document.py`:
    ```python
    class Document(Base):
        __tablename__ = "documents"
        id = Column(UUID, primary_key=True)
        user_id = Column(UUID, ForeignKey("users.id"))
        filename = Column(String)
        storage_url = Column(String)
        file_type = Column(String)
        file_size = Column(Integer)
        category = Column(String, nullable=True)
        classification_confidence = Column(Float, nullable=True)
        metadata = Column(JSON, nullable=True)
        uploaded_at = Column(DateTime, default=datetime.utcnow)

        user = relationship("User", back_populates="documents")
    ```
- [ ] Create document endpoints:
  - `POST /api/documents/upload`:
    ```python
    @router.post("/upload")
    async def upload_document(
        file: UploadFile,
        current_user: User = Depends(get_current_user),
        db: Session = Depends(get_db)
    ):
        # Validate file type (jpg, png, pdf)
        # Validate file size (< 10MB)
        # Generate unique filename
        # Upload to Supabase Storage
        # Create database record
        # Return document data
    ```
  - `GET /api/documents`:
    ```python
    @router.get("/")
    async def list_documents(
        category: Optional[str] = None,
        limit: int = 20,
        offset: int = 0,
        current_user: User = Depends(get_current_user),
        db: Session = Depends(get_db)
    ):
        # Query user's documents
        # Filter by category if provided
        # Paginate results
        # Return documents
    ```
  - `GET /api/documents/{id}`:
    ```python
    @router.get("/{document_id}")
    async def get_document(
        document_id: UUID,
        current_user: User = Depends(get_current_user),
        db: Session = Depends(get_db)
    ):
        # Verify document belongs to user
        # Return document data
    ```
- [ ] Test endpoints with Postman

**Security Specialist:**
- [ ] Review file upload implementation:
  - File type validation (whitelist only: jpg, png, pdf)
  - File size limit enforced (10MB)
  - Filename sanitization (no path traversal)
  - User can only access their own documents
  - Supabase storage permissions configured correctly
- [ ] Create security test cases for file upload
- [ ] Document security findings

**QA Engineer:**
- [ ] Write backend tests for document upload:
  - `tests/test_documents.py`:
    - Test upload valid file (jpg, png, pdf)
    - Test upload invalid file type (should reject)
    - Test upload too large file (should reject)
    - Test list documents (pagination)
    - Test get document (success, unauthorized)
- [ ] Run tests and measure coverage
- [ ] Collect 20+ sample documents for testing (receipts, bills, IDs, etc.)

**End of Day 4 Checkpoint:**
- Documents can be uploaded via API
- Files stored in Supabase Storage
- Database records created correctly
- User can only access their own documents
- File type and size validation working

---

### Day 5 (Friday): Document Upload Frontend + Design System

**Frontend Developer:**
- [ ] Implement design system components:
  - `components/ui/Button.tsx`:
    - Primary, secondary, ghost variants
    - Loading state
    - Disabled state
  - `components/ui/Input.tsx`:
    - Default, error, disabled states
    - Label and helper text
  - `components/ui/Card.tsx`:
    - Content wrapper with consistent padding
  - `components/ui/Modal.tsx`:
    - Overlay, close button, content area
- [ ] Setup Tailwind config with design tokens:
  - `tailwind.config.ts`:
    ```typescript
    colors: {
      primary: { /* design system colors */ },
      secondary: { /* ... */ },
      // ... from /mockup/design-tokens/
    }
    ```
- [ ] Create document upload component:
  - `components/DocumentUpload.tsx`:
    - Drag-and-drop zone (use react-dropzone or native)
    - File picker fallback
    - Upload progress indicator
    - File preview (thumbnail)
    - Error messages
    - Multiple file support (up to 5 simultaneously)
- [ ] Create documents page:
  - `app/(dashboard)/documents/page.tsx`:
    - Document upload component at top
    - Document list view (grid or list)
    - Filter by category
    - Search by filename
    - Pagination
- [ ] Create document card component:
  - `components/DocumentCard.tsx`:
    - Thumbnail image
    - Filename
    - Upload date
    - Category badge (if classified)
    - File size

**UI/UX Designer:**
- [ ] Review implemented components against design system
- [ ] Provide detailed feedback:
  - Button hover/active states
  - Input focus states
  - Card shadows and spacing
  - Upload zone visual feedback
  - Loading indicators
- [ ] Design empty state for documents list
- [ ] Design error state for failed upload

**QA Engineer:**
- [ ] End-to-end testing of document upload flow:
  - Test drag-and-drop upload (Chrome, Safari, Firefox)
  - Test file picker upload
  - Test upload progress indicator
  - Test file type validation (UI + API)
  - Test file size validation
  - Test document list rendering
  - Test pagination
  - Test search and filter
- [ ] Mobile responsiveness testing (iOS Safari, Chrome Android)
- [ ] Write E2E test with Playwright:
  ```typescript
  test('upload document flow', async ({ page }) => {
    await page.goto('/login');
    await page.fill('[name="email"]', 'test@example.com');
    await page.fill('[name="password"]', 'password123');
    await page.click('button[type="submit"]');

    await page.goto('/documents');
    const fileInput = await page.locator('input[type="file"]');
    await fileInput.setInputFiles('test-receipt.jpg');

    await expect(page.locator('text=test-receipt.jpg')).toBeVisible();
  });
  ```

**DevOps Engineer:**
- [ ] Deploy frontend to Vercel:
  - Connect GitHub repository
  - Configure environment variables (NEXT_PUBLIC_API_URL)
  - Test deployment
- [ ] Deploy backend to Railway:
  - Create Railway project
  - Add PostgreSQL database
  - Configure environment variables
  - Deploy from GitHub
- [ ] Configure CI/CD:
  - `.github/workflows/frontend.yml`:
    - Run tests on PR
    - Deploy to Vercel on merge to main
  - `.github/workflows/backend.yml`:
    - Run pytest on PR
    - Deploy to Railway on merge to main
- [ ] Document deployment URLs

**End-of-Week Demo:**
- [ ] Product Manager demos working features:
  - User registration
  - User login
  - Document upload via drag-and-drop
  - Document list view
  - Logout
- [ ] Team retrospective:
  - What went well?
  - What was challenging?
  - What to improve for Week 2?
- [ ] Plan Week 2 priorities

**End of Week 1 Deliverables:**
- [ ] Deployed frontend: `https://homefy-poc.vercel.app`
- [ ] Deployed backend: `https://homefy-api.railway.app`
- [ ] Working authentication (register, login, logout)
- [ ] Working document upload (drag-drop, file picker)
- [ ] Document list with search and filter
- [ ] Design system components (Button, Input, Card, Modal)
- [ ] CI/CD pipelines operational
- [ ] 70%+ test coverage
- [ ] Documentation: API docs (Swagger), README files

---

## Week 1 Risks & Mitigation

**Risk: Supabase Storage setup takes longer than expected**
- **Mitigation:** Have backend developer start Supabase setup on Day 3 (async task)
- **Fallback:** Use local file storage temporarily, migrate to Supabase in Week 2

**Risk: Frontend developer blocked waiting for backend APIs**
- **Mitigation:** Frontend mocks API responses initially, integrates when backend ready
- **Fallback:** Backend prioritizes API contracts (OpenAPI spec) so frontend can mock

**Risk: Team members unfamiliar with tech stack**
- **Mitigation:** Technical Architect available for pairing sessions
- **Fallback:** Use boilerplate code (Next.js examples, FastAPI templates)

**Risk: Authentication complexity delays document upload**
- **Mitigation:** Authentication is highest priority Days 2-3
- **Fallback:** Skip refresh tokens for now, implement in Week 2 if needed

**Risk: Design system implementation takes too long**
- **Mitigation:** Use Tailwind UI or shadcn/ui for base components
- **Fallback:** Use basic HTML/CSS for Week 1, polish in Week 4

---

## Week 1 Definition of Done

A feature is "done" when:
- [ ] Code is written and tested locally
- [ ] Tests written and passing (unit + integration)
- [ ] Code reviewed by at least 1 other team member
- [ ] Deployed to staging/production
- [ ] Documented (API docs, README, or inline comments)
- [ ] Acceptance criteria met (from user stories)
- [ ] No critical (P0) or high (P1) bugs

---

## Communication Expectations

**Daily Standup (Async):**
- Post by 10am in #homefy-standup channel
- Format:
  ```
  Yesterday: Completed auth backend endpoints
  Today: Working on frontend login page
  Blockers: Need design mockup for error states
  ```

**Mid-Week Sync (Wednesday, 2pm):**
- 30-minute video call
- Agenda: Progress review, blockers, adjustments
- Product Manager facilitates

**End-of-Week Demo (Friday, 3pm):**
- 1-hour video call
- Agenda: Demo, retrospective, Week 2 planning
- Everyone presents their work

**Slack Channels:**
- `#homefy-general` - General discussion
- `#homefy-standup` - Daily updates
- `#homefy-bugs` - Bug reports
- `#homefy-frontend` - Frontend questions
- `#homefy-backend` - Backend questions

**GitHub:**
- Create feature branches: `feature/auth-backend`, `feature/document-upload`
- Open PR when ready for review
- Tag reviewers: `@technical-architect @qa-engineer`
- Merge to `main` only after approval and tests passing

---

## Resources & Links

**Documentation:**
- Project overview: `/GEMINI.md`
- Full plan: `/PROJECT_PLAN.md`
- User stories: `/POC_DELIVERABLES.md`
- Design system: `/mockup/design-tokens/`

**Design:**
- Figma mockups: `/mockup/DESIGN-OVERVIEW.md`

**Development:**
- Frontend boilerplate: [Next.js App Router](https://nextjs.org/docs/app)
- Backend boilerplate: [FastAPI Tutorial](https://fastapi.tiangolo.com/tutorial/)
- Tailwind components: [Tailwind UI](https://tailwindui.com/) or [shadcn/ui](https://ui.shadcn.com/)

**Deployment:**
- Vercel: https://vercel.com/docs
- Railway: https://docs.railway.app/
- Supabase: https://supabase.com/docs

---

## Week 2 Preview

Next week we focus on **AI Document Classification**:
- Setup Ollama or Claude Haiku API
- Build classification service (Receipt, Bill, Medical, Tax, ID, etc.)
- Integrate classification into upload flow
- Implement metadata extraction for receipts
- Test with 50+ diverse documents
- Optimize prompts for 80%+ accuracy

**Get ready to build the core AI feature that differentiates Homefy!**

---

**Questions? Blockers?**
- Ping Product Manager in `#homefy-general`
- Technical questions → Technical Architect
- Design questions → UI/UX Designer
- Infrastructure → DevOps Engineer

**Let's build! 🚀**
