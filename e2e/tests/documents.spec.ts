/**
 * Document Upload E2E Tests
 *
 * Tests the critical document upload flow - Sarah's #1 pain point
 *
 * Critical Performance Requirements:
 * - Upload should complete in <3 seconds for 5MB file
 * - AI classification should complete in <5 seconds
 * - Progress indicator should be visible
 * - Offline uploads should queue and sync
 */

import { test, expect } from '@playwright/test'
import { defaultTestUser, sampleDocuments } from '../fixtures/test-data'
import path from 'path'

test.describe('Document Upload Flow', () => {
  test.beforeEach(async ({ page }) => {
    // Login first
    await page.goto('/')
    await page.getByLabel(/email/i).fill(defaultTestUser.email)
    await page.getByLabel(/password/i).fill(defaultTestUser.password)
    await page.getByRole('button', { name: /sign in/i }).click()
    await expect(page).toHaveURL(/\/dashboard/)

    // Navigate to documents page
    await page.getByRole('link', { name: /documents/i }).click()
    await expect(page).toHaveURL(/\/documents/)
  })

  test('should upload document via drag and drop', async ({ page }) => {
    const startTime = Date.now()

    // Locate upload area
    const uploadArea = page.locator('[data-testid="upload-dropzone"]')
    await expect(uploadArea).toBeVisible()

    // Simulate file drop
    const filePath = path.join(__dirname, sampleDocuments.receipt)
    await uploadArea.setInputFiles(filePath)

    // Should show upload progress
    await expect(page.getByText(/uploading/i)).toBeVisible({ timeout: 1000 })

    // Wait for upload to complete
    await expect(page.getByText(/upload.*complete/i)).toBeVisible({ timeout: 5000 })

    const uploadTime = Date.now() - startTime

    // Performance check: Upload should complete in <3 seconds
    expect(uploadTime).toBeLessThan(3000)

    // Document should appear in list
    await expect(page.getByText(/sample.*receipt/i)).toBeVisible()
  })

  test('should upload document via file picker', async ({ page }) => {
    // Click upload button
    await page.getByRole('button', { name: /upload.*document/i }).click()

    // Select file
    const fileInput = page.locator('input[type="file"]')
    const filePath = path.join(__dirname, sampleDocuments.bill)
    await fileInput.setInputFiles(filePath)

    // Wait for upload
    await expect(page.getByText(/upload.*complete/i)).toBeVisible({ timeout: 5000 })

    // Verify document appears
    await expect(page.getByText(/sample.*bill/i)).toBeVisible()
  })

  test('should classify document with AI in <5 seconds', async ({ page }) => {
    const startTime = Date.now()

    // Upload document
    const uploadArea = page.locator('[data-testid="upload-dropzone"]')
    const filePath = path.join(__dirname, sampleDocuments.receipt)
    await uploadArea.setInputFiles(filePath)

    // Wait for classification to complete
    await expect(page.getByText(/classifying/i)).toBeVisible({ timeout: 1000 })
    await expect(page.getByText(/category.*receipt/i)).toBeVisible({ timeout: 6000 })

    const classificationTime = Date.now() - startTime

    // Performance check: Classification should complete in <5 seconds
    expect(classificationTime).toBeLessThan(5000)

    // Should show confidence score
    await expect(page.getByText(/confidence/i)).toBeVisible()
  })

  test('should upload multiple documents', async ({ page }) => {
    const uploadArea = page.locator('[data-testid="upload-dropzone"]')

    // Upload multiple files
    const files = [
      path.join(__dirname, sampleDocuments.receipt),
      path.join(__dirname, sampleDocuments.bill),
      path.join(__dirname, sampleDocuments.medical),
    ]

    await uploadArea.setInputFiles(files)

    // Should show progress for each
    await expect(page.getByText(/uploading.*3.*files/i)).toBeVisible()

    // Wait for all to complete
    await expect(page.getByText(/all.*uploads.*complete/i)).toBeVisible({ timeout: 10000 })

    // All documents should appear
    await expect(page.getByText(/sample.*receipt/i)).toBeVisible()
    await expect(page.getByText(/sample.*bill/i)).toBeVisible()
    await expect(page.getByText(/sample.*medical/i)).toBeVisible()
  })

  test('should upload photo via camera (mobile)', async ({ page, isMobile }) => {
    test.skip(!isMobile, 'Camera upload only on mobile')

    // Click camera upload button
    await page.getByRole('button', { name: /camera/i }).click()

    // In real mobile environment, this would trigger camera
    // For testing, we simulate with file upload
    const fileInput = page.locator('input[type="file"][capture="camera"]')
    const filePath = path.join(__dirname, sampleDocuments.image)
    await fileInput.setInputFiles(filePath)

    // Wait for upload
    await expect(page.getByText(/upload.*complete/i)).toBeVisible({ timeout: 5000 })
  })

  test('should handle upload failure with retry', async ({ page }) => {
    // Simulate network failure (intercept request)
    await page.route('**/api/v1/documents/upload', route => {
      route.abort()
    })

    // Attempt upload
    const uploadArea = page.locator('[data-testid="upload-dropzone"]')
    const filePath = path.join(__dirname, sampleDocuments.receipt)
    await uploadArea.setInputFiles(filePath)

    // Should show error
    await expect(page.getByText(/upload.*failed/i)).toBeVisible({ timeout: 3000 })

    // Should show retry button
    const retryButton = page.getByRole('button', { name: /retry/i })
    await expect(retryButton).toBeVisible()

    // Restore network
    await page.unroute('**/api/v1/documents/upload')

    // Retry upload
    await retryButton.click()

    // Should succeed
    await expect(page.getByText(/upload.*complete/i)).toBeVisible({ timeout: 5000 })
  })

  test('should queue uploads when offline', async ({ page }) => {
    // Upload a document
    const uploadArea = page.locator('[data-testid="upload-dropzone"]')
    const filePath = path.join(__dirname, sampleDocuments.receipt)
    await uploadArea.setInputFiles(filePath)

    await expect(page.getByText(/upload.*complete/i)).toBeVisible()

    // Go offline
    await page.context().setOffline(true)

    // Try to upload another document
    const filePath2 = path.join(__dirname, sampleDocuments.bill)
    await uploadArea.setInputFiles(filePath2)

    // Should show queued status
    await expect(page.getByText(/queued.*offline/i)).toBeVisible({ timeout: 2000 })

    // Go back online
    await page.context().setOffline(false)

    // Should automatically sync
    await expect(page.getByText(/syncing/i)).toBeVisible({ timeout: 2000 })
    await expect(page.getByText(/sync.*complete/i)).toBeVisible({ timeout: 5000 })
  })

  test('should reject invalid file types', async ({ page }) => {
    // Try to upload invalid file type
    const uploadArea = page.locator('[data-testid="upload-dropzone"]')

    // Create a fake file with invalid extension
    const invalidFile = {
      name: 'invalid.exe',
      mimeType: 'application/x-msdownload',
      buffer: Buffer.from('fake executable'),
    }

    // Attempt upload (this should fail validation)
    // Note: Implementation depends on how file validation is done
    await expect(page.getByText(/invalid.*file.*type/i)).toBeVisible({
      timeout: 2000,
    })
  })

  test('should reject files exceeding size limit', async ({ page }) => {
    // Try to upload file > 10MB
    // Note: Need to create or simulate large file
    // Should show error message
    await expect(page.getByText(/file.*too.*large/i)).toBeVisible({ timeout: 2000 })
  })
})

