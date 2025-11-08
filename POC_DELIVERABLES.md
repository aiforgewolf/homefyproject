# POC Development Deliverables
## Homefy AI Family Assistant - Week 1 Kickoff

**Prepared by:** Product Manager
**Date:** 2025-11-07
**Sprint Duration:** 3-4 Weeks
**Target:** Working POC with 3 Core Features

---

## Table of Contents

1. [POC Success Criteria Checklist](#poc-success-criteria-checklist)
2. [Prioritized Week 1 Feature List](#prioritized-week-1-feature-list)
3. [User Stories with Acceptance Criteria](#user-stories-with-acceptance-criteria)
4. [Key Metrics to Track](#key-metrics-to-track)
5. [Development Team Brief](#development-team-brief)

---

## POC Success Criteria Checklist

### Must-Have Criteria (POC Cannot Ship Without These)

#### Functional Criteria

- [ ] **User Authentication**
  - User can create account with email and password
  - User can login and receive JWT token
  - Session persists across browser refreshes
  - User can logout successfully

- [ ] **Document Upload & Classification (80% accuracy target)**
  - User can upload documents via drag-and-drop
  - User can upload documents via file picker
  - User can capture documents via mobile camera (PWA)
  - AI classifies documents into correct categories (Receipt, Bill, Medical, Tax, ID, Manual, Other)
  - Classification confidence score is displayed
  - User can manually override incorrect classifications
  - Document list displays uploaded items with thumbnails
  - User can search documents by filename
  - User can filter documents by category

- [ ] **Task Management**
  - User can create task with title, description, due date, priority
  - User can view tasks in list format
  - User can view tasks in calendar format (monthly view)
  - User can filter tasks by status (All, Active, Completed)
  - User can filter tasks by priority (High, Medium, Low)
  - User can mark task as complete
  - User can edit existing task
  - User can delete task
  - "Today's Tasks" widget shows tasks due today

- [ ] **Finance Tracking**
  - User can manually create expense entry (amount, category, date, description)
  - User can manually create income entry
  - User can link expense to uploaded receipt document
  - User can view monthly budget overview
  - User can set category budgets
  - User can view budget vs actual spending by category
  - User can view transaction list (expenses + income combined)
  - User can filter transactions by date range
  - Visual charts display spending by category

#### Technical Criteria

- [ ] **Performance**
  - Page load time < 3 seconds on 3G connection
  - API response time < 500ms (p95) for standard queries
  - Document classification < 5 seconds per document
  - App is mobile-responsive (works on iOS Safari, Chrome Android)

- [ ] **Quality**
  - No P0 (critical) bugs remaining
  - No more than 5 P1 (high priority) bugs remaining
  - 70%+ automated test coverage (backend + frontend)
  - All core user flows have E2E tests

- [ ] **Security**
  - No critical security vulnerabilities
  - File upload validates file types (whitelist: jpg, png, pdf)
  - File upload enforces size limits (10MB max)
  - Passwords are hashed with bcrypt
  - JWT tokens expire appropriately
  - API endpoints validate authentication
  - Sensitive financial data is encrypted at rest

- [ ] **User Experience**
  - UI matches design system (colors, typography, spacing)
  - All interactive elements have hover/focus/active states
  - Loading states provide feedback (skeleton screens or spinners)
  - Error messages are helpful and actionable
  - Empty states guide users on next actions
  - App is keyboard navigable
  - App is screen reader compatible (WCAG 2.1 AA)

- [ ] **AI/ML Performance**
  - Document classification accuracy >= 80% (measured on 50+ diverse test documents)
  - Metadata extraction success rate >= 70% for receipts (date, amount, merchant)
  - Confidence scores are calibrated (high confidence correlates with high accuracy)
  - Fallback classification works when AI fails

- [ ] **Deployment**
  - Frontend deployed to Vercel with public URL
  - Backend deployed to Railway with public API URL
  - Database (PostgreSQL) running on Railway
  - File storage (Supabase) configured and accessible
  - CI/CD pipeline runs on every commit
  - Error tracking (Sentry) is configured
  - Monitoring/logging is active

### Nice-to-Have Criteria (Defer to MVP if time-constrained)

- [ ] Recurring tasks functionality
- [ ] Assign tasks to specific household members
- [ ] Multiple currency support for expenses
- [ ] Export transactions to CSV
- [ ] Email notifications for tasks
- [ ] Dark mode UI
- [ ] Bulk document upload
- [ ] Document OCR text search
- [ ] Spending trends over time (analytics)
- [ ] Mobile app (PWA is sufficient for POC)

---

## Prioritized Week 1 Feature List

### Week 1 Goal
Establish technical foundation and complete authentication + document upload infrastructure.

### High Priority (Must Complete Week 1)

**Priority 1: Project Setup & Infrastructure**
- [ ] Initialize Next.js frontend project with TypeScript + Tailwind
- [ ] Initialize FastAPI backend project with proper structure
- [ ] Setup Docker Compose for local PostgreSQL + Redis
- [ ] Create database schema (Users, Documents, Categories)
- [ ] Configure Supabase Storage for file uploads
- [ ] Setup CI/CD pipelines (GitHub Actions)
- [ ] Deploy initial versions to Vercel + Railway
- [ ] Configure environment variables and secrets

**Priority 2: Authentication System**
- [ ] Backend: User registration endpoint with email validation
- [ ] Backend: Login endpoint with JWT token generation
- [ ] Backend: Refresh token endpoint
- [ ] Backend: Password hashing with bcrypt
- [ ] Frontend: Registration page UI
- [ ] Frontend: Login page UI
- [ ] Frontend: JWT token storage and management
- [ ] Frontend: Protected route wrapper
- [ ] Frontend: Logout functionality

**Priority 3: Document Upload (Without AI Classification)**
- [ ] Backend: POST /api/documents/upload endpoint
- [ ] Backend: Integration with Supabase Storage
- [ ] Backend: Document metadata storage in PostgreSQL
- [ ] Backend: GET /api/documents endpoint (list user's documents)
- [ ] Backend: GET /api/documents/{id} endpoint
- [ ] Frontend: Drag-and-drop upload zone component
- [ ] Frontend: File picker integration
- [ ] Frontend: Upload progress indicator
- [ ] Frontend: Document list view with grid/list toggle
- [ ] Frontend: Basic file preview component

**Priority 4: Design System Foundation**
- [ ] Implement design tokens (colors, typography, spacing)
- [ ] Create base components: Button, Input, Card, Modal, Select
- [ ] Setup responsive breakpoints
- [ ] Create loading skeleton components
- [ ] Design error state components
- [ ] Implement form validation patterns

### Medium Priority (Complete if Time Allows)

**Priority 5: AI Document Classification Setup**
- [ ] Setup Ollama locally OR configure Claude Haiku API
- [ ] Create classification service architecture
- [ ] Implement basic classification endpoint
- [ ] Test with 10-20 sample documents
- [ ] Setup pgvector extension for future semantic search

**Priority 6: Initial Testing Infrastructure**
- [ ] Setup pytest for backend testing
- [ ] Setup Jest + React Testing Library for frontend
- [ ] Write authentication endpoint tests
- [ ] Write document upload endpoint tests
- [ ] Setup Playwright for E2E testing
- [ ] Configure test coverage reporting

### Low Priority (Defer to Week 2 if Needed)

**Priority 7: Documentation**
- [ ] API documentation (OpenAPI/Swagger)
- [ ] README files for frontend and backend
- [ ] Environment setup guide
- [ ] Deployment runbook

**Priority 8: Monitoring & Observability**
- [ ] Configure Sentry error tracking
- [ ] Setup Vercel analytics
- [ ] Configure Railway logging
- [ ] Create uptime monitoring

---

## User Stories with Acceptance Criteria

### Feature 1: AI Document Classification

#### User Story 1.1: Upload Document via Drag-and-Drop
**As a** busy parent
**I want to** drag and drop a document photo from my phone or computer
**So that** I can quickly upload receipts, bills, and important documents without fumbling through file menus

**Acceptance Criteria:**
1. User sees a clearly labeled upload zone on the documents page
2. User can drag a file (jpg, png, pdf) from their file system onto the upload zone
3. Upload zone provides visual feedback when user drags file over it (highlight, color change)
4. Progress indicator shows upload status (0-100%)
5. Upon successful upload, document appears in the document list within 2 seconds
6. Upload zone shows error message if file type is not supported (with list of accepted types)
7. Upload zone shows error message if file size exceeds 10MB
8. User can cancel an in-progress upload
9. Multiple files can be uploaded simultaneously (up to 5 at once)

**Edge Cases:**
- User uploads duplicate file: Show warning, allow user to confirm upload
- User's internet drops during upload: Show error with retry option
- User uploads corrupt file: Show clear error message
- User uploads very large file (near 10MB limit): Upload should still succeed

**UI/UX Requirements:**
- Upload zone has dashed border and "+" icon
- Clear text: "Drag files here or click to browse"
- Supported formats listed below: "Supports JPG, PNG, PDF up to 10MB"
- Progress bar is clearly visible with percentage
- Success state shows checkmark icon
- Error state shows red border with error icon and message

**Technical Requirements:**
- Frontend validates file type before upload
- Backend validates file type and size on receipt
- Files stored in Supabase Storage with UUID filenames
- Database record created with metadata (filename, size, upload timestamp, user_id)

---

#### User Story 1.2: AI Document Classification
**As a** user uploading a receipt
**I want to** have it automatically categorized as "Receipt" (or Bill, Medical, etc.)
**So that** I don't have to manually organize every document I upload

**Acceptance Criteria:**
1. After document upload completes, AI classification runs automatically
2. Classification result appears within 5 seconds of upload
3. Document is tagged with category: Receipt, Bill, Invoice, Medical, Tax Document, ID, Passport, Manual, Warranty, or Other
4. Confidence score (0-100%) is displayed next to category
5. If confidence is below 50%, category shows as "Needs Review"
6. User can see classification reasoning (e.g., "Detected date, amount, and merchant name")
7. User can manually change classification via dropdown
8. Classification accuracy is >= 80% when tested on 50+ diverse documents

**Edge Cases:**
- User uploads blurry or low-quality image: AI returns low confidence, suggests "Needs Review"
- User uploads multi-page PDF: AI processes first page, indicates "Multi-page document"
- AI service is unavailable: Fallback to filename-based classification, show warning to user
- Document is in non-English language: AI attempts classification, returns lower confidence

**UI/UX Requirements:**
- Classification badge appears on document card (color-coded by category)
- Confidence score shown as progress bar or percentage
- "Edit" icon allows user to override classification
- Loading state shows "Classifying..." with spinner
- Low confidence shows orange "Review Needed" badge

**Technical Requirements:**
- Classification service runs asynchronously (doesn't block upload)
- Classification result stored in database (category, confidence, model_version)
- Support for batch classification (process multiple docs efficiently)
- Log all classifications for accuracy measurement
- Implement retry logic if AI service fails

**Metrics to Track:**
- Classification accuracy rate (% correct)
- Average confidence score
- Distribution of categories
- Manual override rate (% of classifications user changes)
- Classification processing time

---

#### User Story 1.3: Extract Metadata from Receipts
**As a** user uploading a grocery receipt
**I want to** have the date, amount, and store name automatically extracted
**So that** I can quickly create an expense entry without manual typing

**Acceptance Criteria:**
1. When receipt is classified as "Receipt" or "Bill", AI attempts metadata extraction
2. Extracted fields: Transaction date, Total amount, Merchant/vendor name, Payment method (if visible)
3. Extracted data appears in a preview card below the document
4. User can edit extracted values before confirming
5. User can click "Create Expense" to auto-populate expense form with extracted data
6. Extraction success rate >= 70% for receipts with clear text
7. If extraction fails, user sees "Unable to extract data" with option to enter manually

**Edge Cases:**
- Receipt has multiple totals (subtotal, tax, tip, final): Extract final total
- Receipt is handwritten: Extraction likely fails, show manual entry option
- Receipt is in foreign currency: Extract amount and currency symbol
- Receipt date is ambiguous (MM/DD vs DD/MM): Use user's locale preference

**UI/UX Requirements:**
- Metadata preview card shows extracted fields in a table format
- Each field has edit icon to allow corrections
- "Create Expense" button is prominently displayed
- Validation highlights invalid data (e.g., date in future, negative amount)

**Technical Requirements:**
- Use Vision LLM for image-based extraction (Claude Haiku or Llama 3.2 Vision)
- Prompt engineering for structured JSON output: `{date, amount, merchant, payment_method, confidence}`
- Date parsing handles multiple formats (MM/DD/YYYY, DD-MM-YYYY, Month DD, YYYY)
- Amount parsing handles currency symbols ($, €, £) and thousand separators
- Store extraction result in database linked to document record

---

#### User Story 1.4: Search and Filter Documents
**As a** user with 50+ uploaded documents
**I want to** quickly find my passport or a specific tax document
**So that** I don't waste time scrolling through hundreds of files

**Acceptance Criteria:**
1. Search bar is prominently displayed at top of documents page
2. User can search by filename (partial match, case-insensitive)
3. User can filter by category using dropdown or chips (Receipt, Bill, Medical, Tax, ID, Manual, Other)
4. User can filter by upload date range (last 7 days, last 30 days, last year, custom range)
5. Filters can be combined (e.g., "Receipts from last 30 days")
6. Search results appear instantly (< 500ms)
7. Document count is displayed (e.g., "24 documents found")
8. User can clear all filters with one click

**Edge Cases:**
- No documents match search: Show empty state with "No documents found. Try different filters."
- User searches with special characters: Search handles gracefully
- User applies conflicting filters: UI prevents (e.g., can't select multiple exclusive categories)

**UI/UX Requirements:**
- Search bar has magnifying glass icon
- Active filters shown as removable chips
- Document count updates in real-time as filters are applied
- "Clear all filters" button appears when any filter is active
- Empty state includes illustration and helpful text

**Technical Requirements:**
- Search implemented with SQL ILIKE for partial matching
- Filtering uses indexed database columns
- Pagination for results (20 documents per page)
- URL state persistence (filters reflected in URL query params)

---

### Feature 2: Task Management

#### User Story 2.1: Create Task with Details
**As a** parent managing household chores
**I want to** create a task with a title, due date, and priority
**So that** I can keep track of what needs to be done and when

**Acceptance Criteria:**
1. User clicks "Add Task" button (floating action button or prominent in UI)
2. Modal or form appears with fields: Title (required), Description (optional), Due Date (date picker), Priority (High/Medium/Low dropdown), Category (dropdown)
3. User can set due date via calendar picker or quick options ("Today", "Tomorrow", "Next Week")
4. User can select priority with visual indicators (red=high, yellow=medium, green=low)
5. User can optionally assign category (Household, Shopping, Bills, Health, Work, Personal, Other)
6. Form validation: Title is required (1-200 chars), Due date cannot be in past
7. Upon clicking "Create", task appears in task list immediately (optimistic update)
8. Success confirmation appears (toast or message)
9. Form resets for creating another task or modal closes

**Edge Cases:**
- User tries to create task without title: Show inline error "Title is required"
- User sets due date to past date: Show warning "Due date cannot be in the past"
- User's internet drops during creation: Show error, allow retry
- User clicks "Create" multiple times rapidly: Prevent duplicate submissions

**UI/UX Requirements:**
- "Add Task" button is sticky/always accessible (floating action button on mobile)
- Calendar picker uses native date input on mobile, custom picker on desktop
- Priority selector uses color-coded buttons or dropdown with colored indicators
- Form has clear "Cancel" and "Create" buttons
- Loading state on "Create" button (spinner + disabled state)

**Technical Requirements:**
- POST /api/tasks endpoint with Pydantic validation
- Store task in database with fields: id, user_id, household_id, title, description, due_date, priority, category, status, created_at
- Return created task with ID in response
- Frontend uses React Query mutation with optimistic updates

---

#### User Story 2.2: View Tasks in Calendar Format
**As a** user planning my week
**I want to** see all my tasks displayed on a calendar
**So that** I can visualize when things are due and plan my time accordingly

**Acceptance Criteria:**
1. User navigates to Tasks page and sees tab options: "List" and "Calendar"
2. Clicking "Calendar" tab displays monthly calendar view
3. Tasks appear on their due dates as colored dots or mini-cards
4. Each task shows: Title (truncated if long), Priority indicator (color-coded)
5. User can navigate between months using prev/next arrows
6. User can click on a task to view details or edit
7. User can click on a date to create task with that due date pre-filled
8. "Today" button returns calendar to current date
9. Tasks with no due date appear in a "No Date" section below calendar

**Edge Cases:**
- User has 10+ tasks on one day: Show count indicator (e.g., "+3 more"), expand on click
- User is viewing future month: Today's date is still highlighted for context
- Task due date changes: Calendar updates immediately (optimistic)

**UI/UX Requirements:**
- Use react-big-calendar or similar library for calendar component
- Color-coding: High priority (red), Medium (yellow), Low (green/blue)
- Responsive design: Monthly view on desktop, weekly view on mobile
- Smooth transitions when navigating months
- Clear visual distinction between past, today, and future dates

**Technical Requirements:**
- GET /api/tasks?start_date=YYYY-MM-DD&end_date=YYYY-MM-DD endpoint for date range queries
- Frontend loads tasks for visible month + 1 month buffer
- Cache task data to minimize API calls when navigating calendar
- Handle timezone conversions properly (store in UTC, display in user's timezone)

---

#### User Story 2.3: Mark Task as Complete
**As a** user who just finished a task
**I want to** mark it as complete with one click
**So that** I can track my progress and feel accomplished

**Acceptance Criteria:**
1. Each task in list view has a checkbox or "Complete" button
2. Clicking checkbox immediately marks task as complete
3. Completed task visually changes (strikethrough text, grayed out, or moved to separate section)
4. Completion timestamp is recorded
5. User can undo completion within 5 seconds via "Undo" toast notification
6. Completed tasks can be filtered out of view (toggle "Show completed tasks")
7. In calendar view, completed tasks show checkmark icon

**Edge Cases:**
- User accidentally clicks complete: Undo option available
- User loses internet after clicking complete: Task marked complete locally, syncs when connection restored
- User marks recurring task complete: Next instance is created automatically (if recurring feature implemented)

**UI/UX Requirements:**
- Checkbox has clear checked/unchecked states with animations
- Completed task shows visual feedback (fade out, slide, or strikethrough)
- "Undo" toast appears at bottom of screen for 5 seconds
- Smooth animation when task moves to completed section

**Technical Requirements:**
- PATCH /api/tasks/{id}/complete endpoint
- Update status field to "completed" and set completed_at timestamp
- Optimistic update on frontend (immediate UI change)
- Sync with backend, rollback if error occurs

---

#### User Story 2.4: Today's Tasks Dashboard Widget
**As a** user opening the app in the morning
**I want to** immediately see tasks due today
**So that** I know what I need to accomplish without navigating through the app

**Acceptance Criteria:**
1. Dashboard (home page) shows "Today's Tasks" widget prominently
2. Widget displays all tasks with due date = today
3. Tasks are sorted by priority (High → Medium → Low)
4. Each task shows: Checkbox, Title, Priority indicator
5. Clicking checkbox marks task complete (inline)
6. Clicking task title opens task details
7. If no tasks due today, shows encouraging message: "All clear for today! 🎉"
8. Widget shows count: "3 tasks due today"

**Edge Cases:**
- User has 20+ tasks due today: Show top 5 with "View all" link
- User completes all tasks: Widget updates to "All clear" state
- It's past midnight: Widget updates to show new day's tasks

**UI/UX Requirements:**
- Widget has clear heading "Today's Tasks" with date
- Compact design (doesn't dominate dashboard)
- Color-coded priority indicators
- Smooth animations when checking off tasks
- Empty state has positive, encouraging tone

**Technical Requirements:**
- GET /api/tasks?due_date=today&status=active endpoint
- Auto-refresh widget when date changes (midnight rollover)
- Use React Query with refetch interval or WebSocket for real-time updates
- Cache tasks for offline access

---

### Feature 3: Finance Tracking

#### User Story 3.1: Create Expense Entry with Receipt Link
**As a** user who just uploaded a grocery receipt
**I want to** create an expense entry linked to that receipt
**So that** I have documentation for my spending

**Acceptance Criteria:**
1. User navigates to Finances → Add Expense
2. Form displays fields: Amount (required), Category (required dropdown), Date (required date picker), Description (optional text), Receipt (optional document link)
3. If arriving from document with extracted metadata, form is pre-filled with date, amount, merchant
4. User selects category from predefined list: Groceries, Dining Out, Transportation, Utilities, Healthcare, Shopping, Entertainment, Education, Insurance, Other
5. User can link to uploaded receipt document via "Attach Receipt" button
6. Clicking "Attach Receipt" opens modal showing recent documents, filterable by "Receipts"
7. User can create expense without receipt (manual entry)
8. Form validation: Amount must be positive number, Category required, Date cannot be in future
9. Upon clicking "Save", expense is created and user sees confirmation
10. User is redirected to Finances overview showing updated budget

**Edge Cases:**
- User enters negative amount: Show error "Amount must be positive"
- User enters date in future: Allow but show warning "Future date detected"
- User tries to link already-linked receipt: Show info "This receipt is already linked to an expense"
- Form submission fails: Show error with retry option, preserve entered data

**UI/UX Requirements:**
- Amount input has currency symbol prefix ($, €, etc.) based on user locale
- Category dropdown has icons for visual identification
- Date picker defaults to today, allows quick selection (Today, Yesterday buttons)
- "Attach Receipt" shows thumbnail preview of selected document
- Form has clear "Cancel" and "Save Expense" buttons
- Success toast: "Expense added! Your budget has been updated."

**Technical Requirements:**
- POST /api/expenses endpoint with Pydantic schema validation
- Store expense in database: id, user_id, household_id, amount, category, date, description, receipt_document_id (nullable foreign key), created_at
- If receipt_document_id provided, validate document exists and belongs to user
- Return created expense with linked receipt details

---

#### User Story 3.2: View Monthly Budget Overview
**As a** user tracking family expenses
**I want to** see how much I've spent in each category vs my budget
**So that** I can stay on track financially and avoid overspending

**Acceptance Criteria:**
1. User navigates to Finances page, sees "Monthly Overview" as default view
2. Overview displays current month's budget status for each category
3. For each category, user sees: Category name & icon, Budget amount (if set), Actual spending, Remaining amount (or overage), Progress bar (visual indicator)
4. Progress bar color changes based on status: Green (<70% of budget), Yellow (70-90%), Red (>90% or over budget)
5. Total income vs total expenses summary at top
6. User can change month using month selector (previous month, next month)
7. User can click on category to see detailed transactions for that category
8. If no budget set for category, shows "No budget set" with option to set one

**Edge Cases:**
- User has no expenses this month: Show "No expenses yet this month" with "Add Expense" button
- User has no budgets set: Show onboarding message "Set your budgets to start tracking"
- User has overspent in category: Progress bar shows red, displays amount over budget
- User views future month: Shows $0 spending (no future transactions)

**UI/UX Requirements:**
- Clean, scannable layout with visual hierarchy
- Color-coded progress bars with percentage labels
- Summary cards at top for total income, total expenses, net (income - expenses)
- Charts/visualizations: Pie chart showing spending by category, bar chart showing budget vs actual
- Responsive design: Stacked layout on mobile, grid on desktop

**Technical Requirements:**
- GET /api/budgets/monthly?month=YYYY-MM endpoint
- Aggregation query calculating total expenses per category for selected month
- Join with budgets table to get budget amounts
- Return structured data: `{category, budget, actual, remaining, percentage}`
- Implement caching for performance (monthly summaries don't change frequently)

---

#### User Story 3.3: Set Category Budgets
**As a** user wanting to control spending
**I want to** set monthly budget limits for each expense category
**So that** I receive feedback when approaching or exceeding my limits

**Acceptance Criteria:**
1. User clicks "Edit Budgets" button on Monthly Overview page
2. Modal or page displays all expense categories with input fields for budget amounts
3. User can enter monthly budget amount for each category (optional, can leave blank)
4. Input validation: Amount must be positive number or zero
5. User can save all budgets at once with "Save Budgets" button
6. Upon saving, budgets are stored and Monthly Overview updates immediately
7. User can return to this page anytime to update budgets
8. Budgets persist month-to-month until changed by user

**Edge Cases:**
- User sets budget to $0: Treated as "no budget set"
- User decreases budget below current month's spending: Progress bar shows overage
- User's internet drops during save: Show error, preserve entered values

**UI/UX Requirements:**
- Budget input fields have currency symbol prefix
- Input fields use number keyboard on mobile
- "Suggested Budget" hints based on past 3 months' average spending (if data available)
- Clear "Cancel" and "Save Budgets" buttons
- Success message: "Budgets updated successfully!"

**Technical Requirements:**
- POST /api/budgets endpoint (upsert operation)
- Database schema: Budget (id, user_id, household_id, category, monthly_limit, created_at, updated_at)
- Use upsert to update existing budget or create new one
- Validate user owns household before saving

---

#### User Story 3.4: View Transaction List
**As a** user reviewing my finances
**I want to** see a list of all my expenses and income
**So that** I can understand where my money is going and coming from

**Acceptance Criteria:**
1. User navigates to Finances → Transactions
2. List displays all transactions (expenses and income) sorted by date (newest first)
3. Each transaction shows: Date, Description (or merchant name), Category, Amount (color-coded: red for expenses, green for income), Receipt icon if linked
4. User can filter by transaction type (All, Expenses Only, Income Only)
5. User can filter by category
6. User can filter by date range (This Month, Last Month, Last 3 Months, Custom Range)
7. User can search by description
8. Clicking on transaction opens detail view or edit modal
9. Clicking receipt icon opens linked receipt document
10. Pagination: Show 20 transactions per page with "Load More" button

**Edge Cases:**
- User has hundreds of transactions: Pagination prevents performance issues
- User has no transactions: Show empty state "No transactions yet. Add your first expense or income."
- Linked receipt is deleted: Show "Receipt not available" placeholder

**UI/UX Requirements:**
- Clean table or card layout (table on desktop, cards on mobile)
- Clear visual distinction between income (green) and expenses (red)
- Receipt icon is clickable and shows tooltip "View receipt"
- Filters are sticky (remain visible when scrolling)
- Loading states when fetching more transactions

**Technical Requirements:**
- GET /api/transactions?type=all&category=&start_date=&end_date=&limit=20&offset=0 endpoint
- Union query combining expenses and income tables
- Support for pagination via limit/offset
- Include linked receipt metadata in response (filename, url)

---

## Key Metrics to Track

### Product Metrics (User Behavior)

**Feature Adoption & Engagement**
- **Document Uploads Per User Per Week**
  - Target: 5-10 documents/week in first month
  - Measurement: Count of documents created per user, grouped by week
  - Why: Indicates whether users find document management valuable

- **Task Completions Per User Per Week**
  - Target: 70% of created tasks marked complete within 7 days
  - Measurement: Ratio of completed tasks to created tasks
  - Why: Measures actual usage vs just experimentation

- **Expense Entries Per User Per Week**
  - Target: 10-15 expenses/week (reflecting daily spending)
  - Measurement: Count of expense records created per user
  - Why: Indicates whether manual entry burden is acceptable

- **Feature Usage Rate**
  - Document Management: % of users who upload at least 1 doc/week
  - Task Management: % of users who create at least 1 task/week
  - Finance Tracking: % of users who log at least 1 expense/week
  - Target: 60%+ for each feature by end of month 1
  - Why: Identifies which features resonate most

**User Retention & Activity**
- **Daily Active Users (DAU)**
  - Target: 40% of registered users (POC phase)
  - Measurement: Unique users with at least 1 session per day
  - Why: Core engagement metric

- **Weekly Active Users (WAU)**
  - Target: 70% of registered users
  - Measurement: Unique users with at least 1 session per week
  - Why: Indicates habit formation

- **Session Duration**
  - Target: 3-5 minutes average
  - Measurement: Time from login to logout/session end
  - Why: Longer sessions may indicate confusion; shorter may indicate efficiency

- **Sessions Per User Per Week**
  - Target: 5-7 sessions (daily usage)
  - Measurement: Count of distinct sessions per user
  - Why: Indicates if app is becoming part of daily routine

**User Satisfaction**
- **Net Promoter Score (NPS)**
  - Target: 40+ (good for early product)
  - Measurement: Survey after 2 weeks of usage
  - Why: Gold standard for user satisfaction

- **Feature Satisfaction Ratings**
  - In-app rating prompt: "How useful is document classification?"
  - 5-star scale for each feature
  - Target: 4.0+ average
  - Why: Identifies which features to double down on

### AI/ML Performance Metrics

**Classification Accuracy**
- **Overall Classification Accuracy**
  - Target: 80%+
  - Measurement: % of documents where AI category matches human judgment
  - Test set: 50+ diverse documents reviewed by 2-3 people
  - Why: Core value proposition relies on accurate classification

- **Classification Confidence Calibration**
  - Target: High confidence (>80%) correlates with 90%+ accuracy
  - Measurement: Accuracy rate for docs classified at each confidence level
  - Why: Ensures confidence scores are trustworthy

- **Category-Specific Accuracy**
  - Measure accuracy per category (Receipt, Bill, Medical, etc.)
  - Target: 85%+ for common categories (Receipt, Bill), 70%+ for rare ones
  - Why: Identifies which categories need prompt improvement

**Metadata Extraction Performance**
- **Receipt Data Extraction Success Rate**
  - Target: 70%+ of receipts have all fields (date, amount, merchant) extracted
  - Measurement: % of receipts where AI returns structured data with high confidence
  - Why: Determines ROI of auto-extraction vs manual entry

- **Extraction Field Accuracy**
  - Date accuracy: 90%+ (critical for expense tracking)
  - Amount accuracy: 95%+ (critical for budget tracking)
  - Merchant accuracy: 80%+ (nice-to-have, allows manual correction)
  - Measurement: Manual review of 50+ extracted receipts
  - Why: Identifies which fields need prompt engineering

**AI Performance & Costs**
- **Classification Processing Time**
  - Target: < 5 seconds per document
  - Measurement: Time from upload complete to classification result
  - Why: Impacts user experience

- **LLM API Costs Per Classification**
  - Target: < $0.05 per document (if using paid API)
  - Measurement: Total API costs / # of classifications
  - Why: Determines scalability and unit economics

- **Manual Override Rate**
  - Target: < 20% of classifications manually changed by users
  - Measurement: % of documents where user changes AI category
  - Why: Proxy for user trust in AI; high rate indicates poor accuracy

### Technical Performance Metrics

**Application Performance**
- **Page Load Time (p50, p95)**
  - Target: p50 < 1.5s, p95 < 3s
  - Measurement: Vercel analytics or Lighthouse
  - Why: Speed is critical for mobile users

- **API Response Time (p50, p95, p99)**
  - Target: p50 < 200ms, p95 < 500ms, p99 < 1s
  - Measurement: Railway logs or APM tool
  - Why: Snappy responses improve perceived performance

- **Document Upload Time**
  - Target: < 3 seconds for 5MB file on 4G connection
  - Measurement: Time from file selected to upload complete
  - Why: Frequent action, must be fast

- **Database Query Performance**
  - Target: 95% of queries < 100ms
  - Measurement: Database slow query logs
  - Why: Prevents performance degradation as data grows

**Reliability & Stability**
- **Application Uptime**
  - Target: 99%+ (allows ~7 hours downtime/month)
  - Measurement: UptimeRobot or Checkly monitoring
  - Why: Users lose trust if app is frequently unavailable

- **API Error Rate**
  - Target: < 1% of requests result in 5xx errors
  - Measurement: Backend logs, Sentry error count
  - Why: Indicates backend stability

- **Failed Upload Rate**
  - Target: < 2% of uploads fail
  - Measurement: Upload endpoint error rate
  - Why: Core feature must be highly reliable

- **Client-Side Error Rate**
  - Target: < 5 errors per 1000 sessions
  - Measurement: Sentry error tracking
  - Why: Identifies frontend bugs impacting users

**Security & Compliance**
- **Security Vulnerability Count**
  - Target: 0 critical, 0 high severity vulnerabilities
  - Measurement: npm audit, OWASP ZAP, manual pen testing
  - Why: Security is non-negotiable for family data

- **Failed Authentication Attempts**
  - Monitor rate of failed logins (potential brute force attacks)
  - Alert if > 10 failures from same IP in 5 minutes
  - Why: Early warning of security threats

### Development & Quality Metrics

**Code Quality**
- **Test Coverage**
  - Target: 70%+ overall, 90%+ for critical paths
  - Measurement: Jest/pytest coverage reports
  - Why: Ensures code is maintainable and regression-proof

- **Critical Bug Count**
  - Target: 0 P0 bugs, < 5 P1 bugs at POC launch
  - Measurement: Bug tracking system (GitHub Issues, Linear)
  - Why: Bugs erode user trust

- **Technical Debt**
  - Track TODOs, FIXMEs, and known issues
  - Target: < 20 items in technical debt backlog
  - Why: Prevents accumulation of shortcuts

**Development Velocity**
- **Feature Completion Rate**
  - Target: 90%+ of Week 1 planned features completed by end of Week 1
  - Measurement: Task completion in project management tool
  - Why: Indicates realistic planning and execution

- **Deployment Frequency**
  - Target: Daily deployments to staging, 2-3x/week to production
  - Measurement: GitHub Actions deployment logs
  - Why: Enables rapid iteration

### Business & Cost Metrics

**Infrastructure Costs**
- **Monthly Operating Costs**
  - Target: < $20/month during POC (free tiers + minimal paid)
  - Measurement: Vercel, Railway, Supabase, Claude API bills
  - Why: Proves cost-effective approach

- **Cost Per User**
  - Target: < $0.50/user/month
  - Measurement: Total costs / # of active users
  - Why: Informs pricing strategy and scalability

- **LLM API Cost Per User**
  - Target: < $0.10/user/month
  - Measurement: Claude API costs / # of active users
  - Why: AI costs are variable, need to track separately

**Growth Metrics (if POC goes to beta)**
- **User Acquisition Rate**
  - # of new signups per week
  - Track source (direct, referral, organic, ads)

- **Activation Rate**
  - % of signups who complete first action (upload doc, create task, log expense)
  - Target: 60%+ complete at least 1 action within 24 hours

- **Referral Rate**
  - % of users who invite another household member or friend
  - Target: 20%+ invite at least 1 person

---

## Development Team Brief

### Overview
We're building a **Proof of Concept (POC) for Homefy**, an AI-powered family assistant that helps busy families organize documents, tasks, and finances. The POC will demonstrate the core value proposition: using AI to automatically classify documents and extract data, reducing manual work for users.

**Timeline:** 3-4 weeks
**Team:** 9 specialized roles (AI agents working collaboratively)
**Goal:** Working POC deployed to production with 3 core features

---

### What We're Building (POC Scope)

**3 Core Features:**
1. **AI Document Classification** - Upload docs → AI categorizes automatically → Extract metadata from receipts
2. **Task Management** - Create tasks → View in list/calendar → Track completions
3. **Finance Tracking** - Log expenses/income → Set budgets → View spending analytics

**What We're NOT Building (Defer to MVP):**
- Multi-household member support (POC is single-user)
- Push notifications
- Conversational AI chat interface
- Calendar event management (tasks only)
- Shopping lists
- Mobile native apps (PWA is sufficient)
- Semantic document search (basic search only)
- Third-party integrations (Google Calendar, email, etc.)

---

### Technical Stack (Pre-Decided)

**Frontend:**
- Next.js 14 (App Router) + TypeScript
- Tailwind CSS for styling
- React Query for data fetching
- Deployed to Vercel (free tier)

**Backend:**
- FastAPI (Python 3.11+)
- PostgreSQL with pgvector extension
- SQLAlchemy or Prisma for ORM
- Deployed to Railway (free tier)

**Storage:**
- Supabase Storage for documents (free tier, 1GB)

**AI/ML:**
- Document Classification: Ollama (local, free) OR Claude Haiku API (~$0.25/1M tokens)
- Metadata Extraction: Same LLM as classification
- Vector Search: pgvector (for future semantic search, setup in POC)

**Tooling:**
- GitHub for version control
- GitHub Actions for CI/CD
- Sentry for error tracking (free tier)
- Jest + Playwright for testing

---

### Build Order (What to Build First)

**Week 1: Foundation**
1. **Setup projects** (Frontend, Backend, Database, Deployment)
2. **Authentication system** (Register, Login, JWT tokens)
3. **Document upload** (Without AI classification initially)
4. **Design system** (Base components, design tokens)

**Week 2: Document AI**
1. **AI classification service** (Setup Ollama or Claude Haiku)
2. **Classification endpoint** (Integrate AI into upload flow)
3. **Metadata extraction** (For receipts: date, amount, merchant)
4. **Document list & search** (View, filter, search uploaded docs)

**Week 3: Tasks & Finance**
1. **Task management** (Create, edit, complete tasks)
2. **Task calendar view** (Monthly calendar, today's tasks widget)
3. **Finance tracking** (Expense/income entry, receipt linking)
4. **Budget overview** (Set budgets, view spending vs budget)

**Week 4: Polish & Deploy**
1. **Bug fixing** (Fix all P0/P1 bugs from QA)
2. **Performance optimization** (Speed up slow queries, reduce API costs)
3. **UI polish** (Match design system, improve animations)
4. **Testing** (E2E tests, security testing, cross-browser)
5. **Documentation** (API docs, deployment guide, known issues)

---

### Key Architectural Decisions (Already Made)

**ADR 1: Use Ollama (local) OR Claude Haiku for LLM**
- **Rationale:** Cost-effective for POC. Ollama is free but requires local setup. Claude Haiku is cheap (~$0.25/1M tokens) and easy to integrate.
- **Decision:** Start with Claude Haiku for ease of setup. Optionally add Ollama for cost comparison.

**ADR 2: Use pgvector instead of dedicated vector database (Pinecone, Weaviate)**
- **Rationale:** pgvector is free (built into PostgreSQL), reduces infrastructure complexity, good enough for POC scale.
- **Decision:** Setup pgvector extension now, use for semantic search in MVP phase.

**ADR 3: Use Supabase Storage instead of AWS S3**
- **Rationale:** Free tier (1GB), easy authentication integration, simpler than AWS for POC.
- **Decision:** Supabase Storage. Migrate to S3 if we hit storage limits or need CDN.

**ADR 4: Deploy to Vercel + Railway instead of AWS/GCP**
- **Rationale:** Free tiers, zero DevOps config, fast deployments. Perfect for POC.
- **Decision:** Vercel (frontend), Railway (backend + PostgreSQL). Optionally use Railway for Redis if needed.

**ADR 5: Use JWT tokens (not sessions) for authentication**
- **Rationale:** Stateless, scales easily, works well with separate frontend/backend.
- **Decision:** JWT access tokens (15 min expiry) + refresh tokens (7 day expiry). Store in httpOnly cookies.

**ADR 6: Manual expense entry (not bank connections)**
- **Rationale:** Privacy-focused, no regulatory compliance needed, simpler to build.
- **Decision:** Users manually enter expenses. Can link to receipt documents. No Plaid or bank integrations.

---

### Success Criteria Reminder

**POC is successful if:**
- User can upload document → AI classifies with 80%+ accuracy → User can view in organized list
- User can create task → View in calendar → Mark complete
- User can log expense → Link to receipt → View budget overview
- App is mobile-responsive and accessible
- No critical bugs, 70%+ test coverage
- Deployed to production with public URLs

**POC can still ship with:**
- Some low-priority bugs (P2/P3)
- Missing nice-to-have features (dark mode, recurring tasks, etc.)
- Basic UI (not pixel-perfect)
- Limited users (5-10 beta testers)

---

### Communication & Collaboration

**Daily Standups (Async):**
- Post update in Slack/Discord: What you completed, what you're working on, any blockers
- Tag relevant team members for dependencies

**Mid-Week Sync (Wednesday):**
- 30-minute call/async update
- Product Manager reviews progress vs plan
- Adjust priorities if needed
- Demo completed work

**End-of-Week Review (Friday):**
- Demo week's deliverables
- Retrospective: What went well, what to improve
- Plan next week's priorities

**Collaboration Tools:**
- **Code:** GitHub repository (`homefyproject`)
- **Docs:** Project markdown files (GEMINI.md, PROJECT_PLAN.md, etc.)
- **Issues:** GitHub Issues for bug tracking
- **Design:** Figma for mockups (link in `/mockup/` folder)

---

### Roles & Responsibilities Summary

**Product Manager (You):**
- Define scope and priorities
- Write user stories and acceptance criteria
- Measure success metrics
- Make feature trade-off decisions
- Demo to stakeholders

**Technical Architect:**
- Design system architecture
- Make technology decisions (ADRs)
- Define API contracts
- Review code for architecture compliance
- Troubleshoot technical blockers

**UI/UX Designer:**
- Create mockups and prototypes
- Design all UI states (loading, error, empty)
- Specify component interactions
- Ensure accessibility compliance
- Provide feedback on implemented UI

**Frontend Developer:**
- Build Next.js application
- Implement design system components
- Integrate with backend APIs
- Optimize performance
- Write frontend tests

**Backend Developer:**
- Build FastAPI application
- Design and implement database schema
- Create API endpoints
- Integrate with Supabase Storage
- Write backend tests

**AI/ML Engineer:**
- Setup LLM (Ollama or Claude Haiku)
- Build document classification service
- Implement metadata extraction
- Optimize prompts for accuracy
- Measure and improve AI performance

**QA Engineer:**
- Write test plan
- Create automated tests (unit, integration, E2E)
- Manual testing (cross-browser, mobile)
- Performance and security testing
- Track bugs and verify fixes

**DevOps Engineer:**
- Setup local dev environment (Docker Compose)
- Deploy to Vercel + Railway
- Configure CI/CD pipelines
- Setup monitoring and logging
- Write deployment documentation

**Security Specialist:**
- Review authentication implementation
- Define file upload security requirements
- Conduct security code review
- Perform penetration testing
- Document security vulnerabilities and fixes

---

### Anti-Patterns to Avoid

**Scope Creep:**
- Do NOT add features not in the POC spec
- Do NOT spend time on "nice-to-have" features
- If tempted, add to "MVP Backlog" instead

**Premature Optimization:**
- Do NOT optimize for 10,000 users (we have 5-10)
- Do NOT build complex caching unless performance is actually slow
- Focus on correctness first, speed second

**Over-Engineering:**
- Do NOT build abstractions for "future flexibility"
- Do NOT add architectural complexity without clear need
- Keep it simple (YAGNI - You Aren't Gonna Need It)

**Analysis Paralysis:**
- Do NOT spend days debating tech choices (ADRs are already made)
- Do NOT wait for perfect design (iterate based on user feedback)
- Bias toward action: build, test, learn

**Lack of Communication:**
- Do NOT work in isolation for days without updates
- Do NOT surprise the team with last-minute issues
- Communicate blockers early and often

---

### Getting Started Checklist

**All Team Members:**
- [ ] Read GEMINI.md (project overview)
- [ ] Read PROJECT_PLAN.md (full plan)
- [ ] Read POC_DELIVERABLES.md (this document)
- [ ] Review your role's Week 1 tasks in PROJECT_PLAN.md
- [ ] Setup local development environment
- [ ] Join communication channels (Slack/Discord)

**Frontend Developer:**
- [ ] Clone repository
- [ ] Run `cd frontend && npm install`
- [ ] Review design system in `/mockup/` folder
- [ ] Setup Vercel project for deployment

**Backend Developer:**
- [ ] Clone repository
- [ ] Run `cd backend && python -m venv venv && pip install -r requirements.txt`
- [ ] Setup Railway project for deployment
- [ ] Review database schema in PROJECT_PLAN.md

**AI/ML Engineer:**
- [ ] Decide: Ollama (local) or Claude Haiku (API)
- [ ] If Ollama: Install Ollama and pull Llama 3.2 Vision model
- [ ] If Claude: Get API key from Anthropic
- [ ] Review classification categories in user stories above

**DevOps Engineer:**
- [ ] Create `docker-compose.yml` for local PostgreSQL + Redis
- [ ] Write `.env.example` template
- [ ] Setup GitHub Actions workflows
- [ ] Create Vercel and Railway projects

**QA Engineer:**
- [ ] Review acceptance criteria in user stories above
- [ ] Create test plan document
- [ ] Setup pytest and Jest
- [ ] Collect diverse test documents (receipts, bills, IDs, etc.)

---

### Questions & Answers

**Q: What if we can't finish all 3 features in 3 weeks?**
A: Prioritize in this order: (1) Document Classification, (2) Finance Tracking, (3) Task Management. We can ship with 2 features if needed.

**Q: What if AI classification accuracy is below 80%?**
A: Iterate on prompt engineering. Try few-shot examples. Switch from Ollama to Claude Haiku if needed. As last resort, add manual classification with AI suggestions.

**Q: What if free tiers run out?**
A: We have budget for ~$20/month. Upgrade to paid tiers if needed. Optimize usage first (reduce API calls, compress images, etc.).

**Q: Who makes final product decisions?**
A: Product Manager owns scope and priorities. Technical Architect owns technical decisions. Escalate conflicts to both.

**Q: Can we change the tech stack?**
A: Only if there's a critical blocker. ADRs are documented decisions. Changing tech mid-sprint is risky. Discuss with Technical Architect first.

**Q: How do we handle disagreements?**
A: (1) Try to align with data/user needs. (2) If still unclear, Product Manager decides for product questions, Technical Architect for tech questions. (3) Document the decision and move forward.

**Q: What's the POC demo plan?**
A: Week 4, Product Manager will record a 5-7 minute demo video showing: (1) Upload receipt → AI classifies → Extract data, (2) Create expense from receipt, (3) View budget overview, (4) Create task, (5) View calendar. Invite 5-10 beta users to test.

---

### Let's Ship This! 🚀

**Remember:**
- **Scope discipline:** Stick to the 3 core features
- **Bias toward action:** Build, test, iterate
- **Quality over perfection:** Working POC beats perfect design
- **Communication:** Daily updates, surface blockers early
- **User focus:** Every decision driven by target user needs (busy families)

**End of Week 4, we will have:**
- A deployed, working AI Family Assistant POC
- Real users testing and giving feedback
- Data to inform MVP roadmap
- Proof that AI document classification adds real value

**Let's build something families will love!**

---

**Contact Product Manager:** For scope questions, priority decisions, or user feedback

**Contact Technical Architect:** For technical blockers, architecture questions, or tech decisions

**Status Updates:** Daily async standups, mid-week sync, end-of-week demo
