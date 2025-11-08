/**
 * Button Component Tests
 *
 * Tests for the Button UI component including:
 * - Rendering variants
 * - Click handling
 * - Disabled state
 * - Loading state
 */

import React from 'react'
import { render, screen, userEvent } from '../../setup/test-utils'

// TODO: Replace with actual Button component import when available
const Button = ({
  children,
  onClick,
  disabled = false,
  loading = false,
  variant = 'primary',
  ...props
}: any) => (
  <button
    onClick={onClick}
    disabled={disabled || loading}
    data-variant={variant}
    {...props}
  >
    {loading ? 'Loading...' : children}
  </button>
)

describe('Button Component', () => {
  it('renders with text', () => {
    render(<Button>Click me</Button>)
    expect(screen.getByText('Click me')).toBeInTheDocument()
  })

  it('handles click events', async () => {
    const handleClick = jest.fn()
    render(<Button onClick={handleClick}>Click me</Button>)

    const button = screen.getByText('Click me')
    await userEvent.click(button)

    expect(handleClick).toHaveBeenCalledTimes(1)
  })

  it('does not trigger click when disabled', async () => {
    const handleClick = jest.fn()
    render(<Button onClick={handleClick} disabled>Click me</Button>)

    const button = screen.getByText('Click me')
    await userEvent.click(button)

    expect(handleClick).not.toHaveBeenCalled()
  })

  it('shows loading state', () => {
    render(<Button loading>Submit</Button>)
    expect(screen.getByText('Loading...')).toBeInTheDocument()
    expect(screen.queryByText('Submit')).not.toBeInTheDocument()
  })

  it('does not trigger click when loading', async () => {
    const handleClick = jest.fn()
    render(<Button onClick={handleClick} loading>Submit</Button>)

    const button = screen.getByText('Loading...')
    await userEvent.click(button)

    expect(handleClick).not.toHaveBeenCalled()
  })

  it('renders different variants', () => {
    const { rerender } = render(<Button variant="primary">Primary</Button>)
    expect(screen.getByText('Primary')).toHaveAttribute('data-variant', 'primary')

    rerender(<Button variant="secondary">Secondary</Button>)
    expect(screen.getByText('Secondary')).toHaveAttribute('data-variant', 'secondary')

    rerender(<Button variant="danger">Danger</Button>)
    expect(screen.getByText('Danger')).toHaveAttribute('data-variant', 'danger')
  })

  it('accepts additional props', () => {
    render(<Button data-testid="custom-button">Test</Button>)
    expect(screen.getByTestId('custom-button')).toBeInTheDocument()
  })
})
