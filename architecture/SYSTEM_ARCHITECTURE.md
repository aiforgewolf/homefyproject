# Homefy System Architecture

**Version:** 1.0
**Date:** 2025-11-07
**Status:** Active
**Author:** Technical Architect

---

## Table of Contents
1. [Overview](#overview)
2. [System Context (C4 Level 1)](#system-context-c4-level-1)
3. [Container Architecture (C4 Level 2)](#container-architecture-c4-level-2)
4. [Component Architecture (C4 Level 3)](#component-architecture-c4-level-3)
5. [Authentication Flow](#authentication-flow)
6. [Document Upload and Classification Flow](#document-upload-and-classification-flow)
7. [Data Synchronization Strategy](#data-synchronization-strategy)
8. [Technology Stack](#technology-stack)
9. [Infrastructure Architecture](#infrastructure-architecture)
10. [Security Architecture](#security-architecture)

---

## Overview

Homefy is an AI-powered family assistant that helps households organize documents, manage tasks, and track finances. The POC architecture is designed for:

- **Users:** 50-100 beta families during POC
- **Scale Target:** Path to 1K-10K families for MVP
- **Cost Optimization:** Maximize use of free tiers
- **Time to Market:** 3-4 weeks to deployed POC
- **Core Principles:** Simple, modular, cost-effective, scalable

---

## System Context (C4 Level 1)

```
┌─────────────────────────────────────────────────────────────────────┐
│                         External Systems                             │
│                                                                      │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐              │
│  │   Claude     │  │   Ollama     │  │  Supabase    │              │
│  │   Haiku API  │  │   (Local)    │  │   Storage    │              │
│  │              │  │              │  │              │              │
│  │  (Document   │  │  (Document   │  │  (File       │              │
│  │Classification)│  │Classification)│  │  Storage)   │              │
│  └──────────────┘  └──────────────┘  └──────────────┘              │
│                                                                      │
└─────────────────────────────────────────────────────────────────────┘
                                    ▲
                                    │
                                    │ HTTPS
                                    │
┌───────────────────────────────────┼──────────────────────────────────┐
│                                   │                                   │
│                       Homefy AI Family Assistant                     │
│                                   │                                   │
│  ┌────────────────────────────────┴──────────────────────────────┐  │
│  │                                                                 │  │
│  │  ┌──────────────┐         ┌──────────────┐    ┌─────────────┐ │  │
│  │  │   Next.js    │  HTTP   │   FastAPI    │    │ PostgreSQL  │ │  │
│  │  │   Frontend   │ ◄─────► │   Backend    │◄──►│  +pgvector  │ │  │
│  │  │  (Vercel)    │   API   │  (Railway)   │    │  (Railway)  │ │  │
│  │  └──────────────┘         └──────────────┘    └─────────────┘ │  │
│  │                                                                 │  │
│  └─────────────────────────────────────────────────────────────────┘  │
│                                                                       │
└───────────────────────────────────────────────────────────────────────┘
                                    ▲
                                    │
                                    │ HTTPS
                                    │
                          ┌─────────┴──────────┐
                          │                    │
                      ┌───┴───┐          ┌────┴─────┐
                      │  Web  │          │  Mobile  │
                      │Browser│          │  Browser │
                      │       │          │  (PWA)   │
                      └───────┘          └──────────┘
                          │                    │
                      ┌───┴────────────────────┴───┐
                      │     Family Members         │
                      │   (Parents, Children)      │
                      └────────────────────────────┘
```

### External Actors
- **Family Members:** Primary users managing household
- **Claude Haiku API / Ollama:** AI classification service
- **Supabase Storage:** Document file storage
- **Email System:** Password resets, notifications (future)

---

## Container Architecture (C4 Level 2)

```
┌─────────────────────────────────────────────────────────────────────────┐
│                              CLIENT TIER                                 │
│                                                                          │
│  ┌──────────────────────────────────────────────────────────────────┐  │
│  │                     Next.js 14 Application                       │  │
│  │                        (App Router)                              │  │
│  │                                                                  │  │
│  │  ┌────────────┐  ┌──────────────┐  ┌─────────────┐            │  │
│  │  │   Pages    │  │  Components  │  │   State     │            │  │
│  │  │  /login    │  │  - Forms     │  │  Management │            │  │
│  │  │  /dashboard│  │  - Cards     │  │  - Context  │            │  │
│  │  │  /documents│  │  - Modals    │  │  - React    │            │  │
│  │  │  /tasks    │  │  - Tables    │  │    Query    │            │  │
│  │  │  /finances │  │  - Charts    │  │             │            │  │
│  │  └────────────┘  └──────────────┘  └─────────────┘            │  │
│  │                                                                  │  │
│  │  ┌──────────────────────────────────────────────────────────┐  │  │
│  │  │              API Client (Axios + React Query)            │  │  │
│  │  │  - JWT Token Management                                  │  │  │
│  │  │  - Request Interceptors (Auth)                           │  │  │
│  │  │  - Response Interceptors (Error Handling)                │  │  │
│  │  │  - Query Caching & Invalidation                          │  │  │
│  │  └──────────────────────────────────────────────────────────┘  │  │
│  │                                                                  │  │
│  └──────────────────────────────────────────────────────────────────┘  │
│                                                                          │
│  Deployment: Vercel (Free Tier)                                        │
│  Build: Static + SSR Pages                                             │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    │ HTTPS/REST API
                                    │ JSON Payloads
                                    │
┌───────────────────────────────────┼─────────────────────────────────────┐
│                        APPLICATION TIER                                  │
│                                   │                                      │
│  ┌────────────────────────────────┴──────────────────────────────────┐  │
│  │                     FastAPI Application                           │  │
│  │                                                                    │  │
│  │  ┌──────────────────────────────────────────────────────────┐    │  │
│  │  │                      API Endpoints                       │    │  │
│  │  │                                                           │    │  │
│  │  │  /api/auth/*          - Authentication                   │    │  │
│  │  │  /api/users/*         - User Management                  │    │  │
│  │  │  /api/households/*    - Household Management             │    │  │
│  │  │  /api/documents/*     - Document CRUD                    │    │  │
│  │  │  /api/tasks/*         - Task Management                  │    │  │
│  │  │  /api/expenses/*      - Expense Tracking                 │    │  │
│  │  │  /api/income/*        - Income Tracking                  │    │  │
│  │  │  /api/budgets/*       - Budget Management                │    │  │
│  │  │  /api/analytics/*     - Spending Analytics               │    │  │
│  │  └──────────────────────────────────────────────────────────┘    │  │
│  │                                                                    │  │
│  │  ┌────────────┐  ┌──────────────┐  ┌─────────────────────────┐  │  │
│  │  │   Models   │  │   Schemas    │  │      Services          │  │  │
│  │  │ (SQLAlch.) │  │  (Pydantic)  │  │  - Auth Service        │  │  │
│  │  │  - User    │  │  - Request   │  │  - Document Service    │  │  │
│  │  │  - Document│  │  - Response  │  │  - Classification Svc  │  │  │
│  │  │  - Task    │  │  - Validation│  │  - Storage Service     │  │  │
│  │  │  - Expense │  │              │  │  - Task Service        │  │  │
│  │  │  - Income  │  │              │  │  - Finance Service     │  │  │
│  │  └────────────┘  └──────────────┘  └─────────────────────────┘  │  │
│  │                                                                    │  │
│  │  ┌──────────────────────────────────────────────────────────┐    │  │
│  │  │                  Middleware                              │    │  │
│  │  │  - JWT Authentication                                     │    │  │
│  │  │  - CORS                                                   │    │  │
│  │  │  - Rate Limiting                                          │    │  │
│  │  │  - Error Handling                                         │    │  │
│  │  │  - Request Logging                                        │    │  │
│  │  └──────────────────────────────────────────────────────────┘    │  │
│  │                                                                    │  │
│  └────────────────────────────────────────────────────────────────────┘  │
│                                                                          │
│  Deployment: Railway (Free Tier)                                        │
│  Runtime: Python 3.11+                                                  │
└──────────────────────────────────────────────────────────────────────────┘
                                    │
                                    │ PostgreSQL Protocol
                                    │
┌───────────────────────────────────┼─────────────────────────────────────┐
│                          DATA TIER                                       │
│                                   │                                      │
│  ┌────────────────────────────────┴──────────────────────────────────┐  │
│  │              PostgreSQL Database (with pgvector)                  │  │
│  │                                                                    │  │
│  │  Tables:                                                           │  │
│  │  - users                - households                              │  │
│  │  - household_members    - documents                               │  │
│  │  - document_categories  - tasks                                   │  │
│  │  - task_categories      - expenses                                │  │
│  │  - income               - budgets                                 │  │
│  │  - expense_categories   - document_embeddings (pgvector)          │  │
│  │                                                                    │  │
│  │  Features:                                                         │  │
│  │  - ACID Transactions                                              │  │
│  │  - Foreign Key Constraints                                        │  │
│  │  - Indexes for Performance                                        │  │
│  │  - Vector Search (pgvector extension)                             │  │
│  │                                                                    │  │
│  └────────────────────────────────────────────────────────────────────┘  │
│                                                                          │
│  Deployment: Railway PostgreSQL (Free Tier)                             │
│  Backups: Automated daily snapshots                                     │
└──────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│                        EXTERNAL SERVICES                                 │
│                                                                          │
│  ┌──────────────────┐  ┌──────────────────┐  ┌────────────────────┐   │
│  │  Supabase        │  │ Claude Haiku API │  │  Ollama (Local)    │   │
│  │  Storage         │  │                  │  │                    │   │
│  │                  │  │  - Document      │  │  - Document        │   │
│  │  - File Upload   │  │    Classification│  │    Classification  │   │
│  │  - File Download │  │  - Metadata      │  │  - Metadata        │   │
│  │  - Pre-signed    │  │    Extraction    │  │    Extraction      │   │
│  │    URLs          │  │  - Confidence    │  │  - Free, Local     │   │
│  │  - 1GB Free      │  │    Scoring       │  │                    │   │
│  │                  │  │  - $0.25/1M      │  │                    │   │
│  │                  │  │    tokens        │  │                    │   │
│  └──────────────────┘  └──────────────────┘  └────────────────────┘   │
│                                                                          │
└──────────────────────────────────────────────────────────────────────────┘
```

---

## Component Architecture (C4 Level 3)

### Backend Service Components

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         FastAPI Backend                                  │
│                                                                          │
│  ┌──────────────────────────────────────────────────────────────────┐  │
│  │                        API Layer                                 │  │
│  │                                                                  │  │
│  │  auth.py         - Login, Register, Refresh Token, Logout       │  │
│  │  users.py        - Get/Update User Profile                      │  │
│  │  households.py   - Create/Manage Household, Add Members         │  │
│  │  documents.py    - Upload, List, Get, Update, Delete Documents  │  │
│  │  tasks.py        - Task CRUD, Complete, Filter                  │  │
│  │  expenses.py     - Expense CRUD, Link to Documents              │  │
│  │  income.py       - Income CRUD                                  │  │
│  │  budgets.py      - Budget Settings, Monthly Overview            │  │
│  │  analytics.py    - Spending Analytics, Budget vs Actual         │  │
│  │                                                                  │  │
│  └──────────────────────────────────────────────────────────────────┘  │
│                              │                                          │
│                              ▼                                          │
│  ┌──────────────────────────────────────────────────────────────────┐  │
│  │                     Service Layer                                │  │
│  │                                                                  │  │
│  │  auth_service.py                                                 │  │
│  │    - create_user(email, password) → User                        │  │
│  │    - authenticate_user(email, password) → User                  │  │
│  │    - create_access_token(user_id) → JWT                         │  │
│  │    - create_refresh_token(user_id) → JWT                        │  │
│  │    - verify_token(token) → user_id                              │  │
│  │                                                                  │  │
│  │  document_service.py                                             │  │
│  │    - upload_document(file, user_id) → Document                  │  │
│  │    - classify_document(document_id) → Classification            │  │
│  │    - extract_metadata(document_id) → Metadata                   │  │
│  │    - get_user_documents(user_id, filters) → List[Document]      │  │
│  │    - delete_document(document_id, user_id) → bool               │  │
│  │                                                                  │  │
│  │  classification_service.py                                       │  │
│  │    - classify_with_ai(file_url) → (category, confidence)        │  │
│  │    - extract_receipt_data(file_url) → ReceiptMetadata           │  │
│  │    - fallback_classification(filename) → category               │  │
│  │                                                                  │  │
│  │  storage_service.py                                              │  │
│  │    - upload_to_supabase(file) → file_url                        │  │
│  │    - generate_presigned_url(file_path) → url                    │  │
│  │    - delete_from_storage(file_path) → bool                      │  │
│  │                                                                  │  │
│  │  task_service.py                                                 │  │
│  │    - create_task(task_data, household_id) → Task                │  │
│  │    - get_household_tasks(household_id, filters) → List[Task]    │  │
│  │    - update_task(task_id, updates) → Task                       │  │
│  │    - complete_task(task_id) → Task                              │  │
│  │    - get_tasks_by_date_range(start, end) → List[Task]           │  │
│  │                                                                  │  │
│  │  finance_service.py                                              │  │
│  │    - create_expense(expense_data, household_id) → Expense       │  │
│  │    - create_income(income_data, household_id) → Income          │  │
│  │    - get_monthly_summary(household_id, month) → Summary         │  │
│  │    - calculate_budget_vs_actual(household_id, month) → Stats    │  │
│  │    - get_spending_by_category(household_id, date_range) → Data  │  │
│  │                                                                  │  │
│  └──────────────────────────────────────────────────────────────────┘  │
│                              │                                          │
│                              ▼                                          │
│  ┌──────────────────────────────────────────────────────────────────┐  │
│  │                    Data Access Layer                             │  │
│  │                    (SQLAlchemy ORM)                              │  │
│  │                                                                  │  │
│  │  Models:                                                         │  │
│  │    User, Household, HouseholdMember, Document,                  │  │
│  │    DocumentCategory, Task, TaskCategory, Expense,               │  │
│  │    Income, Budget, ExpenseCategory, DocumentEmbedding           │  │
│  │                                                                  │  │
│  │  Database Session Management:                                    │  │
│  │    - Connection pooling                                          │  │
│  │    - Transaction management                                      │  │
│  │    - Query optimization                                          │  │
│  │                                                                  │  │
│  └──────────────────────────────────────────────────────────────────┘  │
│                                                                          │
└──────────────────────────────────────────────────────────────────────────┘
```

### Frontend Component Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        Next.js Frontend                                  │
│                                                                          │
│  ┌──────────────────────────────────────────────────────────────────┐  │
│  │                      App Router Pages                            │  │
│  │                                                                  │  │
│  │  /app                                                            │  │
│  │    /login/page.tsx           - Login form                       │  │
│  │    /register/page.tsx        - Registration form               │  │
│  │    /dashboard/page.tsx       - Main dashboard view              │  │
│  │    /documents/page.tsx       - Document list/grid               │  │
│  │    /documents/[id]/page.tsx  - Document detail view             │  │
│  │    /tasks/page.tsx           - Task list view                   │  │
│  │    /tasks/calendar/page.tsx  - Calendar view of tasks           │  │
│  │    /finances/page.tsx        - Budget overview                  │  │
│  │    /finances/expenses/page.tsx     - Expense list               │  │
│  │    /finances/expenses/new/page.tsx - Expense entry form         │  │
│  │    /finances/income/new/page.tsx   - Income entry form          │  │
│  │                                                                  │  │
│  └──────────────────────────────────────────────────────────────────┘  │
│                              │                                          │
│                              ▼                                          │
│  ┌──────────────────────────────────────────────────────────────────┐  │
│  │                    Component Library                             │  │
│  │                                                                  │  │
│  │  Base Components (/components/ui):                              │  │
│  │    - Button                  - Input                            │  │
│  │    - Card                    - Modal                            │  │
│  │    - Table                   - Badge                            │  │
│  │    - Select                  - DatePicker                       │  │
│  │    - Skeleton                - Toast                            │  │
│  │                                                                  │  │
│  │  Feature Components (/components):                              │  │
│  │    - DocumentUpload          - Drag-drop + file picker          │  │
│  │    - DocumentCard            - Document preview card            │  │
│  │    - DocumentList            - List/grid toggle view            │  │
│  │    - TaskItem                - Individual task row              │  │
│  │    - TaskForm                - Create/edit task modal           │  │
│  │    - TaskCalendar            - Calendar with tasks              │  │
│  │    - ExpenseForm             - Expense entry form               │  │
│  │    - BudgetChart             - Budget visualization             │  │
│  │    - TransactionList         - Expense/income list              │  │
│  │    - CategoryBadge           - Category color indicator         │  │
│  │                                                                  │  │
│  │  Layout Components:                                              │  │
│  │    - Header                  - Main navigation                  │  │
│  │    - Sidebar                 - Side navigation                  │  │
│  │    - Footer                  - App footer                       │  │
│  │    - PageLayout              - Consistent page wrapper          │  │
│  │                                                                  │  │
│  └──────────────────────────────────────────────────────────────────┘  │
│                              │                                          │
│                              ▼                                          │
│  ┌──────────────────────────────────────────────────────────────────┐  │
│  │                    State Management                              │  │
│  │                                                                  │  │
│  │  React Context (/contexts):                                     │  │
│  │    - AuthContext             - User auth state                  │  │
│  │    - HouseholdContext        - Current household                │  │
│  │    - ThemeContext            - Dark/light mode (future)         │  │
│  │                                                                  │  │
│  │  React Query (/hooks/queries):                                  │  │
│  │    - useDocuments()          - Fetch/cache documents            │  │
│  │    - useDocument(id)         - Fetch single document            │  │
│  │    - useTasks()              - Fetch/cache tasks                │  │
│  │    - useExpenses()           - Fetch/cache expenses             │  │
│  │    - useBudget()             - Fetch budget data                │  │
│  │                                                                  │  │
│  │  React Query Mutations (/hooks/mutations):                      │  │
│  │    - useUploadDocument()     - Upload document mutation         │  │
│  │    - useCreateTask()         - Create task mutation             │  │
│  │    - useUpdateTask()         - Update task mutation             │  │
│  │    - useCreateExpense()      - Create expense mutation          │  │
│  │                                                                  │  │
│  │  Custom Hooks (/hooks):                                          │  │
│  │    - useAuth()               - Auth helpers                     │  │
│  │    - useFileUpload()         - File upload logic                │  │
│  │    - useFilter()             - Generic filtering                │  │
│  │    - usePagination()         - Pagination logic                 │  │
│  │                                                                  │  │
│  └──────────────────────────────────────────────────────────────────┘  │
│                              │                                          │
│                              ▼                                          │
│  ┌──────────────────────────────────────────────────────────────────┐  │
│  │                      API Client Layer                            │  │
│  │                                                                  │  │
│  │  /lib/api/client.ts                                              │  │
│  │    - Axios instance with base URL                               │  │
│  │    - Request interceptor: Add JWT to headers                    │  │
│  │    - Response interceptor: Handle 401, refresh token            │  │
│  │    - Error transformation                                        │  │
│  │                                                                  │  │
│  │  /lib/api/endpoints/                                             │  │
│  │    auth.ts         - login(), register(), refreshToken()        │  │
│  │    documents.ts    - getDocuments(), uploadDocument(), etc.     │  │
│  │    tasks.ts        - getTasks(), createTask(), etc.             │  │
│  │    expenses.ts     - getExpenses(), createExpense(), etc.       │  │
│  │    budgets.ts      - getBudget(), updateBudget(), etc.          │  │
│  │                                                                  │  │
│  └──────────────────────────────────────────────────────────────────┘  │
│                                                                          │
└──────────────────────────────────────────────────────────────────────────┘
```

---

## Authentication Flow

### JWT-Based Authentication Strategy

```
┌─────────────┐                                          ┌─────────────┐
│   Client    │                                          │   Backend   │
│  (Browser)  │                                          │  (FastAPI)  │
└──────┬──────┘                                          └──────┬──────┘
       │                                                        │
       │ 1. POST /api/auth/register                            │
       │    {email, password, name}                            │
       ├───────────────────────────────────────────────────────►│
       │                                                        │
       │                                        2. Hash password│
       │                                           Create user  │
       │                                                        │
       │ 3. {user, access_token, refresh_token}                │
       │◄───────────────────────────────────────────────────────┤
       │                                                        │
       │ Store tokens in memory + httpOnly cookie              │
       │                                                        │
       │                                                        │
       │ 4. POST /api/auth/login                               │
       │    {email, password}                                  │
       ├───────────────────────────────────────────────────────►│
       │                                                        │
       │                                        5. Verify hash  │
       │                                           Generate JWT │
       │                                                        │
       │ 6. {user, access_token, refresh_token}                │
       │◄───────────────────────────────────────────────────────┤
       │                                                        │
       │ Store: localStorage.setItem('access_token', ...)      │
       │        httpOnly cookie for refresh_token              │
       │                                                        │
       │                                                        │
       │ 7. GET /api/documents                                 │
       │    Headers: Authorization: Bearer <access_token>      │
       ├───────────────────────────────────────────────────────►│
       │                                                        │
       │                                        8. Verify JWT   │
       │                                           Extract user │
       │                                           Query DB     │
       │                                                        │
       │ 9. {documents: [...]}                                 │
       │◄───────────────────────────────────────────────────────┤
       │                                                        │
       │                                                        │
       │ 10. Access token expires (15 min)                     │
       │                                                        │
       │ 11. GET /api/documents                                │
       │     Headers: Authorization: Bearer <expired_token>    │
       ├───────────────────────────────────────────────────────►│
       │                                                        │
       │                                       12. Verify fails │
       │                                                        │
       │ 13. 401 Unauthorized {error: "Token expired"}         │
       │◄───────────────────────────────────────────────────────┤
       │                                                        │
       │ 14. POST /api/auth/refresh                            │
       │     {refresh_token} (from cookie)                     │
       ├───────────────────────────────────────────────────────►│
       │                                                        │
       │                                   15. Verify refresh   │
       │                                       Generate new JWT │
       │                                                        │
       │ 16. {access_token, refresh_token}                     │
       │◄───────────────────────────────────────────────────────┤
       │                                                        │
       │ 17. Retry original request with new token             │
       │                                                        │
       │                                                        │
       │ 18. POST /api/auth/logout                             │
       ├───────────────────────────────────────────────────────►│
       │                                                        │
       │                              19. Invalidate refresh    │
       │                                  (add to blacklist)    │
       │                                                        │
       │ 20. {success: true}                                   │
       │◄───────────────────────────────────────────────────────┤
       │                                                        │
       │ Clear tokens from storage                             │
       │                                                        │
```

### Token Strategy

**Access Token (JWT):**
- Lifetime: 15 minutes
- Storage: localStorage (client-side)
- Payload: `{user_id, household_id, exp, iat}`
- Used for: All API requests

**Refresh Token (JWT):**
- Lifetime: 7 days
- Storage: httpOnly cookie (secure, sameSite=strict)
- Payload: `{user_id, token_id, exp, iat}`
- Used for: Obtaining new access tokens

**Security Measures:**
- Passwords hashed with bcrypt (12 rounds)
- HTTPS only in production
- CORS configured for specific origins
- Rate limiting on auth endpoints (5 attempts/min)
- Refresh token rotation (new refresh token on each refresh)
- Token blacklist for logout (Redis in future, DB for POC)

---

## Document Upload and Classification Flow

```
┌─────────────┐                                          ┌─────────────┐
│   Client    │                                          │   Backend   │
└──────┬──────┘                                          └──────┬──────┘
       │                                                        │
       │ 1. User selects file (drag-drop/picker/camera)        │
       │    - Validate: type (image/pdf), size (<10MB)         │
       │                                                        │
       │ 2. POST /api/documents/upload                         │
       │    multipart/form-data: {file, household_id}          │
       ├───────────────────────────────────────────────────────►│
       │                                                        │
       │                                3. Validate file        │
       │                                   - Check type         │
       │                                   - Check size         │
       │                                   - Sanitize filename  │
       │                                                        │
       │                                4. Upload to Supabase   │
       │                                   Storage              │
       │                                                        │
       │                           ┌────────────────┐          │
       │                           │    Supabase    │          │
       │                           │    Storage     │          │
       │                           └────────┬───────┘          │
       │                                    │                  │
       │                                5. Returns file_url    │
       │                                    │                  │
       │                                    ▼                  │
       │                                6. Create Document     │
       │                                   record in DB        │
       │                                   status: "processing"│
       │                                                        │
       │ 7. {document_id, status: "processing"}                │
       │◄───────────────────────────────────────────────────────┤
       │                                                        │
       │ 8. Start polling: GET /api/documents/{id}             │
       │    (every 2 seconds)                                  │
       │                                                        │
       │                                                        │
       │                                8. Background Task:     │
       │                                   Classify document    │
       │                                                        │
       │                           ┌────────────────┐          │
       │                           │ Claude Haiku / │          │
       │                           │     Ollama     │          │
       │                           └────────┬───────┘          │
       │                                    │                  │
       │                                9. Send image/PDF      │
       │                                   + prompt             │
       │                                    │                  │
       │                                10. Returns:           │
       │                                    {                  │
       │                                     category: "receipt"│
       │                                     confidence: 0.95   │
       │                                     metadata: {       │
       │                                       date: "2025-11-07"│
       │                                       amount: 42.50    │
       │                                       merchant: "..."  │
       │                                     }                  │
       │                                    }                  │
       │                                    │                  │
       │                                11. Update Document    │
       │                                    record:            │
       │                                    - category_id      │
       │                                    - confidence       │
       │                                    - metadata         │
       │                                    - status: "ready"  │
       │                                                        │
       │ 12. GET /api/documents/{id}                           │
       │     (polling continues)                               │
       ├───────────────────────────────────────────────────────►│
       │                                                        │
       │ 13. {document: {                                      │
       │       id,                                             │
       │       filename,                                       │
       │       url,                                            │
       │       category: "receipt",                            │
       │       confidence: 0.95,                               │
       │       metadata: {...},                                │
       │       status: "ready"                                 │
       │     }}                                                │
       │◄───────────────────────────────────────────────────────┤
       │                                                        │
       │ 14. Stop polling, show success                        │
       │     Display: "Receipt classified (95% confidence)"    │
       │                                                        │
       │ 15. Optionally: Auto-create expense                   │
       │     POST /api/expenses                                │
       │     {                                                 │
       │       amount: 42.50,                                  │
       │       date: "2025-11-07",                             │
       │       merchant: "...",                                │
       │       document_id: xxx                                │
       │     }                                                 │
       │                                                        │
```

### Classification Service Architecture

```
┌────────────────────────────────────────────────────────────────┐
│              Classification Service (Backend)                   │
│                                                                 │
│  classify_document(document_id):                               │
│    1. Fetch document from DB                                   │
│    2. Get file URL from Supabase                               │
│    3. Determine file type (image vs PDF)                       │
│    4. Call AI service:                                          │
│       - If Ollama: Local API call                              │
│       - If Claude: Anthropic API call                          │
│    5. Parse AI response                                         │
│    6. Fallback if confidence < 0.5:                            │
│       - Use filename-based classification                      │
│       - Use keyword matching                                    │
│    7. Extract metadata (if financial document):                │
│       - Date extraction (regex + NLP)                          │
│       - Amount extraction (regex)                              │
│       - Merchant extraction (OCR + NLP)                        │
│    8. Update document record                                    │
│    9. Return classification result                             │
│                                                                 │
│  Categories:                                                    │
│    Financial: receipt, invoice, bill, bank_statement, tax      │
│    Medical: insurance_card, prescription, medical_bill, test   │
│    Personal: id, passport, drivers_license, birth_certificate  │
│    Home: warranty, manual, insurance_policy, lease             │
│    Other: miscellaneous                                         │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### Error Handling

- File validation fails: Return 400 with specific error
- Storage upload fails: Retry 3 times, then return 500
- Classification timeout (>30s): Mark as "needs_review", notify user
- AI service down: Use fallback classification, mark low confidence
- Metadata extraction fails: Continue with classification, metadata = null

---

## Data Synchronization Strategy

### Real-Time Updates (POC Scope)

**Polling Strategy (Simple, No WebSockets Required):**

```
Client-Side Polling:
  - Documents list: Refetch on window focus
  - Tasks list: Refetch every 30 seconds (if page active)
  - Budget overview: Refetch on navigation to page
  - Single document: Poll every 2s during classification

React Query Configuration:
  - staleTime: 30 seconds (data considered fresh)
  - cacheTime: 5 minutes (keep in cache)
  - refetchOnWindowFocus: true
  - refetchOnReconnect: true
```

### Optimistic Updates

```javascript
// Example: Mark task as complete
const completeTaskMutation = useMutation({
  mutationFn: (taskId) => api.tasks.complete(taskId),

  onMutate: async (taskId) => {
    // Cancel outgoing queries
    await queryClient.cancelQueries(['tasks'])

    // Snapshot current state
    const previousTasks = queryClient.getQueryData(['tasks'])

    // Optimistically update
    queryClient.setQueryData(['tasks'], (old) =>
      old.map((task) =>
        task.id === taskId ? { ...task, status: 'completed' } : task
      )
    )

    return { previousTasks }
  },

  onError: (err, taskId, context) => {
    // Rollback on error
    queryClient.setQueryData(['tasks'], context.previousTasks)
  },

  onSettled: () => {
    // Always refetch after mutation
    queryClient.invalidateQueries(['tasks'])
  }
})
```

### Cache Invalidation Strategy

```
After Mutations:
  - Create document → Invalidate 'documents' query
  - Update document → Invalidate 'documents' + specific document
  - Create expense → Invalidate 'expenses', 'budget', 'analytics'
  - Create task → Invalidate 'tasks'
  - Complete task → Invalidate 'tasks', 'dashboard'

Manual Refresh:
  - Pull-to-refresh on mobile
  - Refresh button on desktop
  - Automatic refetch on window focus
```

### Offline Support (Future MVP Enhancement)

**POC:** No offline support, show error message if network fails

**Future (Service Worker + IndexedDB):**
- Queue mutations when offline
- Sync when connection restored
- Local cache of recent data
- Conflict resolution strategy

---

## Technology Stack

### Frontend Stack

| Technology | Version | Purpose | Rationale |
|------------|---------|---------|-----------|
| **Next.js** | 14.x | React framework | Server components, App Router, built-in optimization |
| **React** | 18.x | UI library | Industry standard, great ecosystem |
| **TypeScript** | 5.x | Type safety | Catch errors early, better DX |
| **Tailwind CSS** | 3.x | Styling | Rapid development, consistent design system |
| **React Query** | 5.x | Server state | Caching, refetching, optimistic updates |
| **Axios** | 1.x | HTTP client | Interceptors, request/response transformation |
| **React Hook Form** | 7.x | Form management | Performance, validation, UX |
| **Zod** | 3.x | Schema validation | Type-safe validation, works with RHF |
| **date-fns** | 3.x | Date utilities | Lightweight, tree-shakeable |
| **Recharts** | 2.x | Charts | React-native, responsive, customizable |
| **React Big Calendar** | 1.x | Calendar | Full-featured calendar component |
| **Jest** | 29.x | Unit testing | Fast, great mocking, snapshot testing |
| **React Testing Library** | 14.x | Component testing | User-centric testing |
| **Playwright** | 1.x | E2E testing | Cross-browser, reliable, fast |

### Backend Stack

| Technology | Version | Purpose | Rationale |
|------------|---------|---------|-----------|
| **FastAPI** | 0.104.x | Web framework | Fast, async, auto-docs, modern Python |
| **Python** | 3.11+ | Language | Great AI/ML libraries, readable |
| **SQLAlchemy** | 2.x | ORM | Mature, flexible, good query builder |
| **Alembic** | 1.x | Migrations | SQLAlchemy-native, version control for DB |
| **Pydantic** | 2.x | Validation | Type safety, FastAPI integration |
| **PyJWT** | 2.x | JWT handling | Standard, well-maintained |
| **bcrypt** | 4.x | Password hashing | Secure, adaptive hashing |
| **python-multipart** | 0.0.6 | File uploads | FastAPI file upload support |
| **httpx** | 0.25.x | HTTP client | Async, modern, clean API |
| **pytest** | 7.x | Testing | Standard Python testing framework |
| **pytest-asyncio** | 0.21.x | Async testing | Test async FastAPI endpoints |

### Database & Storage

| Technology | Version | Purpose | Rationale |
|------------|---------|---------|-----------|
| **PostgreSQL** | 15.x | Primary database | ACID, reliable, performant |
| **pgvector** | 0.5.x | Vector search | Native PostgreSQL, no extra DB needed |
| **Supabase Storage** | N/A | File storage | Free tier, easy integration, S3-compatible |

### AI/ML Stack

| Technology | Cost | Purpose | Rationale |
|------------|------|---------|-----------|
| **Claude Haiku** | $0.25/1M tokens | Document classification | Fast, cheap, accurate |
| **Ollama (Alternative)** | Free | Document classification | Local, free, privacy-focused |
| **Llama 3.2 Vision** | Free (via Ollama) | Image analysis | Latest vision model, good accuracy |

### Infrastructure & DevOps

| Service | Tier | Purpose | Monthly Cost |
|---------|------|---------|--------------|
| **Vercel** | Free | Frontend hosting | $0 (500GB bandwidth) |
| **Railway** | Free | Backend + PostgreSQL | $0 (500 hrs/mo) |
| **Supabase** | Free | File storage | $0 (1GB storage) |
| **GitHub Actions** | Free | CI/CD | $0 (2000 min/mo) |
| **Sentry** | Free | Error tracking | $0 (5K events/mo) |

**Total Infrastructure Cost: $0-10/month** (depending on LLM choice)

---

## Infrastructure Architecture

### Deployment Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                         Production Environment                       │
│                                                                      │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │                     Vercel (Frontend)                        │  │
│  │                                                              │  │
│  │  ├─ homefy-app.vercel.app (Production)                      │  │
│  │  ├─ Auto SSL/TLS (Let's Encrypt)                            │  │
│  │  ├─ Global CDN (Edge Network)                               │  │
│  │  ├─ Automatic deployments (main branch)                     │  │
│  │  ├─ Preview deployments (PR branches)                       │  │
│  │  └─ Environment variables (secrets)                         │  │
│  │                                                              │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                              │                                      │
│                              │ HTTPS API Calls                      │
│                              ▼                                      │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │                    Railway (Backend + DB)                    │  │
│  │                                                              │  │
│  │  ┌─────────────────────────────────────────────────────┐    │  │
│  │  │         FastAPI Application                         │    │  │
│  │  │  ├─ homefy-api.railway.app                          │    │  │
│  │  │  ├─ Auto SSL/TLS                                    │    │  │
│  │  │  ├─ Health check: /health                           │    │  │
│  │  │  ├─ Metrics: /metrics (future)                      │    │  │
│  │  │  └─ Automatic deployments (main branch)             │    │  │
│  │  └─────────────────────────────────────────────────────┘    │  │
│  │                              │                               │  │
│  │                              │ PostgreSQL Protocol           │  │
│  │                              ▼                               │  │
│  │  ┌─────────────────────────────────────────────────────┐    │  │
│  │  │         PostgreSQL Database                         │    │  │
│  │  │  ├─ Version: 15.x                                   │    │  │
│  │  │  ├─ pgvector extension enabled                      │    │  │
│  │  │  ├─ Automatic daily backups                         │    │  │
│  │  │  ├─ Connection pooling (max 20 connections)         │    │  │
│  │  │  └─ Internal network (not publicly accessible)      │    │  │
│  │  └─────────────────────────────────────────────────────┘    │  │
│  │                                                              │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                              │                                      │
│                              │ S3-compatible API                    │
│                              ▼                                      │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │                  Supabase Storage                            │  │
│  │                                                              │  │
│  │  ├─ Bucket: homefy-documents                                │  │
│  │  ├─ 1GB free storage                                        │  │
│  │  ├─ File validation (server-side)                           │  │
│  │  ├─ Pre-signed URLs for secure access                       │  │
│  │  └─ Auto-cleanup old files (future)                         │  │
│  │                                                              │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                              │                                      │
│                              │ HTTPS API                            │
│                              ▼                                      │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │              AI Service (Claude Haiku / Ollama)              │  │
│  │                                                              │  │
│  │  Option A: Anthropic Claude Haiku API                       │  │
│  │    ├─ api.anthropic.com                                     │  │
│  │    ├─ API key from environment                              │  │
│  │    └─ ~$0.25 per 1M tokens                                  │  │
│  │                                                              │  │
│  │  Option B: Ollama (Local/Self-hosted)                       │  │
│  │    ├─ Run on developer machine or dedicated server          │  │
│  │    ├─ Free, local inference                                 │  │
│  │    └─ Llama 3.2 Vision model                                │  │
│  │                                                              │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────┐
│                      Monitoring & Observability                      │
│                                                                      │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────────────────┐  │
│  │   Sentry     │  │   Railway    │  │   Vercel Analytics       │  │
│  │              │  │   Logs       │  │                          │  │
│  │ - Error      │  │              │  │ - Page views             │  │
│  │   tracking   │  │ - Application│  │ - Performance            │  │
│  │ - Stack      │  │   logs       │  │ - Web vitals             │  │
│  │   traces     │  │ - Database   │  │ - Real user monitoring   │  │
│  │ - Release    │  │   logs       │  │                          │  │
│  │   tracking   │  │ - Metrics    │  │                          │  │
│  │              │  │              │  │                          │  │
│  └──────────────┘  └──────────────┘  └──────────────────────────┘  │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

### CI/CD Pipeline

```
GitHub Repository
       │
       │ On Push to Branch
       ▼
┌──────────────────────────────────────────────────────────────┐
│               GitHub Actions Workflow                         │
│                                                               │
│  Frontend (.github/workflows/frontend.yml):                  │
│    1. Checkout code                                           │
│    2. Setup Node.js 18                                        │
│    3. Install dependencies (npm ci)                           │
│    4. Run linter (eslint)                                     │
│    5. Run type check (tsc --noEmit)                           │
│    6. Run unit tests (jest)                                   │
│    7. Build (next build)                                      │
│    8. If main branch: Deploy to Vercel (auto)                │
│    9. If PR: Create preview deployment                        │
│                                                               │
│  Backend (.github/workflows/backend.yml):                    │
│    1. Checkout code                                           │
│    2. Setup Python 3.11                                       │
│    3. Install dependencies (pip install -r requirements.txt)  │
│    4. Run linter (flake8, black)                              │
│    5. Run type check (mypy)                                   │
│    6. Run unit tests (pytest)                                 │
│    7. Run integration tests                                   │
│    8. If main branch: Deploy to Railway (auto)               │
│                                                               │
│  E2E Tests (.github/workflows/e2e.yml):                      │
│    1. Wait for deployments to complete                        │
│    2. Install Playwright                                      │
│    3. Run E2E tests against preview/production                │
│    4. Upload test results & videos                            │
│                                                               │
└───────────────────────────────────────────────────────────────┘
```

### Environment Variables

**Frontend (.env.local):**
```bash
NEXT_PUBLIC_API_BASE_URL=https://homefy-api.railway.app
NEXT_PUBLIC_SUPABASE_URL=https://xxx.supabase.co
NEXT_PUBLIC_SUPABASE_ANON_KEY=xxx
NEXT_PUBLIC_SENTRY_DSN=https://xxx@sentry.io/xxx
```

**Backend (.env):**
```bash
DATABASE_URL=postgresql://user:pass@postgres.railway.internal:5432/homefy
SUPABASE_URL=https://xxx.supabase.co
SUPABASE_KEY=xxx
JWT_SECRET_KEY=xxx (generate: openssl rand -hex 32)
JWT_ALGORITHM=HS256
JWT_ACCESS_TOKEN_EXPIRE_MINUTES=15
JWT_REFRESH_TOKEN_EXPIRE_DAYS=7
CLAUDE_API_KEY=sk-xxx (if using Claude)
OLLAMA_BASE_URL=http://localhost:11434 (if using Ollama)
SENTRY_DSN=https://xxx@sentry.io/xxx
ENVIRONMENT=production
```

---

## Security Architecture

### Defense in Depth Layers

```
┌─────────────────────────────────────────────────────────────────────┐
│                        Layer 1: Network                              │
│                                                                      │
│  - HTTPS/TLS everywhere (minimum TLS 1.2)                           │
│  - CORS configured (specific origins only)                          │
│  - Rate limiting on all endpoints (per IP)                          │
│  - DDoS protection (Vercel/Railway built-in)                        │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────────┐
│                   Layer 2: Authentication                            │
│                                                                      │
│  - JWT tokens (access: 15min, refresh: 7 days)                      │
│  - Password hashing: bcrypt with 12 rounds                          │
│  - Password requirements: min 8 chars, complexity rules             │
│  - Account lockout: 5 failed attempts = 15min cooldown              │
│  - Token blacklist on logout                                        │
│  - Refresh token rotation                                           │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────────┐
│                   Layer 3: Authorization                             │
│                                                                      │
│  - Row-level security: User can only access own household data      │
│  - Household isolation: Queries filtered by household_id            │
│  - Role-based access (future): Admin, Member, Viewer                │
│  - API endpoint guards: Verify ownership before operations          │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    Layer 4: Input Validation                         │
│                                                                      │
│  - Backend: Pydantic schemas validate all inputs                    │
│  - Frontend: Zod schemas + React Hook Form                          │
│  - SQL injection prevention: Parameterized queries (SQLAlchemy)     │
│  - XSS prevention: React auto-escaping + CSP headers                │
│  - File upload validation:                                          │
│    - Type whitelist: [jpg, jpeg, png, pdf]                          │
│    - Size limit: 10MB max                                           │
│    - Filename sanitization                                          │
│    - Content-type verification (not just extension)                 │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────────┐
│                     Layer 5: Data Protection                         │
│                                                                      │
│  - Encryption at rest: PostgreSQL encryption (Railway)              │
│  - Encryption in transit: HTTPS/TLS 1.2+                            │
│  - Sensitive data handling:                                         │
│    - Passwords: Never logged, always hashed                         │
│    - Financial data: Encrypted in DB (future)                       │
│    - Documents: Access via pre-signed URLs only                     │
│  - Database backups: Encrypted, retained 7 days                     │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    Layer 6: Monitoring & Response                    │
│                                                                      │
│  - Error tracking: Sentry (no sensitive data in logs)               │
│  - Audit logging: Critical actions logged (future)                  │
│  - Security headers:                                                 │
│    - X-Frame-Options: DENY                                          │
│    - X-Content-Type-Options: nosniff                                │
│    - X-XSS-Protection: 1; mode=block                                │
│    - Content-Security-Policy: strict policy                         │
│    - Referrer-Policy: strict-origin-when-cross-origin               │
│  - Automated vulnerability scanning (GitHub Dependabot)             │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

### Secure File Upload Implementation

```python
# Backend: Secure file upload validation
from fastapi import UploadFile, HTTPException
from typing import List
import magic  # python-magic for MIME type detection

ALLOWED_MIME_TYPES = [
    'image/jpeg',
    'image/png',
    'image/jpg',
    'application/pdf'
]

ALLOWED_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.pdf'}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB

async def validate_upload_file(file: UploadFile) -> bool:
    """Comprehensive file validation"""

    # 1. Check file size
    file.file.seek(0, 2)  # Seek to end
    file_size = file.file.tell()
    file.file.seek(0)  # Reset to start

    if file_size > MAX_FILE_SIZE:
        raise HTTPException(400, "File too large (max 10MB)")

    # 2. Check file extension
    file_ext = Path(file.filename).suffix.lower()
    if file_ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(400, f"File type not allowed: {file_ext}")

    # 3. Check MIME type (from file content, not header)
    file_content = await file.read()
    mime_type = magic.from_buffer(file_content, mime=True)

    if mime_type not in ALLOWED_MIME_TYPES:
        raise HTTPException(400, f"Invalid file content type: {mime_type}")

    # 4. Sanitize filename
    safe_filename = secure_filename(file.filename)

    # 5. Reset file pointer
    file.file.seek(0)

    return True

def secure_filename(filename: str) -> str:
    """Remove dangerous characters from filename"""
    # Remove path components
    filename = os.path.basename(filename)
    # Remove non-ASCII and dangerous chars
    filename = re.sub(r'[^a-zA-Z0-9._-]', '', filename)
    # Limit length
    name, ext = os.path.splitext(filename)
    return f"{name[:50]}{ext}"
```

### CORS Configuration

```python
# Backend: FastAPI CORS middleware
from fastapi.middleware.cors import CORSMiddleware

origins = [
    "https://homefy-app.vercel.app",  # Production
    "http://localhost:3000",           # Local development
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "PATCH"],
    allow_headers=["*"],
    max_age=3600,  # Cache preflight requests for 1 hour
)
```

### Rate Limiting

```python
# Backend: Rate limiting with slowapi
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# Apply to auth endpoints
@app.post("/api/auth/login")
@limiter.limit("5/minute")  # 5 attempts per minute
async def login(request: Request, credentials: LoginSchema):
    ...

@app.post("/api/auth/register")
@limiter.limit("3/hour")  # 3 registrations per hour per IP
async def register(request: Request, user_data: RegisterSchema):
    ...

# Apply to API endpoints
@app.get("/api/documents")
@limiter.limit("100/minute")  # General API rate limit
async def get_documents(request: Request, current_user: User = Depends(get_current_user)):
    ...
```

---

## Next Steps

This architecture document provides the foundation for implementation. Next deliverables:

1. **Database Schema** - Complete table definitions with SQL DDL
2. **API Design Guidelines** - RESTful standards and conventions
3. **Architecture Decision Records** - Key technology choices with rationale
4. **Scalability Strategies** - Performance and cost optimization plans

---

**Document Status:** ✅ Complete - Ready for implementation
**Last Updated:** 2025-11-07
**Next Review:** After POC completion (Week 4)
