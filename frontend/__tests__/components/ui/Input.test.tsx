/**
 * Input Component Tests
 *
 * Tests for the Input UI component including:
 * - Text input
 * - Validation errors
 * - Disabled state
 * - Various input types
 */

import React from 'react'
import { render, screen, userEvent } from '../../setup/test-utils'

// TODO: Replace with actual Input component import when available
const Input = ({
  label,
  error,
  disabled = false,
  type = 'text',
  value,
  onChange,
  ...props
}: any) => (
  <div>
    {label && <label htmlFor={props.id}>{label}</label>}
    <input
      type={type}
      value={value}
      onChange={onChange}
      disabled={disabled}
      aria-invalid={!!error}
      {...props}
    />
    {error && <span role="alert">{error}</span>}
  </div>
)

describe('Input Component', () => {
  it('renders with label', () => {
    render(<Input label="Email" id="email" />)
    expect(screen.getByLabelText('Email')).toBeInTheDocument()
  })

  it('accepts user input', async () => {
    const handleChange = jest.fn()
    render(<Input label="Email" id="email" onChange={handleChange} />)

    const input = screen.getByLabelText('Email')
    await userEvent.type(input, 'test@example.com')

    expect(handleChange).toHaveBeenCalled()
  })

  it('displays validation error', () => {
    render(<Input label="Email" id="email" error="Invalid email format" />)

    expect(screen.getByText('Invalid email format')).toBeInTheDocument()
    expect(screen.getByLabelText('Email')).toHaveAttribute('aria-invalid', 'true')
  })

  it('can be disabled', () => {
    render(<Input label="Email" id="email" disabled />)
    expect(screen.getByLabelText('Email')).toBeDisabled()
  })

  it('supports different input types', () => {
    const { rerender } = render(<Input label="Field" id="field" type="text" />)
    expect(screen.getByLabelText('Field')).toHaveAttribute('type', 'text')

    rerender(<Input label="Field" id="field" type="password" />)
    expect(screen.getByLabelText('Field')).toHaveAttribute('type', 'password')

    rerender(<Input label="Field" id="field" type="email" />)
    expect(screen.getByLabelText('Field')).toHaveAttribute('type', 'email')
  })

  it('handles controlled input', async () => {
    let value = ''
    const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
      value = e.target.value
    }

    const { rerender } = render(
      <Input label="Name" id="name" value={value} onChange={handleChange} />
    )

    const input = screen.getByLabelText('Name')
    await userEvent.type(input, 'John')

    rerender(<Input label="Name" id="name" value="John" onChange={handleChange} />)
    expect(input).toHaveValue('John')
  })
})
