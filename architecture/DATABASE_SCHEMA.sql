-- ============================================================================
-- Homefy Database Schema
-- ============================================================================
-- PostgreSQL 15+ with pgvector extension
-- Purpose: Family assistant app with documents, tasks, and finance tracking
-- Author: Technical Architect
-- Date: 2025-11-07
-- ============================================================================

-- Enable required extensions
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pgvector";

-- ============================================================================
-- USERS & HOUSEHOLDS
-- ============================================================================

-- Users table: Individual user accounts
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    email VARCHAR(255) UNIQUE NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    full_name VARCHAR(255) NOT NULL,
    avatar_url TEXT,
    is_active BOOLEAN DEFAULT TRUE,
    is_verified BOOLEAN DEFAULT FALSE,
    verification_token VARCHAR(255),
    reset_password_token VARCHAR(255),
    reset_password_expires_at TIMESTAMPTZ,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW(),
    last_login_at TIMESTAMPTZ,

    CONSTRAINT email_format CHECK (email ~* '^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$')
);

-- Households table: Family units
CREATE TABLE households (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(255) NOT NULL,
    owner_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    invite_code VARCHAR(8) UNIQUE,  -- For inviting family members
    settings JSONB DEFAULT '{}',  -- Household preferences
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW(),

    CONSTRAINT name_not_empty CHECK (LENGTH(TRIM(name)) > 0)
);

-- Household members: Many-to-many relationship between users and households
CREATE TABLE household_members (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    household_id UUID NOT NULL REFERENCES households(id) ON DELETE CASCADE,
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    role VARCHAR(50) DEFAULT 'member',  -- owner, admin, member, viewer
    nickname VARCHAR(100),  -- Display name within household
    joined_at TIMESTAMPTZ DEFAULT NOW(),

    CONSTRAINT role_values CHECK (role IN ('owner', 'admin', 'member', 'viewer')),
    CONSTRAINT unique_household_member UNIQUE (household_id, user_id)
);

-- Refresh tokens: For JWT token refresh
CREATE TABLE refresh_tokens (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    token_hash VARCHAR(255) NOT NULL UNIQUE,
    expires_at TIMESTAMPTZ NOT NULL,
    is_revoked BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMPTZ DEFAULT NOW(),

    CONSTRAINT expires_future CHECK (expires_at > created_at)
);

-- ============================================================================
-- CATEGORIES
-- ============================================================================

-- Document categories: Classification types for documents
CREATE TABLE document_categories (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(100) NOT NULL UNIQUE,
    slug VARCHAR(100) NOT NULL UNIQUE,
    parent_id UUID REFERENCES document_categories(id) ON DELETE SET NULL,
    description TEXT,
    color VARCHAR(7) DEFAULT '#6B7280',  -- Hex color
    icon VARCHAR(50),  -- Icon name (e.g., 'receipt', 'medical')
    sort_order INTEGER DEFAULT 0,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMPTZ DEFAULT NOW(),

    CONSTRAINT color_hex CHECK (color ~* '^#[0-9A-F]{6}$')
);

-- Task categories: Types of household tasks
CREATE TABLE task_categories (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(100) NOT NULL UNIQUE,
    slug VARCHAR(100) NOT NULL UNIQUE,
    description TEXT,
    color VARCHAR(7) DEFAULT '#6B7280',
    icon VARCHAR(50),
    sort_order INTEGER DEFAULT 0,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMPTZ DEFAULT NOW(),

    CONSTRAINT color_hex CHECK (color ~* '^#[0-9A-F]{6}$')
);

-- Expense categories: Budget categories
CREATE TABLE expense_categories (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    household_id UUID REFERENCES households(id) ON DELETE CASCADE,  -- NULL = global category
    name VARCHAR(100) NOT NULL,
    slug VARCHAR(100) NOT NULL,
    parent_id UUID REFERENCES expense_categories(id) ON DELETE SET NULL,
    description TEXT,
    color VARCHAR(7) DEFAULT '#6B7280',
    icon VARCHAR(50),
    sort_order INTEGER DEFAULT 0,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMPTZ DEFAULT NOW(),

    CONSTRAINT color_hex CHECK (color ~* '^#[0-9A-F]{6}$'),
    CONSTRAINT unique_category_per_household UNIQUE (household_id, slug)
);

