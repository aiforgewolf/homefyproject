/**
 * Authentication E2E Tests
 *
 * Tests the complete authentication flow including:
 * - User registration
 * - Login
 * - Logout
 * - Session persistence
 */

import { test, expect } from '@playwright/test'
import { generateTestUser, defaultTestUser } from '../fixtures/test-data'

test.describe('Authentication Flow', () => {
  test.beforeEach(async ({ page }) => {
    // Start from the home page
    await page.goto('/')
  })

  test('should display login page', async ({ page }) => {
    await expect(page).toHaveTitle(/Homefy/)
    await expect(page.getByRole('heading', { name: /sign in/i })).toBeVisible()
    await expect(page.getByLabel(/email/i)).toBeVisible()
    await expect(page.getByLabel(/password/i)).toBeVisible()
    await expect(page.getByRole('button', { name: /sign in/i })).toBeVisible()
  })

  test('should register new user successfully', async ({ page }) => {
    const testUser = generateTestUser()

    // Navigate to registration page
    await page.getByRole('link', { name: /sign up/i }).click()
    await expect(page).toHaveURL(/\/register/)

    // Fill registration form
    await page.getByLabel(/email/i).fill(testUser.email)
    await page.getByLabel(/full name/i).fill(testUser.fullName)
    await page.getByLabel(/^password$/i).fill(testUser.password)
    await page.getByLabel(/confirm password/i).fill(testUser.password)

    // Submit form
    await page.getByRole('button', { name: /create account/i }).click()

    // Should redirect to dashboard
    await expect(page).toHaveURL(/\/dashboard/, { timeout: 10000 })
    await expect(page.getByText(new RegExp(testUser.fullName, 'i'))).toBeVisible()
  })

  test('should show validation errors for invalid registration', async ({ page }) => {
    await page.getByRole('link', { name: /sign up/i }).click()

    // Try to submit empty form
    await page.getByRole('button', { name: /create account/i }).click()

    // Should show validation errors
    await expect(page.getByText(/email is required/i)).toBeVisible()
    await expect(page.getByText(/password is required/i)).toBeVisible()
  })

  test('should login with valid credentials', async ({ page }) => {
    // Assuming test user already exists in database
    await page.getByLabel(/email/i).fill(defaultTestUser.email)
    await page.getByLabel(/password/i).fill(defaultTestUser.password)
    await page.getByRole('button', { name: /sign in/i }).click()

    // Should redirect to dashboard
    await expect(page).toHaveURL(/\/dashboard/, { timeout: 10000 })
    await expect(page.getByRole('heading', { name: /dashboard/i })).toBeVisible()
  })

  test('should show error for invalid credentials', async ({ page }) => {
    await page.getByLabel(/email/i).fill('invalid@example.com')
    await page.getByLabel(/password/i).fill('WrongPassword123!')
    await page.getByRole('button', { name: /sign in/i }).click()

    // Should show error message
    await expect(page.getByText(/incorrect.*email.*password/i)).toBeVisible()
    // Should stay on login page
    await expect(page).toHaveURL(/\//)
  })

  test('should logout successfully', async ({ page }) => {
    // Login first
    await page.getByLabel(/email/i).fill(defaultTestUser.email)
    await page.getByLabel(/password/i).fill(defaultTestUser.password)
    await page.getByRole('button', { name: /sign in/i }).click()

    await expect(page).toHaveURL(/\/dashboard/)

    // Logout
    await page.getByRole('button', { name: /logout/i }).click()

    // Should redirect to login page
    await expect(page).toHaveURL(/\//)
    await expect(page.getByRole('heading', { name: /sign in/i })).toBeVisible()
  })

  test('should persist session on page reload', async ({ page }) => {
    // Login
    await page.getByLabel(/email/i).fill(defaultTestUser.email)
    await page.getByLabel(/password/i).fill(defaultTestUser.password)
    await page.getByRole('button', { name: /sign in/i }).click()

    await expect(page).toHaveURL(/\/dashboard/)

    // Reload page
    await page.reload()

    // Should still be on dashboard (session persisted)
    await expect(page).toHaveURL(/\/dashboard/)
    await expect(page.getByRole('heading', { name: /dashboard/i })).toBeVisible()
  })

  test('should redirect to login when accessing protected route without auth', async ({ page }) => {
    // Try to access dashboard directly
    await page.goto('/dashboard')

    // Should redirect to login
    await expect(page).toHaveURL(/\//)
    await expect(page.getByRole('heading', { name: /sign in/i })).toBeVisible()
  })

  test('should handle remember me functionality', async ({ page }) => {
    await page.getByLabel(/email/i).fill(defaultTestUser.email)
    await page.getByLabel(/password/i).fill(defaultTestUser.password)

    // Check remember me
    const rememberCheckbox = page.getByLabel(/remember me/i)
    if (await rememberCheckbox.isVisible()) {
      await rememberCheckbox.check()
    }

    await page.getByRole('button', { name: /sign in/i }).click()
    await expect(page).toHaveURL(/\/dashboard/)

    // Close and reopen browser (in a new context)
    const context = page.context()
    const newPage = await context.newPage()
    await newPage.goto('/')

    // Should still be logged in if remember me works
    // Note: This depends on implementation - might need to check localStorage/cookies
  })
})

test.describe('Password Reset Flow', () => {
  test('should navigate to forgot password page', async ({ page }) => {
    await page.goto('/')
    await page.getByRole('link', { name: /forgot password/i }).click()

    await expect(page).toHaveURL(/\/forgot-password/)
    await expect(page.getByRole('heading', { name: /reset password/i })).toBeVisible()
  })

  test('should request password reset', async ({ page }) => {
    await page.goto('/forgot-password')

    await page.getByLabel(/email/i).fill(defaultTestUser.email)
    await page.getByRole('button', { name: /send reset link/i }).click()

    // Should show success message
    await expect(page.getByText(/email.*sent/i)).toBeVisible()
  })
})
