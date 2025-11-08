/**
 * Mock data for testing
 *
 * Provides realistic mock data for API responses and component props
 */

export const mockUser = {
  id: '123e4567-e89b-12d3-a456-426614174000',
  email: 'test@example.com',
  full_name: 'Test User',
  role: 'admin',
  is_active: true,
  household_id: '223e4567-e89b-12d3-a456-426614174000',
  created_at: '2024-01-01T00:00:00Z',
  updated_at: '2024-01-01T00:00:00Z',
}

export const mockUser2 = {
  id: '133e4567-e89b-12d3-a456-426614174001',
  email: 'test2@example.com',
  full_name: 'Test User 2',
  role: 'member',
  is_active: true,
  household_id: '223e4567-e89b-12d3-a456-426614174000',
  created_at: '2024-01-01T00:00:00Z',
  updated_at: '2024-01-01T00:00:00Z',
}

export const mockAuthTokens = {
  access_token: 'mock-access-token',
  refresh_token: 'mock-refresh-token',
  token_type: 'bearer',
}

export const mockAuthResponse = {
  success: true,
  user: mockUser,
  data: mockAuthTokens,
}

export const mockHousehold = {
  id: '223e4567-e89b-12d3-a456-426614174000',
  name: 'Test Family',
  timezone: 'America/New_York',
  created_at: '2024-01-01T00:00:00Z',
  updated_at: '2024-01-01T00:00:00Z',
}

export const mockDocument = {
  id: '323e4567-e89b-12d3-a456-426614174000',
  title: 'Test Document',
  category: 'receipt',
  description: 'Test receipt document',
  file_path: 'documents/test.pdf',
  file_type: 'application/pdf',
  file_size: 102400,
  tags: ['grocery', 'food'],
  metadata: {
    merchant: 'Test Store',
    amount: 45.99,
    date: '2024-01-15',
  },
  user_id: mockUser.id,
  household_id: mockHousehold.id,
  created_at: '2024-01-15T10:30:00Z',
  updated_at: '2024-01-15T10:30:00Z',
  is_deleted: false,
}

export const mockDocuments = [
  mockDocument,
  {
    ...mockDocument,
    id: '333e4567-e89b-12d3-a456-426614174001',
    title: 'Electric Bill',
    category: 'bill',
    metadata: {
      merchant: 'Electric Company',
      amount: 125.50,
      due_date: '2024-02-01',
    },
  },
  {
    ...mockDocument,
    id: '343e4567-e89b-12d3-a456-426614174002',
    title: 'Medical Record',
    category: 'medical',
    metadata: {
      provider: 'Dr. Smith',
      date: '2024-01-10',
    },
  },
]

export const mockTask = {
  id: '423e4567-e89b-12d3-a456-426614174000',
  title: 'Test Task',
  description: 'This is a test task',
  priority: 'medium',
  status: 'todo',
  category: 'household',
  due_date: '2024-12-31T23:59:59Z',
  is_recurring: false,
  user_id: mockUser.id,
  household_id: mockHousehold.id,
  assigned_to: mockUser.id,
  created_at: '2024-01-01T00:00:00Z',
  updated_at: '2024-01-01T00:00:00Z',
  is_deleted: false,
}

export const mockTasks = [
  mockTask,
  {
    ...mockTask,
    id: '433e4567-e89b-12d3-a456-426614174001',
    title: 'Urgent Task',
    priority: 'urgent',
    status: 'in_progress',
  },
  {
    ...mockTask,
    id: '443e4567-e89b-12d3-a456-426614174002',
    title: 'Completed Task',
    status: 'completed',
  },
]

export const mockExpense = {
  id: '523e4567-e89b-12d3-a456-426614174000',
  amount: 125.50,
  category: 'groceries',
  merchant: 'Whole Foods',
  description: 'Weekly grocery shopping',
  date: '2024-01-15T10:30:00Z',
  payment_method: 'credit_card',
  is_recurring: false,
  user_id: mockUser.id,
  household_id: mockHousehold.id,
  document_id: mockDocument.id,
  created_at: '2024-01-15T10:30:00Z',
  updated_at: '2024-01-15T10:30:00Z',
  is_deleted: false,
}

export const mockExpenses = [
  mockExpense,
  {
    ...mockExpense,
    id: '533e4567-e89b-12d3-a456-426614174001',
    amount: 45.00,
    category: 'dining',
    merchant: 'Restaurant',
  },
  {
    ...mockExpense,
    id: '543e4567-e89b-12d3-a456-426614174002',
    amount: 85.00,
    category: 'utilities',
    merchant: 'Electric Company',
  },
]

export const mockBudget = {
  id: '623e4567-e89b-12d3-a456-426614174000',
  category: 'groceries',
  amount: 500.00,
  period: 'monthly',
  start_date: '2024-01-01T00:00:00Z',
  end_date: '2024-01-31T23:59:59Z',
  household_id: mockHousehold.id,
  created_at: '2024-01-01T00:00:00Z',
  updated_at: '2024-01-01T00:00:00Z',
}

export const mockCalendarEvent = {
  id: '723e4567-e89b-12d3-a456-426614174000',
  title: 'Doctor Appointment',
  description: 'Annual checkup',
  event_type: 'appointment',
  start_time: '2024-02-15T14:00:00Z',
  end_time: '2024-02-15T15:00:00Z',
  location: '123 Medical Center',
  is_all_day: false,
  is_recurring: false,
  user_id: mockUser.id,
  household_id: mockHousehold.id,
  created_at: '2024-01-01T00:00:00Z',
  updated_at: '2024-01-01T00:00:00Z',
  is_deleted: false,
}

export const mockPaginatedResponse = <T>(items: T[], total?: number) => ({
  items,
  total: total || items.length,
  page: 1,
  page_size: 10,
  pages: Math.ceil((total || items.length) / 10),
})

export const mockApiError = {
  detail: 'An error occurred',
  status_code: 400,
}

export const mockValidationError = {
  detail: [
    {
      loc: ['body', 'email'],
      msg: 'Invalid email format',
      type: 'value_error.email',
    },
  ],
  status_code: 422,
}
