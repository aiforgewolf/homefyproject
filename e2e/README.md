# E2E Testing with Playwright

End-to-end tests for Homefy AI Family Assistant.

## Overview

This directory contains E2E tests that verify complete user flows from the browser perspective. Tests run against real browsers (Chrome, Firefox, Safari) and mobile devices.

## Test Structure

```
e2e/
├── tests/
│   ├── auth.spec.ts         # Authentication flows (13 scenarios)
│   ├── documents.spec.ts    # Document management (24 scenarios)
│   ├── tasks.spec.ts        # Task management (15 scenarios - template)
│   └── expenses.spec.ts     # Expense tracking (18 scenarios - template)
├── fixtures/
│   ├── test-data.ts         # Test data generators
│   └── test-documents/      # Sample files for upload testing
├── playwright.config.ts     # Playwright configuration
└── README.md               # This file
```

## Running Tests

### Prerequisites

```bash
cd e2e
npm install
npx playwright install --with-deps
```

### Run All Tests

```bash
npx playwright test
```

### Run Specific Test File

```bash
npx playwright test tests/auth.spec.ts
npx playwright test tests/documents.spec.ts
```

### Run in Specific Browser

```bash
npx playwright test --project=chromium
npx playwright test --project=firefox
npx playwright test --project=webkit
```

### Run Mobile Tests

```bash
npx playwright test --project="Mobile Chrome"
npx playwright test --project="Mobile Safari"
npx playwright test --project="iPad"
```

### Run with UI Mode (Interactive)

```bash
npx playwright test --ui
```

### Debug Mode

```bash
npx playwright test --debug
```

### Run Headed (See browser)

```bash
npx playwright test --headed
```

## Test Scenarios

### Authentication (auth.spec.ts) - 13 Scenarios

**Registration**:
- Display login page
- Register new user successfully
- Show validation errors for invalid registration
- Login with valid credentials
- Show error for invalid credentials
- Logout successfully
- Persist session on page reload
- Redirect to login when accessing protected route
- Handle remember me functionality

**Password Reset**:
- Navigate to forgot password page
- Request password reset

### Document Upload (documents.spec.ts) - 24 Scenarios

**Upload Methods**:
- Upload via drag-and-drop (<3s target)
- Upload via file picker
- Upload multiple documents
- Upload photo via camera (mobile)

**AI Classification**:
- Classify document (<5s target)
- Show confidence score

**Error Handling**:
- Handle upload failure with retry
- Queue uploads when offline
- Reject invalid file types
- Reject files exceeding size limit

**Document Management**:
- View document details
- Edit document metadata
- Delete document
- Filter documents by category
- Search documents

## Performance Requirements

Critical performance tests are included:

| Test | Target | Validation |
|------|--------|------------|
| Document upload (5MB) | <3s | Timed in test |
| AI classification | <5s | Timed in test |
| Dashboard load | <2s | Lighthouse |

## Writing New Tests

### Example Test Structure

```typescript
import { test, expect } from '@playwright/test'
import { defaultTestUser } from '../fixtures/test-data'

test.describe('Feature Name', () => {
  test.beforeEach(async ({ page }) => {
    // Login or setup
    await page.goto('/')
    // ... login steps
  })

  test('should do something', async ({ page }) => {
    // Navigate
    await page.goto('/some-page')

    // Interact
    await page.getByRole('button', { name: /submit/i }).click()

    // Assert
    await expect(page).toHaveURL(/\/success/)
    await expect(page.getByText(/success/i)).toBeVisible()
  })
})
```

### Best Practices

1. **Use Semantic Selectors**: Prefer `getByRole`, `getByLabel`, `getByText`
2. **Wait for Stability**: Use `await expect().toBeVisible()` instead of `waitFor`
3. **Performance**: Include timing checks for critical operations
4. **Mobile**: Test responsive behavior on mobile viewports
5. **Cleanup**: Ensure tests can run independently
6. **Descriptive Names**: Test names should clearly describe what is tested

## Accessibility Testing

Accessibility tests are in `/a11y/axe-tests.spec.ts` but can be run from here:

```bash
npx playwright test ../a11y/axe-tests.spec.ts
```

## Viewing Test Reports

After running tests:

```bash
npx playwright show-report
```

This opens an HTML report with:
- Test results
- Screenshots
- Videos (on failure)
- Traces

## CI/CD Integration

Tests run automatically on:
- **Pull Requests**: Critical tests (auth, documents)
- **Nightly**: Full test suite across all browsers
- **Manual**: Via workflow dispatch

See `.github/workflows/e2e-tests.yml` for configuration.

## Debugging Failed Tests

### View Trace

```bash
npx playwright show-trace trace.zip
```

### Enable Video

Already enabled on failure in `playwright.config.ts`

### Enable Debugging

```bash
PWDEBUG=1 npx playwright test
```

### Slow Down Execution

```typescript
test.use({ launchOptions: { slowMo: 500 } })
```

## Test Data

Test data generators are in `fixtures/test-data.ts`:

```typescript
import { generateTestUser, defaultTestUser } from '../fixtures/test-data'

// Generate random user
const user = generateTestUser()

// Use default test user
const user = defaultTestUser
```

## Mobile Testing

Mobile tests use device emulation:

```typescript
// Configured in playwright.config.ts
projects: [
  { name: 'Mobile Chrome', use: { ...devices['Pixel 5'] } },
  { name: 'Mobile Safari', use: { ...devices['iPhone 12'] } },
  { name: 'iPad', use: { ...devices['iPad Pro'] } },
]
```

Skip tests that are desktop-only:

```typescript
test.skip(isMobile, 'Desktop only feature')
```

## Troubleshooting

### Tests Hang
- Check that backend is running
- Verify network connectivity
- Check timeout settings in config

### Flaky Tests
- Add explicit waits for dynamic content
- Use `waitForLoadState('networkidle')`
- Increase timeout for slow operations

### Browser Not Installed
```bash
npx playwright install chromium
npx playwright install firefox
npx playwright install webkit
```

## Resources

- [Playwright Documentation](https://playwright.dev/)
- [Playwright Best Practices](https://playwright.dev/docs/best-practices)
- [Writing Tests](https://playwright.dev/docs/writing-tests)
- [Debugging](https://playwright.dev/docs/debug)
