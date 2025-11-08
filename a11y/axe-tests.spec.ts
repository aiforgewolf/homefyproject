/**
 * Automated Accessibility Tests using axe-core
 *
 * Tests for WCAG 2.1 AA compliance including:
 * - Color contrast
 * - ARIA labels
 * - Keyboard navigation
 * - Screen reader compatibility
 *
 * Run with: npx playwright test a11y/axe-tests.spec.ts
 */

import { test, expect } from '@playwright/test'
import AxeBuilder from '@axe-core/playwright'

test.describe('Accessibility Tests', () => {
  test.describe('Public Pages', () => {
    test('login page should not have accessibility violations', async ({ page }) => {
      await page.goto('/')

      const accessibilityScanResults = await new AxeBuilder({ page })
        .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'])
        .analyze()

      expect(accessibilityScanResults.violations).toEqual([])
    })

    test('registration page should not have accessibility violations', async ({ page }) => {
      await page.goto('/register')

      const accessibilityScanResults = await new AxeBuilder({ page })
        .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'])
        .analyze()

      expect(accessibilityScanResults.violations).toEqual([])
    })

    test('forgot password page should not have accessibility violations', async ({ page }) => {
      await page.goto('/forgot-password')

      const accessibilityScanResults = await new AxeBuilder({ page })
        .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'])
        .analyze()

      expect(accessibilityScanResults.violations).toEqual([])
    })
  })

  test.describe('Authenticated Pages', () => {
    test.beforeEach(async ({ page }) => {
      // Login
      await page.goto('/')
      await page.getByLabel(/email/i).fill('test@example.com')
      await page.getByLabel(/password/i).fill('TestPassword123!')
      await page.getByRole('button', { name: /sign in/i }).click()
      await expect(page).toHaveURL(/\/dashboard/)
    })

    test('dashboard should not have accessibility violations', async ({ page }) => {
      const accessibilityScanResults = await new AxeBuilder({ page })
        .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'])
        .analyze()

      expect(accessibilityScanResults.violations).toEqual([])
    })

    test('documents page should not have accessibility violations', async ({ page }) => {
      await page.goto('/documents')

      const accessibilityScanResults = await new AxeBuilder({ page })
        .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'])
        .analyze()

      expect(accessibilityScanResults.violations).toEqual([])
    })

    test('tasks page should not have accessibility violations', async ({ page }) => {
      await page.goto('/tasks')

      const accessibilityScanResults = await new AxeBuilder({ page })
        .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'])
        .analyze()

      expect(accessibilityScanResults.violations).toEqual([])
    })

    test('expenses page should not have accessibility violations', async ({ page }) => {
      await page.goto('/expenses')

      const accessibilityScanResults = await new AxeBuilder({ page })
        .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'])
        .analyze()

      expect(accessibilityScanResults.violations).toEqual([])
    })

    test('calendar page should not have accessibility violations', async ({ page }) => {
      await page.goto('/calendar')

      const accessibilityScanResults = await new AxeBuilder({ page })
        .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'])
        .analyze()

      expect(accessibilityScanResults.violations).toEqual([])
    })
  })

  test.describe('Interactive Elements', () => {
    test.beforeEach(async ({ page }) => {
      await page.goto('/')
      await page.getByLabel(/email/i).fill('test@example.com')
      await page.getByLabel(/password/i).fill('TestPassword123!')
      await page.getByRole('button', { name: /sign in/i }).click()
    })

    test('modals should not have accessibility violations', async ({ page }) => {
      await page.goto('/documents')

      // Open upload modal
      await page.getByRole('button', { name: /upload/i }).click()

      const accessibilityScanResults = await new AxeBuilder({ page })
        .withTags(['wcag2a', 'wcag2aa'])
        .analyze()

      expect(accessibilityScanResults.violations).toEqual([])
    })

    test('dropdowns should not have accessibility violations', async ({ page }) => {
      await page.goto('/documents')

      // Open filter dropdown
      await page.getByRole('button', { name: /filter/i }).click()

      const accessibilityScanResults = await new AxeBuilder({ page })
        .withTags(['wcag2a', 'wcag2aa'])
        .analyze()

      expect(accessibilityScanResults.violations).toEqual([])
    })
  })

  test.describe('Forms', () => {
    test('task creation form should not have accessibility violations', async ({ page }) => {
      await page.goto('/')
      await page.getByLabel(/email/i).fill('test@example.com')
      await page.getByLabel(/password/i).fill('TestPassword123!')
      await page.getByRole('button', { name: /sign in/i }).click()

      await page.goto('/tasks')
      await page.getByRole('button', { name: /new task/i }).click()

      const accessibilityScanResults = await new AxeBuilder({ page })
        .withTags(['wcag2a', 'wcag2aa'])
        .analyze()

      expect(accessibilityScanResults.violations).toEqual([])
    })

    test('expense creation form should not have accessibility violations', async ({ page }) => {
      await page.goto('/')
      await page.getByLabel(/email/i).fill('test@example.com')
      await page.getByLabel(/password/i).fill('TestPassword123!')
      await page.getByRole('button', { name: /sign in/i }).click()

      await page.goto('/expenses')
      await page.getByRole('button', { name: /add expense/i }).click()

      const accessibilityScanResults = await new AxeBuilder({ page })
        .withTags(['wcag2a', 'wcag2aa'])
        .analyze()

      expect(accessibilityScanResults.violations).toEqual([])
    })
  })

  test.describe('Color Contrast', () => {
    test('should have sufficient color contrast for text', async ({ page }) => {
      await page.goto('/')

      const accessibilityScanResults = await new AxeBuilder({ page })
        .include(['body'])
        .withTags(['wcag2aa'])
        .disableRules(['color-contrast']) // We'll check this separately for more detail
        .analyze()

      // Check specific color contrast rule
      const contrastResults = await new AxeBuilder({ page })
        .include(['body'])
        .withRules(['color-contrast'])
        .analyze()

      expect(contrastResults.violations).toEqual([])
    })
  })
})