-- ============================================================================
-- DOCUMENTS
-- ============================================================================

-- Documents table: Uploaded files with AI classification
CREATE TABLE documents (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    household_id UUID NOT NULL REFERENCES households(id) ON DELETE CASCADE,
    uploaded_by UUID NOT NULL REFERENCES users(id) ON DELETE SET NULL,
    category_id UUID REFERENCES document_categories(id) ON DELETE SET NULL,

    -- File information
    filename VARCHAR(255) NOT NULL,
    original_filename VARCHAR(255) NOT NULL,
    file_url TEXT NOT NULL,
    file_size INTEGER NOT NULL,  -- Bytes
    mime_type VARCHAR(100) NOT NULL,
    file_extension VARCHAR(10),

    -- Classification
    classification_status VARCHAR(50) DEFAULT 'pending',  -- pending, processing, ready, failed, needs_review
    confidence_score DECIMAL(5, 4),  -- 0.0000 to 1.0000
    classification_metadata JSONB DEFAULT '{}',  -- AI response data

    -- Extracted metadata (for receipts, bills, etc.)
    extracted_data JSONB DEFAULT '{}',  -- {amount, date, merchant, etc.}

    -- Organization
    title VARCHAR(255),  -- User-provided title
    description TEXT,
    tags TEXT[],  -- Array of tags

    -- Date information
    document_date DATE,  -- Date on the document (e.g., receipt date)
    uploaded_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW(),

    -- Soft delete
    is_deleted BOOLEAN DEFAULT FALSE,
    deleted_at TIMESTAMPTZ,

    CONSTRAINT file_size_positive CHECK (file_size > 0),
    CONSTRAINT confidence_range CHECK (confidence_score >= 0 AND confidence_score <= 1),
    CONSTRAINT classification_status_values CHECK (
        classification_status IN ('pending', 'processing', 'ready', 'failed', 'needs_review')
    )
);

-- Document embeddings: Vector representations for semantic search
CREATE TABLE document_embeddings (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    document_id UUID NOT NULL REFERENCES documents(id) ON DELETE CASCADE,
    embedding vector(1536),  -- OpenAI ada-002 dimension (adjust if using different model)
    content_text TEXT,  -- Extracted text from document (OCR)
    chunk_index INTEGER DEFAULT 0,  -- For multi-page documents
    created_at TIMESTAMPTZ DEFAULT NOW(),

    CONSTRAINT unique_document_chunk UNIQUE (document_id, chunk_index)
);

-- Document shares: Share documents with specific household members (future)
CREATE TABLE document_shares (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    document_id UUID NOT NULL REFERENCES documents(id) ON DELETE CASCADE,
    shared_with_user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    shared_by_user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    permission VARCHAR(50) DEFAULT 'view',  -- view, edit
    expires_at TIMESTAMPTZ,
    created_at TIMESTAMPTZ DEFAULT NOW(),

    CONSTRAINT permission_values CHECK (permission IN ('view', 'edit')),
    CONSTRAINT unique_document_share UNIQUE (document_id, shared_with_user_id)
);

-- ============================================================================
-- TASKS
-- ============================================================================

