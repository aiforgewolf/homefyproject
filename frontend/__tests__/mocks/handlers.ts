/**
 * Mock Service Worker (MSW) handlers
 *
 * Defines mock API endpoints for testing
 */

import { rest } from 'msw'
import {
  mockAuthResponse,
  mockUser,
  mockDocuments,
  mockDocument,
  mockTasks,
  mockTask,
  mockExpenses,
  mockExpense,
  mockPaginatedResponse,
  mockApiError,
} from './data'

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api/v1'

export const handlers = [
  // Auth endpoints
  rest.post(`${API_BASE_URL}/auth/register`, (req, res, ctx) => {
    return res(ctx.status(201), ctx.json(mockAuthResponse))
  }),

  rest.post(`${API_BASE_URL}/auth/login`, (req, res, ctx) => {
    return res(ctx.status(200), ctx.json(mockAuthResponse))
  }),

  rest.post(`${API_BASE_URL}/auth/refresh`, (req, res, ctx) => {
    return res(
      ctx.status(200),
      ctx.json({
        access_token: 'new-access-token',
        refresh_token: 'new-refresh-token',
        token_type: 'bearer',
      })
    )
  }),

  rest.post(`${API_BASE_URL}/auth/logout`, (req, res, ctx) => {
    return res(
      ctx.status(200),
      ctx.json({ success: true, message: 'Successfully logged out' })
    )
  }),

  rest.get(`${API_BASE_URL}/auth/me`, (req, res, ctx) => {
    const authHeader = req.headers.get('Authorization')

    if (!authHeader || !authHeader.startsWith('Bearer ')) {
      return res(
        ctx.status(401),
        ctx.json({ detail: 'Not authenticated' })
      )
    }

    return res(ctx.status(200), ctx.json(mockUser))
  }),

  // Document endpoints
  rest.get(`${API_BASE_URL}/documents`, (req, res, ctx) => {
    return res(
      ctx.status(200),
      ctx.json(mockPaginatedResponse(mockDocuments))
    )
  }),

  rest.get(`${API_BASE_URL}/documents/:id`, (req, res, ctx) => {
    const { id } = req.params
    const document = mockDocuments.find(d => d.id === id)

    if (!document) {
      return res(
        ctx.status(404),
        ctx.json({ detail: 'Document not found' })
      )
    }

    return res(ctx.status(200), ctx.json(document))
  }),

  rest.post(`${API_BASE_URL}/documents`, (req, res, ctx) => {
    return res(ctx.status(201), ctx.json(mockDocument))
  }),

  rest.put(`${API_BASE_URL}/documents/:id`, (req, res, ctx) => {
    return res(ctx.status(200), ctx.json(mockDocument))
  }),

  rest.delete(`${API_BASE_URL}/documents/:id`, (req, res, ctx) => {
    return res(
      ctx.status(200),
      ctx.json({ success: true, message: 'Document deleted' })
    )
  }),

  // Task endpoints
  rest.get(`${API_BASE_URL}/tasks`, (req, res, ctx) => {
    return res(
      ctx.status(200),
      ctx.json(mockPaginatedResponse(mockTasks))
    )
  }),

  rest.get(`${API_BASE_URL}/tasks/:id`, (req, res, ctx) => {
    const { id } = req.params
    const task = mockTasks.find(t => t.id === id)

    if (!task) {
      return res(
        ctx.status(404),
        ctx.json({ detail: 'Task not found' })
      )
    }

    return res(ctx.status(200), ctx.json(task))
  }),

  rest.post(`${API_BASE_URL}/tasks`, (req, res, ctx) => {
    return res(ctx.status(201), ctx.json(mockTask))
  }),

  rest.put(`${API_BASE_URL}/tasks/:id`, (req, res, ctx) => {
    return res(ctx.status(200), ctx.json(mockTask))
  }),

  rest.delete(`${API_BASE_URL}/tasks/:id`, (req, res, ctx) => {
    return res(
      ctx.status(200),
      ctx.json({ success: true, message: 'Task deleted' })
    )
  }),

  // Expense endpoints
  rest.get(`${API_BASE_URL}/expenses`, (req, res, ctx) => {
    return res(
      ctx.status(200),
      ctx.json(mockPaginatedResponse(mockExpenses))
    )
  }),

  rest.get(`${API_BASE_URL}/expenses/:id`, (req, res, ctx) => {
    const { id } = req.params
    const expense = mockExpenses.find(e => e.id === id)

    if (!expense) {
      return res(
        ctx.status(404),
        ctx.json({ detail: 'Expense not found' })
      )
    }

    return res(ctx.status(200), ctx.json(expense))
  }),

  rest.post(`${API_BASE_URL}/expenses`, (req, res, ctx) => {
    return res(ctx.status(201), ctx.json(mockExpense))
  }),

  rest.put(`${API_BASE_URL}/expenses/:id`, (req, res, ctx) => {
    return res(ctx.status(200), ctx.json(mockExpense))
  }),

  rest.delete(`${API_BASE_URL}/expenses/:id`, (req, res, ctx) => {
    return res(
      ctx.status(200),
      ctx.json({ success: true, message: 'Expense deleted' })
    )
  }),
]

// Error handlers for testing error scenarios
export const errorHandlers = [
  rest.post(`${API_BASE_URL}/auth/login`, (req, res, ctx) => {
    return res(
      ctx.status(401),
      ctx.json({ detail: 'Incorrect email or password' })
    )
  }),

  rest.get(`${API_BASE_URL}/documents`, (req, res, ctx) => {
    return res(
      ctx.status(500),
      ctx.json({ detail: 'Internal server error' })
    )
  }),
]