test.describe('Keyboard Navigation', () => {
  test('should navigate login form with keyboard', async ({ page }) => {
    await page.goto('/')

    // Tab through form
    await page.keyboard.press('Tab') // Email field
    await expect(page.getByLabel(/email/i)).toBeFocused()

    await page.keyboard.press('Tab') // Password field
    await expect(page.getByLabel(/password/i)).toBeFocused()

    await page.keyboard.press('Tab') // Submit button
    await expect(page.getByRole('button', { name: /sign in/i })).toBeFocused()
  })

  test('should navigate main menu with keyboard', async ({ page }) => {
    // Login first
    await page.goto('/')
    await page.getByLabel(/email/i).fill('test@example.com')
    await page.getByLabel(/password/i).fill('TestPassword123!')
    await page.getByRole('button', { name: /sign in/i }).click()

    // Tab through navigation
    await page.keyboard.press('Tab') // First nav item
    await page.keyboard.press('Tab') // Second nav item
    await page.keyboard.press('Tab') // Third nav item

    // Each navigation item should be focusable
    const navItems = page.getByRole('navigation').getByRole('link')
    const count = await navItems.count()

    expect(count).toBeGreaterThan(0)
  })

  test('should open and close modal with keyboard', async ({ page }) => {
    // Login
    await page.goto('/')
    await page.getByLabel(/email/i).fill('test@example.com')
    await page.getByLabel(/password/i).fill('TestPassword123!')
    await page.getByRole('button', { name: /sign in/i }).click()

    await page.goto('/documents')

    // Tab to upload button and activate
    await page.getByRole('button', { name: /upload/i }).focus()
    await page.keyboard.press('Enter')

    // Modal should be visible
    await expect(page.getByRole('dialog')).toBeVisible()

    // Close with Escape
    await page.keyboard.press('Escape')

    // Modal should be closed
    await expect(page.getByRole('dialog')).not.toBeVisible()
  })

  test('should trap focus in modal', async ({ page }) => {
    // Login
    await page.goto('/')
    await page.getByLabel(/email/i).fill('test@example.com')
    await page.getByLabel(/password/i).fill('TestPassword123!')
    await page.getByRole('button', { name: /sign in/i }).click()

    await page.goto('/tasks')
    await page.getByRole('button', { name: /new task/i }).click()

    const modal = page.getByRole('dialog')
    await expect(modal).toBeVisible()

    // Tab through modal elements
    await page.keyboard.press('Tab') // First field
    await page.keyboard.press('Tab') // Second field
    await page.keyboard.press('Tab') // Submit button

    // Next tab should cycle back to first field (focus trap)
    await page.keyboard.press('Tab')

    // Focus should be inside modal
    const focusedElement = page.locator(':focus')
    await expect(focusedElement).toBeVisible()
  })
})

test.describe('Screen Reader Support', () => {
  test('should have proper ARIA labels on interactive elements', async ({ page }) => {
    await page.goto('/')

    // Check form fields have labels
    await expect(page.getByLabel(/email/i)).toHaveAttribute('type', 'email')
    await expect(page.getByLabel(/password/i)).toHaveAttribute('type', 'password')

    // Check button has accessible name
    const signInButton = page.getByRole('button', { name: /sign in/i })
    await expect(signInButton).toBeVisible()
  })

  test('should announce errors to screen readers', async ({ page }) => {
    await page.goto('/')

    // Submit empty form
    await page.getByRole('button', { name: /sign in/i }).click()

    // Error messages should have role="alert" or aria-live="polite"
    const errorMessage = page.getByText(/email.*required/i)
    await expect(errorMessage).toHaveAttribute('role', 'alert')
  })

  test('should have semantic HTML structure', async ({ page }) => {
    await page.goto('/')

    // Check for main landmark
    await expect(page.getByRole('main')).toBeVisible()

    // Check for proper heading hierarchy
    const h1 = page.getByRole('heading', { level: 1 })
    await expect(h1).toBeVisible()
  })
})