-- Tasks table: Household task management
CREATE TABLE tasks (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    household_id UUID NOT NULL REFERENCES households(id) ON DELETE CASCADE,
    created_by UUID NOT NULL REFERENCES users(id) ON DELETE SET NULL,
    assigned_to UUID REFERENCES users(id) ON DELETE SET NULL,
    category_id UUID REFERENCES task_categories(id) ON DELETE SET NULL,

    -- Task details
    title VARCHAR(255) NOT NULL,
    description TEXT,
    status VARCHAR(50) DEFAULT 'pending',  -- pending, in_progress, completed, cancelled
    priority VARCHAR(50) DEFAULT 'medium',  -- low, medium, high, urgent

    -- Dates
    due_date DATE,
    due_time TIME,
    completed_at TIMESTAMPTZ,

    -- Recurrence (for recurring tasks)
    is_recurring BOOLEAN DEFAULT FALSE,
    recurrence_pattern JSONB,  -- {frequency: 'daily|weekly|monthly', interval: 1, days: [0,1,2...]}
    parent_task_id UUID REFERENCES tasks(id) ON DELETE SET NULL,  -- Link to recurring parent

    -- Related documents
    linked_document_id UUID REFERENCES documents(id) ON DELETE SET NULL,

    -- Reminders
    reminder_enabled BOOLEAN DEFAULT FALSE,
    reminder_datetime TIMESTAMPTZ,
    reminder_sent BOOLEAN DEFAULT FALSE,

    -- Metadata
    estimated_duration INTEGER,  -- Minutes
    tags TEXT[],

    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW(),

    -- Soft delete
    is_deleted BOOLEAN DEFAULT FALSE,
    deleted_at TIMESTAMPTZ,

    CONSTRAINT title_not_empty CHECK (LENGTH(TRIM(title)) > 0),
    CONSTRAINT status_values CHECK (status IN ('pending', 'in_progress', 'completed', 'cancelled')),
    CONSTRAINT priority_values CHECK (priority IN ('low', 'medium', 'high', 'urgent')),
    CONSTRAINT completed_status_requires_datetime CHECK (
        (status = 'completed' AND completed_at IS NOT NULL) OR
        (status != 'completed' AND completed_at IS NULL)
    )
);

-- Task comments: Collaboration on tasks (future)
CREATE TABLE task_comments (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    task_id UUID NOT NULL REFERENCES tasks(id) ON DELETE CASCADE,
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE SET NULL,
    comment TEXT NOT NULL,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW(),

    CONSTRAINT comment_not_empty CHECK (LENGTH(TRIM(comment)) > 0)
);

-- ============================================================================
-- FINANCES
-- ============================================================================

-- Expenses table: Expense tracking
CREATE TABLE expenses (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    household_id UUID NOT NULL REFERENCES households(id) ON DELETE CASCADE,
    created_by UUID NOT NULL REFERENCES users(id) ON DELETE SET NULL,
    category_id UUID NOT NULL REFERENCES expense_categories(id) ON DELETE RESTRICT,

    -- Expense details
    amount DECIMAL(12, 2) NOT NULL,
    currency VARCHAR(3) DEFAULT 'USD',
    description TEXT,
    merchant VARCHAR(255),

    -- Date
    expense_date DATE NOT NULL,

    -- Payment method
    payment_method VARCHAR(50),  -- cash, credit_card, debit_card, bank_transfer, etc.

    -- Related documents
    receipt_document_id UUID REFERENCES documents(id) ON DELETE SET NULL,

    -- Metadata
    tags TEXT[],
    notes TEXT,
    is_recurring BOOLEAN DEFAULT FALSE,
    recurrence_pattern JSONB,

    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW(),

    -- Soft delete
    is_deleted BOOLEAN DEFAULT FALSE,
    deleted_at TIMESTAMPTZ,

    CONSTRAINT amount_positive CHECK (amount > 0),
    CONSTRAINT currency_code CHECK (LENGTH(currency) = 3)
);

-- Income table: Income tracking
CREATE TABLE income (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    household_id UUID NOT NULL REFERENCES households(id) ON DELETE CASCADE,
    created_by UUID NOT NULL REFERENCES users(id) ON DELETE SET NULL,

    -- Income details
    amount DECIMAL(12, 2) NOT NULL,
    currency VARCHAR(3) DEFAULT 'USD',
    source VARCHAR(255) NOT NULL,  -- salary, freelance, investment, gift, etc.
    description TEXT,

    -- Date
    income_date DATE NOT NULL,

    -- Metadata
    tags TEXT[],
    notes TEXT,
    is_recurring BOOLEAN DEFAULT FALSE,
    recurrence_pattern JSONB,

    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW(),

    -- Soft delete
    is_deleted BOOLEAN DEFAULT FALSE,
    deleted_at TIMESTAMPTZ,

    CONSTRAINT amount_positive CHECK (amount > 0),
    CONSTRAINT currency_code CHECK (LENGTH(currency) = 3),
    CONSTRAINT source_not_empty CHECK (LENGTH(TRIM(source)) > 0)
);

