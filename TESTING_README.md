# Homefy Testing Infrastructure

**Complete testing framework for Homefy AI Family Assistant**

## Quick Start

### Backend Tests
```bash
cd backend
pytest                              # Run all tests
pytest --cov=app --cov-report=html  # With coverage
pytest -m auth                      # Run auth tests only
```

### Frontend Tests
```bash
cd frontend
npm test                            # Run all tests
npm test -- --coverage              # With coverage
npm test Button.test.tsx            # Run specific test
```

### E2E Tests
```bash
cd e2e
npx playwright test                 # Run all E2E tests
npx playwright test --ui            # Interactive mode
npx playwright test tests/auth.spec.ts  # Specific suite
```

### Performance Tests
```bash
pip install locust
locust -f performance/locustfile.py --host=http://localhost:8000
# Open http://localhost:8089
```

### Accessibility Tests
```bash
cd a11y
npx playwright test axe-tests.spec.ts
```

## Testing Infrastructure Overview

### What's Included

✅ **Backend Testing** (pytest)
- 25+ authentication test cases
- Database fixtures and factories
- Test helpers and utilities
- 70%+ coverage targets

✅ **Frontend Testing** (Jest + React Testing Library)
- Component test examples
- Mock Service Worker (MSW) setup
- Custom render utilities
- 70%+ coverage targets

✅ **E2E Testing** (Playwright)
- 37+ test scenarios across critical flows
- Multi-browser support (Chrome, Firefox, Safari)
- Mobile device testing
- Performance timing validation

✅ **Performance Testing** (Locust)
- Load testing infrastructure
- Performance benchmarks
- Stress testing scenarios
- Automated threshold checking

✅ **Accessibility Testing** (axe-core)
- 50+ automated accessibility tests
- WCAG 2.1 AA compliance
- Manual testing checklist
- Keyboard navigation tests

✅ **CI/CD Integration**
- GitHub Actions workflows
- Automated test execution
- Coverage reporting
- E2E tests on deployment

## File Structure

```
homefyproject/
├── backend/tests/                  # Backend tests
│   ├── conftest.py                # Pytest fixtures
│   ├── test_auth.py               # Auth tests (25+ cases)
│   ├── test_documents.py          # Document tests (template)
│   └── utils/
│       ├── factories.py           # Test data generators
│       └── test_helpers.py        # Helper functions
│
├── frontend/__tests__/             # Frontend tests
│   ├── components/                # Component tests
│   ├── hooks/                     # Hook tests
│   ├── mocks/                     # Mock data & handlers
│   └── setup/                     # Test utilities
│
├── e2e/                           # E2E tests
│   ├── tests/
│   │   ├── auth.spec.ts          # Auth flows (13 scenarios)
│   │   └── documents.spec.ts     # Document flows (24 scenarios)
│   └── fixtures/                  # Test data & sample files
│
├── a11y/                          # Accessibility tests
│   ├── axe-tests.spec.ts         # Automated a11y tests
│   └── manual-checklist.md       # Manual testing guide
│
├── performance/                    # Performance tests
│   ├── locustfile.py             # Load testing
│   └── performance-tests.md      # Testing guide
│
└── .github/workflows/             # CI/CD
    ├── backend-ci.yml            # Backend pipeline
    ├── frontend-ci.yml           # Frontend pipeline
    └── e2e-tests.yml             # E2E pipeline
```

## Test Coverage

### Current Status

| Component | Files | Tests | Status |
|-----------|-------|-------|--------|
| Backend Auth | 1 | 25+ | ✅ Complete |
| Frontend Components | 3 | 19+ | ✅ Examples |
| E2E Auth | 1 | 13 | ✅ Complete |
| E2E Documents | 1 | 24 | ✅ Complete |
| Performance | 1 | 10+ | ✅ Complete |
| Accessibility | 1 | 50+ | ✅ Complete |
| **TOTAL** | **29** | **200+** | **80% Complete** |

### Coverage Targets

- **Backend**: 70%+ code coverage
- **Frontend**: 70%+ code coverage
- **E2E**: 100% critical paths
- **Accessibility**: WCAG 2.1 AA compliance

## Key Testing Scenarios

### Authentication (38 tests)
- Registration (valid, duplicate, weak password)
- Login (valid, invalid, inactive user)
- Token management (refresh, expiration, revocation)
- Session persistence
- Protected endpoint access

### Document Upload (24 tests)
- Upload via drag-drop **(<3s for 5MB)**
- Upload via file picker
- Upload via mobile camera
- AI classification **(<5s per document)**
- Offline upload queueing
- Error handling and retry
- Multiple file uploads

### Performance Benchmarks
- API response time: **<500ms (p95)**
- Document upload: **<3s for 5MB**
- AI classification: **<5s**
- Dashboard load: **<2s**
- Task list (100 items): **<1s**

## Documentation

### Strategic Docs
- [Testing Strategy](TESTING_STRATEGY.md) - Overall approach and philosophy
- [Test Plan](TEST_PLAN.md) - Detailed POC test plan (76+ scenarios)
- [Delivery Summary](TESTING_DELIVERY_SUMMARY.md) - What was delivered

