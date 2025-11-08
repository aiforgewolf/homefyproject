// User and Authentication Types
export interface User {
  id: string;
  email: string;
  name: string;
  household_id: string;
  created_at: string;
  updated_at: string;
}

export interface AuthResponse {
  user: User;
  access_token: string;
  refresh_token: string;
}

export interface LoginCredentials {
  email: string;
  password: string;
}

export interface RegisterData {
  email: string;
  password: string;
  name: string;
  household_name: string;
}

// Document Types
export interface Document {
  id: string;
  household_id: string;
  filename: string;
  file_url: string;
  file_type: string;
  file_size: number;
  title?: string;
  description?: string;
  category_id?: string;
  category?: DocumentCategory;
  classification_status: 'processing' | 'ready' | 'failed' | 'needs_review';
  classification_confidence?: number;
  metadata?: Record<string, any>;
  uploaded_by: string;
  uploaded_at: string;
  updated_at: string;
}

export interface DocumentCategory {
  id: string;
  name: string;
  slug: string;
  description?: string;
  icon?: string;
}

export interface DocumentUploadProgress {
  file: File;
  progress: number;
  status: 'uploading' | 'processing' | 'complete' | 'error';
  document_id?: string;
  error?: string;
}

// Task Types
export interface Task {
  id: string;
  household_id: string;
  title: string;
  description?: string;
  status: 'pending' | 'in_progress' | 'completed';
  priority: 'low' | 'medium' | 'high';
  due_date?: string;
  assigned_to?: string;
  assigned_user?: User;
  category_id?: string;
  category?: TaskCategory;
  created_by: string;
  created_at: string;
  updated_at: string;
  completed_at?: string;
}

export interface TaskCategory {
  id: string;
  name: string;
  slug: string;
  color: string;
}

export interface CreateTaskInput {
  title: string;
  description?: string;
  priority: 'low' | 'medium' | 'high';
  due_date?: string;
  assigned_to?: string;
  category_id?: string;
}

// Finance Types
export interface Expense {
  id: string;
  household_id: string;
  amount: number;
  description?: string;
  category_id: string;
  category?: ExpenseCategory;
  expense_date: string;
  merchant?: string;
  document_id?: string;
  document?: Document;
  created_by: string;
  created_at: string;
  updated_at: string;
}

export interface Income {
  id: string;
  household_id: string;
  amount: number;
  source: string;
  description?: string;
  income_date: string;
  created_by: string;
  created_at: string;
  updated_at: string;
}

export interface ExpenseCategory {
  id: string;
  name: string;
  slug: string;
  icon?: string;
  color: string;
}

export interface Budget {
  id: string;
  household_id: string;
  category_id: string;
  category?: ExpenseCategory;
  amount: number;
  month: string; // YYYY-MM
  created_at: string;
  updated_at: string;
}

export interface MonthlySummary {
  month: string;
  total_income: number;
  total_expenses: number;
  balance: number;
  expenses_by_category: Array<{
    category: ExpenseCategory;
    total: number;
    budget?: number;
    percentage?: number;
  }>;
}

// Household Types
export interface Household {
  id: string;
  name: string;
  created_at: string;
  updated_at: string;
}

export interface HouseholdMember {
  id: string;
  household_id: string;
  user_id: string;
  user?: User;
  role: 'owner' | 'admin' | 'member';
  joined_at: string;
}

// Pagination Types
export interface PaginationMeta {
  total: number;
  page: number;
  per_page: number;
  total_pages: number;
  has_next: boolean;
  has_prev: boolean;
}

export interface PaginatedResponse<T> {
  success: boolean;
  data: T[];
  pagination: PaginationMeta;
}

// API Response Types
export interface ApiResponse<T> {
  success: boolean;
  data: T;
}

export interface ApiError {
  success: false;
  error: {
    code: string;
    message: string;
    details?: Array<{
      field: string;
      message: string;
      code: string;
    }>;
    request_id?: string;
    timestamp?: string;
  };
}

// Filter and Query Types
export interface DocumentFilters {
  category?: string;
  status?: string;
  start_date?: string;
  end_date?: string;
  q?: string;
}

export interface TaskFilters {
  status?: 'pending' | 'in_progress' | 'completed';
  priority?: 'low' | 'medium' | 'high';
  assigned_to?: string;
  category?: string;
  due_before?: string;
  due_after?: string;
}

export interface ExpenseFilters {
  category?: string;
  date_from?: string;
  date_to?: string;
  min_amount?: number;
  max_amount?: number;
}
