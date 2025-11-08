/**
 * LoginForm Component Tests
 *
 * Tests for the LoginForm component including:
 * - Form rendering
 * - Form submission
 * - Validation
 * - Error handling
 */

import React from 'react'
import { render, screen, userEvent, waitFor } from '../../setup/test-utils'

// TODO: Replace with actual LoginForm component import when available
const LoginForm = ({ onSubmit, error }: any) => {
  const [email, setEmail] = React.useState('')
  const [password, setPassword] = React.useState('')
  const [errors, setErrors] = React.useState<any>({})

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault()

    const newErrors: any = {}
    if (!email) newErrors.email = 'Email is required'
    if (!password) newErrors.password = 'Password is required'

    if (Object.keys(newErrors).length > 0) {
      setErrors(newErrors)
      return
    }

    onSubmit({ email, password })
  }

  return (
    <form onSubmit={handleSubmit}>
      <div>
        <label htmlFor="email">Email</label>
        <input
          id="email"
          type="email"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
          aria-invalid={!!errors.email}
        />
        {errors.email && <span role="alert">{errors.email}</span>}
      </div>

      <div>
        <label htmlFor="password">Password</label>
        <input
          id="password"
          type="password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
          aria-invalid={!!errors.password}
        />
        {errors.password && <span role="alert">{errors.password}</span>}
      </div>

      {error && <div role="alert">{error}</div>}

      <button type="submit">Sign In</button>
    </form>
  )
}

describe('LoginForm Component', () => {
  it('renders login form fields', () => {
    render(<LoginForm onSubmit={jest.fn()} />)

    expect(screen.getByLabelText('Email')).toBeInTheDocument()
    expect(screen.getByLabelText('Password')).toBeInTheDocument()
    expect(screen.getByRole('button', { name: /sign in/i })).toBeInTheDocument()
  })

  it('submits form with valid credentials', async () => {
    const handleSubmit = jest.fn()
    render(<LoginForm onSubmit={handleSubmit} />)

    const emailInput = screen.getByLabelText('Email')
    const passwordInput = screen.getByLabelText('Password')
    const submitButton = screen.getByRole('button', { name: /sign in/i })

    await userEvent.type(emailInput, 'test@example.com')
    await userEvent.type(passwordInput, 'password123')
    await userEvent.click(submitButton)

    await waitFor(() => {
      expect(handleSubmit).toHaveBeenCalledWith({
        email: 'test@example.com',
        password: 'password123',
      })
    })
  })

  it('shows validation errors for empty fields', async () => {
    render(<LoginForm onSubmit={jest.fn()} />)

    const submitButton = screen.getByRole('button', { name: /sign in/i })
    await userEvent.click(submitButton)

    await waitFor(() => {
      expect(screen.getByText('Email is required')).toBeInTheDocument()
      expect(screen.getByText('Password is required')).toBeInTheDocument()
    })
  })

  it('displays server error message', () => {
    render(<LoginForm onSubmit={jest.fn()} error="Invalid credentials" />)
    expect(screen.getByText('Invalid credentials')).toBeInTheDocument()
  })

  it('clears validation errors when user types', async () => {
    render(<LoginForm onSubmit={jest.fn()} />)

    // Trigger validation errors
    const submitButton = screen.getByRole('button', { name: /sign in/i })
    await userEvent.click(submitButton)

    await waitFor(() => {
      expect(screen.getByText('Email is required')).toBeInTheDocument()
    })

    // Type in email field
    const emailInput = screen.getByLabelText('Email')
    await userEvent.type(emailInput, 'test@example.com')

    // Error should be cleared when form is resubmitted with value
    await userEvent.click(submitButton)

    await waitFor(() => {
      expect(screen.queryByText('Email is required')).not.toBeInTheDocument()
    })
  })

  it('has accessible form fields', () => {
    render(<LoginForm onSubmit={jest.fn()} />)

    const emailInput = screen.getByLabelText('Email')
    const passwordInput = screen.getByLabelText('Password')

    expect(emailInput).toHaveAttribute('type', 'email')
    expect(passwordInput).toHaveAttribute('type', 'password')
  })
})