-- Budgets table: Monthly budget limits by category
CREATE TABLE budgets (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    household_id UUID NOT NULL REFERENCES households(id) ON DELETE CASCADE,
    category_id UUID NOT NULL REFERENCES expense_categories(id) ON DELETE CASCADE,

    -- Budget details
    monthly_limit DECIMAL(12, 2) NOT NULL,
    currency VARCHAR(3) DEFAULT 'USD',

    -- Time period
    start_date DATE NOT NULL,
    end_date DATE,  -- NULL = ongoing

    -- Alerts
    alert_threshold DECIMAL(5, 2) DEFAULT 0.80,  -- Alert at 80% of budget
    alert_enabled BOOLEAN DEFAULT TRUE,

    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW(),

    CONSTRAINT monthly_limit_positive CHECK (monthly_limit > 0),
    CONSTRAINT currency_code CHECK (LENGTH(currency) = 3),
    CONSTRAINT alert_threshold_range CHECK (alert_threshold > 0 AND alert_threshold <= 1),
    CONSTRAINT unique_budget_per_category UNIQUE (household_id, category_id, start_date)
);

-- ============================================================================
-- AUDIT & ACTIVITY
-- ============================================================================

-- Activity log: Track important user actions (future)
CREATE TABLE activity_log (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES users(id) ON DELETE SET NULL,
    household_id UUID REFERENCES households(id) ON DELETE CASCADE,
    action VARCHAR(100) NOT NULL,  -- 'document.upload', 'task.create', 'expense.create'
    entity_type VARCHAR(50),  -- 'document', 'task', 'expense'
    entity_id UUID,
    metadata JSONB DEFAULT '{}',
    ip_address INET,
    user_agent TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- ============================================================================
-- INDEXES FOR PERFORMANCE
-- ============================================================================

-- Users
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_is_active ON users(is_active) WHERE is_active = TRUE;

-- Households
CREATE INDEX idx_households_owner_id ON households(owner_id);
CREATE INDEX idx_households_invite_code ON households(invite_code) WHERE invite_code IS NOT NULL;

-- Household members
CREATE INDEX idx_household_members_household_id ON household_members(household_id);
CREATE INDEX idx_household_members_user_id ON household_members(user_id);

-- Refresh tokens
CREATE INDEX idx_refresh_tokens_user_id ON refresh_tokens(user_id);
CREATE INDEX idx_refresh_tokens_expires_at ON refresh_tokens(expires_at);
CREATE INDEX idx_refresh_tokens_token_hash ON refresh_tokens(token_hash);

-- Document categories
CREATE INDEX idx_document_categories_slug ON document_categories(slug);
CREATE INDEX idx_document_categories_parent_id ON document_categories(parent_id);

-- Task categories
CREATE INDEX idx_task_categories_slug ON task_categories(slug);

-- Expense categories
CREATE INDEX idx_expense_categories_household_id ON expense_categories(household_id);
CREATE INDEX idx_expense_categories_slug ON expense_categories(household_id, slug);

-- Documents (CRITICAL for query performance)
CREATE INDEX idx_documents_household_id ON documents(household_id);
CREATE INDEX idx_documents_uploaded_by ON documents(uploaded_by);
CREATE INDEX idx_documents_category_id ON documents(category_id);
CREATE INDEX idx_documents_uploaded_at ON documents(uploaded_at DESC);
CREATE INDEX idx_documents_document_date ON documents(document_date DESC);
CREATE INDEX idx_documents_classification_status ON documents(classification_status);
CREATE INDEX idx_documents_is_deleted ON documents(is_deleted) WHERE is_deleted = FALSE;
CREATE INDEX idx_documents_tags ON documents USING GIN(tags);  -- For array searches
CREATE INDEX idx_documents_household_active ON documents(household_id, is_deleted, uploaded_at DESC)
    WHERE is_deleted = FALSE;  -- Composite for common query

-- Document embeddings (for vector search)
CREATE INDEX idx_document_embeddings_document_id ON document_embeddings(document_id);
CREATE INDEX idx_document_embeddings_embedding ON document_embeddings USING ivfflat (embedding vector_cosine_ops)
    WITH (lists = 100);  -- Adjust lists based on data volume

-- Tasks (CRITICAL for query performance)
CREATE INDEX idx_tasks_household_id ON tasks(household_id);
CREATE INDEX idx_tasks_created_by ON tasks(created_by);
CREATE INDEX idx_tasks_assigned_to ON tasks(assigned_to);
CREATE INDEX idx_tasks_category_id ON tasks(category_id);
CREATE INDEX idx_tasks_status ON tasks(status);
CREATE INDEX idx_tasks_priority ON tasks(priority);
CREATE INDEX idx_tasks_due_date ON tasks(due_date);
CREATE INDEX idx_tasks_is_deleted ON tasks(is_deleted) WHERE is_deleted = FALSE;
CREATE INDEX idx_tasks_household_active ON tasks(household_id, is_deleted, status, due_date)
    WHERE is_deleted = FALSE;  -- Composite for common query
CREATE INDEX idx_tasks_tags ON tasks USING GIN(tags);

-- Task comments
CREATE INDEX idx_task_comments_task_id ON task_comments(task_id);
CREATE INDEX idx_task_comments_user_id ON task_comments(user_id);

-- Expenses (CRITICAL for query performance)
CREATE INDEX idx_expenses_household_id ON expenses(household_id);
CREATE INDEX idx_expenses_created_by ON expenses(created_by);
CREATE INDEX idx_expenses_category_id ON expenses(category_id);
CREATE INDEX idx_expenses_expense_date ON expenses(expense_date DESC);
CREATE INDEX idx_expenses_receipt_document_id ON expenses(receipt_document_id);
CREATE INDEX idx_expenses_is_deleted ON expenses(is_deleted) WHERE is_deleted = FALSE;
CREATE INDEX idx_expenses_household_date ON expenses(household_id, is_deleted, expense_date DESC)
    WHERE is_deleted = FALSE;  -- Composite for common query
CREATE INDEX idx_expenses_tags ON expenses USING GIN(tags);

-- Income
CREATE INDEX idx_income_household_id ON income(household_id);
CREATE INDEX idx_income_created_by ON income(created_by);
CREATE INDEX idx_income_income_date ON income(income_date DESC);
CREATE INDEX idx_income_is_deleted ON income(is_deleted) WHERE is_deleted = FALSE;

-- Budgets
CREATE INDEX idx_budgets_household_id ON budgets(household_id);
CREATE INDEX idx_budgets_category_id ON budgets(category_id);
CREATE INDEX idx_budgets_dates ON budgets(start_date, end_date);

-- Activity log
CREATE INDEX idx_activity_log_user_id ON activity_log(user_id);
CREATE INDEX idx_activity_log_household_id ON activity_log(household_id);
CREATE INDEX idx_activity_log_created_at ON activity_log(created_at DESC);
CREATE INDEX idx_activity_log_action ON activity_log(action);

-- ============================================================================
-- TRIGGERS FOR UPDATED_AT
-- ============================================================================

-- Function to automatically update updated_at timestamp
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

-- Apply trigger to all tables with updated_at
CREATE TRIGGER update_users_updated_at BEFORE UPDATE ON users
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_households_updated_at BEFORE UPDATE ON households
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_documents_updated_at BEFORE UPDATE ON documents
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_tasks_updated_at BEFORE UPDATE ON tasks
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_task_comments_updated_at BEFORE UPDATE ON task_comments
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_expenses_updated_at BEFORE UPDATE ON expenses
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_income_updated_at BEFORE UPDATE ON income
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_budgets_updated_at BEFORE UPDATE ON budgets
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

-- ============================================================================
-- SEED DATA: DEFAULT CATEGORIES
-- ============================================================================

-- Document categories
INSERT INTO document_categories (name, slug, description, color, icon, sort_order) VALUES
    ('Financial', 'financial', 'Financial documents', '#10B981', 'currency-dollar', 1),
    ('Medical', 'medical', 'Medical and health documents', '#EF4444', 'heart', 2),
    ('Personal', 'personal', 'Personal identification documents', '#8B5CF6', 'identification', 3),
    ('Home', 'home', 'Home and property documents', '#F59E0B', 'home', 4),
    ('Other', 'other', 'Miscellaneous documents', '#6B7280', 'document', 5);

-- Financial sub-categories
INSERT INTO document_categories (name, slug, parent_id, description, color, icon, sort_order)
SELECT 'Receipt', 'receipt', id, 'Purchase receipts', '#10B981', 'receipt-tax', 1
FROM document_categories WHERE slug = 'financial'
UNION ALL
SELECT 'Invoice', 'invoice', id, 'Invoices and bills', '#10B981', 'document-text', 2
FROM document_categories WHERE slug = 'financial'
UNION ALL
SELECT 'Bank Statement', 'bank-statement', id, 'Bank and credit card statements', '#10B981', 'credit-card', 3
FROM document_categories WHERE slug = 'financial'
UNION ALL
SELECT 'Tax Document', 'tax-document', id, 'Tax-related documents', '#10B981', 'document-report', 4
FROM document_categories WHERE slug = 'financial';

-- Task categories
INSERT INTO task_categories (name, slug, description, color, icon, sort_order) VALUES
    ('Household', 'household', 'General household tasks', '#3B82F6', 'home', 1),
    ('Shopping', 'shopping', 'Shopping and errands', '#10B981', 'shopping-cart', 2),
    ('Bills & Payments', 'bills-payments', 'Bill payments and financial tasks', '#F59E0B', 'currency-dollar', 3),
    ('Health & Medical', 'health-medical', 'Health appointments and medical tasks', '#EF4444', 'heart', 4),
    ('Maintenance', 'maintenance', 'Home and vehicle maintenance', '#8B5CF6', 'wrench', 5),
    ('Kids & Education', 'kids-education', 'Children and education tasks', '#EC4899', 'academic-cap', 6),
    ('Personal', 'personal', 'Personal tasks and errands', '#6B7280', 'user', 7);

-- Expense categories (global defaults)
INSERT INTO expense_categories (household_id, name, slug, description, color, icon, sort_order) VALUES
    (NULL, 'Groceries', 'groceries', 'Food and groceries', '#10B981', 'shopping-cart', 1),
    (NULL, 'Dining Out', 'dining-out', 'Restaurants and takeout', '#F59E0B', 'utensils', 2),
    (NULL, 'Transportation', 'transportation', 'Gas, public transit, parking', '#3B82F6', 'truck', 3),
    (NULL, 'Utilities', 'utilities', 'Electric, water, gas, internet', '#8B5CF6', 'lightning-bolt', 4),
    (NULL, 'Healthcare', 'healthcare', 'Medical, dental, pharmacy', '#EF4444', 'heart', 5),
    (NULL, 'Entertainment', 'entertainment', 'Movies, events, subscriptions', '#EC4899', 'film', 6),
    (NULL, 'Shopping', 'shopping', 'Clothing, household items', '#F97316', 'shopping-bag', 7),
    (NULL, 'Housing', 'housing', 'Rent, mortgage, insurance', '#06B6D4', 'home', 8),
    (NULL, 'Education', 'education', 'School, courses, books', '#8B5CF6', 'academic-cap', 9),
    (NULL, 'Other', 'other', 'Miscellaneous expenses', '#6B7280', 'dots-horizontal', 10);

-- ============================================================================
-- VIEWS FOR COMMON QUERIES
-- ============================================================================

-- View: Active documents with category details
CREATE VIEW v_active_documents AS
SELECT
    d.id,
    d.household_id,
    d.uploaded_by,
    d.filename,
    d.original_filename,
    d.file_url,
    d.file_size,
    d.title,
    d.description,
    d.document_date,
    d.uploaded_at,
    d.classification_status,
    d.confidence_score,
    dc.name AS category_name,
    dc.color AS category_color,
    dc.icon AS category_icon,
    u.full_name AS uploaded_by_name
FROM documents d
LEFT JOIN document_categories dc ON d.category_id = dc.id
LEFT JOIN users u ON d.uploaded_by = u.id
WHERE d.is_deleted = FALSE;

-- View: Active tasks with details
CREATE VIEW v_active_tasks AS
SELECT
    t.id,
    t.household_id,
    t.title,
    t.description,
    t.status,
    t.priority,
    t.due_date,
    t.due_time,
    t.created_at,
    t.completed_at,
    tc.name AS category_name,
    tc.color AS category_color,
    tc.icon AS category_icon,
    creator.full_name AS created_by_name,
    assignee.full_name AS assigned_to_name
FROM tasks t
LEFT JOIN task_categories tc ON t.category_id = tc.id
LEFT JOIN users creator ON t.created_by = creator.id
LEFT JOIN users assignee ON t.assigned_to = assignee.id
WHERE t.is_deleted = FALSE;

-- View: Monthly expense summary by category
CREATE VIEW v_monthly_expense_summary AS
SELECT
    e.household_id,
    ec.name AS category_name,
    DATE_TRUNC('month', e.expense_date) AS month,
    COUNT(*) AS transaction_count,
    SUM(e.amount) AS total_amount,
    AVG(e.amount) AS avg_amount,
    MIN(e.amount) AS min_amount,
    MAX(e.amount) AS max_amount
FROM expenses e
JOIN expense_categories ec ON e.category_id = ec.id
WHERE e.is_deleted = FALSE
GROUP BY e.household_id, ec.name, DATE_TRUNC('month', e.expense_date);

-- ============================================================================
-- COMMENTS FOR DOCUMENTATION
-- ============================================================================

COMMENT ON TABLE users IS 'Individual user accounts';
COMMENT ON TABLE households IS 'Family units that share data';
COMMENT ON TABLE household_members IS 'Users belonging to households';
COMMENT ON TABLE documents IS 'Uploaded documents with AI classification';
COMMENT ON TABLE document_embeddings IS 'Vector embeddings for semantic search';
COMMENT ON TABLE tasks IS 'Household tasks and to-dos';
COMMENT ON TABLE expenses IS 'Expense transactions';
COMMENT ON TABLE income IS 'Income transactions';
COMMENT ON TABLE budgets IS 'Monthly budget limits by category';

COMMENT ON COLUMN documents.confidence_score IS 'AI classification confidence (0-1)';
COMMENT ON COLUMN documents.extracted_data IS 'Metadata extracted by AI (amount, date, merchant, etc.)';
COMMENT ON COLUMN tasks.recurrence_pattern IS 'JSON pattern for recurring tasks';
COMMENT ON COLUMN expenses.receipt_document_id IS 'Link to receipt document';

-- ============================================================================
-- EXAMPLE QUERIES
-- ============================================================================

-- Get all documents for a household, filtered by category
-- SELECT * FROM v_active_documents
-- WHERE household_id = 'xxx' AND category_name = 'Receipt'
-- ORDER BY uploaded_at DESC;

-- Get tasks due this week
-- SELECT * FROM v_active_tasks
-- WHERE household_id = 'xxx'
--   AND due_date BETWEEN CURRENT_DATE AND CURRENT_DATE + INTERVAL '7 days'
--   AND status != 'completed'
-- ORDER BY due_date, priority;

-- Get spending by category for current month
-- SELECT category_name, total_amount
-- FROM v_monthly_expense_summary
-- WHERE household_id = 'xxx'
--   AND month = DATE_TRUNC('month', CURRENT_DATE)
-- ORDER BY total_amount DESC;

-- Semantic document search (after embedding generation)
-- SELECT d.*,
--        1 - (de.embedding <=> '[query_embedding]'::vector) AS similarity
-- FROM documents d
-- JOIN document_embeddings de ON d.id = de.document_id
-- WHERE d.household_id = 'xxx'
-- ORDER BY de.embedding <=> '[query_embedding]'::vector
-- LIMIT 10;

-- ============================================================================
-- END OF SCHEMA
-- ============================================================================