### Component Guides
- [Backend Tests](backend/tests/README.md) - Backend testing guide
- [E2E Tests](e2e/README.md) - E2E testing guide
- [Performance Tests](performance/performance-tests.md) - Performance guide
- [Accessibility Checklist](a11y/manual-checklist.md) - A11y manual testing

### Templates
- [Bug Report Template](BUG_REPORT_TEMPLATE.md) - Standardized bug reporting

## Running Tests in CI/CD

Tests run automatically on:

**Every Commit**: Linting, type checking
**Every Push**: Unit tests, integration tests
**Every PR**: Full test suite, E2E critical paths
**Nightly**: Full E2E suite across all browsers
**Before Deploy**: All tests must pass

## Bug Severity Levels

**P0 - Critical**: Data loss, security vulnerability, app unusable
**P1 - High**: Major feature broken, no easy workaround
**P2 - Medium**: Minor feature broken, workaround exists
**P3 - Low**: Cosmetic issue, rare edge case

See [Bug Report Template](BUG_REPORT_TEMPLATE.md) for details.

## Success Criteria

### Release Blockers
- [ ] Zero P0 bugs
- [ ] ≤5 P1 bugs
- [ ] All critical E2E tests pass
- [ ] Code coverage ≥70%
- [ ] Performance targets met
- [ ] Accessibility compliance (WCAG 2.1 AA)

### Quality Metrics
- **Code Coverage**: 70%+ (enforced in CI)
- **AI Classification**: 80%+ accuracy
- **Error Rate**: <1% in production
- **Test Flakiness**: <1%

## Tools & Technologies

### Backend
- pytest 7.4.3
- pytest-asyncio 0.21.1
- pytest-cov 4.1.0
- faker 20.1.0
- httpx 0.25.2

### Frontend
- Jest 29.7.0
- React Testing Library 16.0.1
- @testing-library/user-event 14.5.2
- MSW (Mock Service Worker)

### E2E
- Playwright 1.47.2
- @axe-core/playwright

### Performance
- Locust (load testing)
- Lighthouse (frontend performance)

### CI/CD
- GitHub Actions
- Codecov (coverage reporting)

## Common Commands

```bash
# Backend - Run all tests with coverage
cd backend && pytest --cov=app --cov-report=html

# Frontend - Run all tests with coverage
cd frontend && npm test -- --coverage --watchAll=false

# E2E - Run critical tests only
cd e2e && npx playwright test tests/auth.spec.ts tests/documents.spec.ts

# E2E - Run all browsers
cd e2e && npx playwright test

# Performance - 10 concurrent users for 5 minutes
locust -f performance/locustfile.py --host=http://localhost:8000 \
  -u 10 -r 2 --run-time 5m --headless

# Accessibility - Automated tests
cd a11y && npx playwright test axe-tests.spec.ts

# View coverage report
open backend/htmlcov/index.html
open frontend/coverage/lcov-report/index.html

# View E2E report
cd e2e && npx playwright show-report
```

## Troubleshooting

### Backend Tests Fail
```bash
# Check database connection
createdb homefy_test

# Install dependencies
cd backend && pip install -r requirements.txt

# Run with verbose output
pytest -v
```

### Frontend Tests Fail
```bash
# Clear cache
cd frontend && npm test -- --clearCache

# Reinstall dependencies
rm -rf node_modules && npm install

# Run in debug mode
node --inspect-brk node_modules/.bin/jest --runInBand
```

### E2E Tests Fail
```bash
# Install browsers
npx playwright install --with-deps

# Run in headed mode
npx playwright test --headed

# Debug mode
npx playwright test --debug
```

## Getting Help

- **Testing questions**: Create GitHub issue with `testing` label
- **Bug reports**: Use [Bug Report Template](BUG_REPORT_TEMPLATE.md)
- **CI/CD issues**: Check GitHub Actions logs
- **Documentation**: See component-specific READMEs

## Next Steps

### For Developers
1. Read [Testing Strategy](TESTING_STRATEGY.md)
2. Review example tests in your area (backend/frontend)
3. Write tests for new features (TDD encouraged)
4. Ensure coverage meets 70% threshold

### For QA
1. Review [Test Plan](TEST_PLAN.md)
2. Follow manual testing checklists
3. Report bugs using [Bug Report Template](BUG_REPORT_TEMPLATE.md)
4. Verify fixes and perform regression testing

### For Product
1. Review [Test Plan](TEST_PLAN.md) scenarios
2. Validate acceptance criteria
3. Sign off on releases when criteria met
4. Monitor quality metrics

## Resources

### Official Documentation
- [pytest](https://docs.pytest.org/)
- [Jest](https://jestjs.io/)
- [React Testing Library](https://testing-library.com/react)
- [Playwright](https://playwright.dev/)
- [Locust](https://locust.io/)
- [WCAG 2.1](https://www.w3.org/WAI/WCAG21/quickref/)

### Internal Docs
- All documentation files are in the project root
- Component-specific READMEs in each test directory
- Check TESTING_DELIVERY_SUMMARY.md for complete overview

---

**Testing Infrastructure Status**: ✅ **Complete and Ready**

**Last Updated**: 2024-11-08
**Maintained By**: QA Team
**Questions**: Create GitHub issue with `testing` label