test.describe('Document Management', () => {
  test.beforeEach(async ({ page }) => {
    // Login and navigate to documents
    await page.goto('/')
    await page.getByLabel(/email/i).fill(defaultTestUser.email)
    await page.getByLabel(/password/i).fill(defaultTestUser.password)
    await page.getByRole('button', { name: /sign in/i }).click()
    await page.getByRole('link', { name: /documents/i }).click()
  })

  test('should view document details', async ({ page }) => {
    // Click on a document
    await page.getByText(/sample.*receipt/i).first().click()

    // Should show document details
    await expect(page.getByRole('heading', { name: /document.*details/i })).toBeVisible()
    await expect(page.getByText(/category/i)).toBeVisible()
    await expect(page.getByText(/upload.*date/i)).toBeVisible()
  })

  test('should edit document metadata', async ({ page }) => {
    // Open document
    await page.getByText(/sample.*receipt/i).first().click()

    // Click edit
    await page.getByRole('button', { name: /edit/i }).click()

    // Update fields
    await page.getByLabel(/title/i).fill('Updated Receipt Title')
    await page.getByLabel(/description/i).fill('Updated description')

    // Save
    await page.getByRole('button', { name: /save/i }).click()

    // Should show success message
    await expect(page.getByText(/updated.*successfully/i)).toBeVisible()
  })

  test('should delete document', async ({ page }) => {
    // Open document
    await page.getByText(/sample.*receipt/i).first().click()

    // Click delete
    await page.getByRole('button', { name: /delete/i }).click()

    // Confirm deletion
    await page.getByRole('button', { name: /confirm/i }).click()

    // Should redirect to list
    await expect(page).toHaveURL(/\/documents/)

    // Document should not appear in list
    await expect(page.getByText(/sample.*receipt/i)).not.toBeVisible({ timeout: 2000 })
  })

  test('should filter documents by category', async ({ page }) => {
    // Select category filter
    await page.getByLabel(/category/i).selectOption('receipt')

    // Should only show receipts
    await expect(page.getByText(/receipt/i)).toBeVisible()
    // Bills should be hidden
    await expect(page.getByText(/bill/i)).not.toBeVisible()
  })

  test('should search documents', async ({ page }) => {
    // Enter search term
    await page.getByPlaceholder(/search/i).fill('grocery')

    // Should filter results
    await expect(page.getByText(/grocery/i)).toBeVisible()
  })
})
