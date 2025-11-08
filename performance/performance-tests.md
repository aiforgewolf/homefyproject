# Performance Testing Guide

## Performance Benchmarks

### Target Metrics

| Metric | Target | Critical? |
|--------|--------|-----------|
| API response time (p95) | <500ms | Yes |
| Document upload (5MB) | <3s | Yes (Sarah's pain point) |
| AI classification | <5s per document | Yes |
| Dashboard load | <2s | Yes |
| Task list (100 items) | <1s | No |
| Search response | <500ms | No |

### Performance Testing Tools

1. **Locust** - Load testing for API endpoints
2. **Lighthouse** - Frontend performance auditing
3. **Artillery** - API stress testing (alternative)
4. **Playwright** - E2E performance testing

## Running Performance Tests

### Locust Load Testing

```bash
# Install Locust
pip install locust

# Run with web UI
locust -f performance/locustfile.py --host=http://localhost:8000

# Open browser to http://localhost:8089
# Set number of users and spawn rate

# Run headless with 50 users
locust -f performance/locustfile.py --host=http://localhost:8000 \
  -u 50 -r 10 --run-time 5m --headless

# Run with HTML report
locust -f performance/locustfile.py --host=http://localhost:8000 \
  -u 50 -r 10 --run-time 5m --headless --html performance-report.html
```

### Lighthouse Frontend Performance

```bash
# Install Lighthouse
npm install -g lighthouse

# Run Lighthouse audit
lighthouse http://localhost:3000 --output html --output-path ./lighthouse-report.html

# Run programmatically
npm run lighthouse

# Performance budget check
lighthouse http://localhost:3000 --budget-path=budget.json
```

### E2E Performance Testing

```bash
# Playwright performance tests
cd e2e
npx playwright test --grep @performance

# With trace for debugging
npx playwright test --grep @performance --trace on
```

## Performance Test Scenarios

### 1. Baseline Performance (1 user)

Test all endpoints with single user to establish baseline.

```bash
locust -f performance/locustfile.py --host=http://localhost:8000 -u 1 -r 1 --run-time 2m --headless
```

### 2. Normal Load (10 concurrent users)

Simulate typical usage with 10 concurrent users.

```bash
locust -f performance/locustfile.py --host=http://localhost:8000 -u 10 -r 2 --run-time 5m --headless
```

### 3. Peak Load (50 concurrent users)

Test system under peak load.

```bash
locust -f performance/locustfile.py --host=http://localhost:8000 -u 50 -r 10 --run-time 10m --headless
```

### 4. Stress Test (100+ concurrent users)

Identify breaking point and degradation patterns.

```bash
locust -f performance/locustfile.py --host=http://localhost:8000 -u 100 -r 20 --run-time 15m --headless
```

### 5. Soak Test (Extended duration)

Test stability over extended period (4 hours).

```bash
locust -f performance/locustfile.py --host=http://localhost:8000 -u 20 -r 5 --run-time 4h --headless
```

## Critical Performance Tests

### Document Upload Performance

**Target**: <3 seconds for 5MB file

```python
# Test document upload speed
@task
def upload_document(self):
    files = {'file': ('test.pdf', open('test-5mb.pdf', 'rb'), 'application/pdf')}

    with self.client.post(
        "/api/v1/documents/upload",
        headers=self.headers,
        files=files,
        catch_response=True,
        name="Upload Document (5MB)"
    ) as response:
        if response.elapsed.total_seconds() > 3:
            response.failure(f"Upload took {response.elapsed.total_seconds():.2f}s (target: <3s)")
```

### AI Classification Performance

**Target**: <5 seconds per document

Test classification speed separately:

```bash
# Time AI classification
time curl -X POST http://localhost:8000/api/v1/documents/classify \
  -H "Authorization: Bearer $TOKEN" \
  -F "file=@sample-receipt.pdf"
```

### Dashboard Load Performance

**Target**: <2 seconds

```bash
# Test with Lighthouse
lighthouse http://localhost:3000/dashboard --only-categories=performance
```

## Interpreting Results

### Response Time Percentiles

- **p50 (median)**: Typical user experience
- **p95**: 95% of requests complete within this time
- **p99**: 99% of requests complete within this time
- **Max**: Worst case response time

### Success Criteria

All tests should meet these criteria:

- ✅ p95 response time < target for each endpoint
- ✅ Error rate < 1%
- ✅ No timeouts or connection errors
- ✅ Memory usage stable (no memory leaks)
- ✅ CPU usage < 80% average

### Failure Indicators

- ❌ p95 > target by 50%+
- ❌ Error rate > 5%
- ❌ Increasing response times over duration (memory leak)
- ❌ Timeout errors
- ❌ 500 errors

## Performance Optimization Checklist

### Backend Optimizations

- [ ] Database query optimization (indexes, N+1 queries)
- [ ] API response caching (Redis)
- [ ] Database connection pooling
- [ ] Async operations for I/O-bound tasks
- [ ] File upload streaming (no memory buffering)
- [ ] Background jobs for heavy operations (AI classification)
- [ ] Rate limiting to prevent abuse
- [ ] Response compression (gzip)

### Frontend Optimizations

- [ ] Code splitting (route-based)
- [ ] Image optimization (lazy loading, WebP)
- [ ] Component lazy loading
- [ ] React Query caching
- [ ] Debounced search
- [ ] Virtual scrolling for long lists
- [ ] Service worker for offline support
- [ ] CDN for static assets

### Database Optimizations

- [ ] Proper indexes on frequently queried columns
- [ ] Query optimization (EXPLAIN ANALYZE)
- [ ] Connection pooling
- [ ] Read replicas for read-heavy operations
- [ ] Pagination for large result sets

## Monitoring in Production

### Metrics to Track

1. **Response Time**: p50, p95, p99 for each endpoint
2. **Error Rate**: 4xx and 5xx errors
3. **Throughput**: Requests per second
4. **Database**: Query time, connection pool usage
5. **Memory**: Heap usage, garbage collection
6. **CPU**: Average usage, spikes

### Tools

- **Application**: Sentry (error tracking)
- **Infrastructure**: AWS CloudWatch, Datadog
- **Logs**: CloudWatch Logs, LogRocket
- **Uptime**: Pingdom, UptimeRobot
- **Real User Monitoring**: Google Analytics, Sentry Performance

## Performance Testing Schedule

### POC Phase (Week 4)

- [x] Baseline performance tests (1 user)
- [ ] Normal load test (10 concurrent users)
- [ ] Document upload performance test
- [ ] AI classification performance test
- [ ] Frontend Lighthouse audit

### Pre-Production

- [ ] Peak load test (50 concurrent users)
- [ ] Stress test (identify breaking point)
- [ ] Soak test (4 hour stability test)
- [ ] Full Lighthouse audit with budget
- [ ] Database query optimization

### Production

- [ ] Continuous monitoring enabled
- [ ] Weekly performance reports
- [ ] Monthly load testing
- [ ] Performance regression testing in CI/CD

## Sample Commands

```bash
# Quick performance check
npm run perf:quick

# Full performance suite
npm run perf:full

# Generate performance report
npm run perf:report

# Performance regression test (CI)
npm run perf:ci
```

## Performance Budget

Set performance budgets to prevent regressions:

```json
{
  "resourceSizes": [
    {
      "resourceType": "document",
      "budget": 50
    },
    {
      "resourceType": "script",
      "budget": 250
    },
    {
      "resourceType": "image",
      "budget": 200
    }
  ],
  "resourceCounts": [
    {
      "resourceType": "total",
      "budget": 30
    }
  ]
}
```
