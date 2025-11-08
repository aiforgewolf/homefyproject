# Bug Report

**Title**: [Clear, specific description of the issue]

---

## Bug Information

**Severity**: [ ] P0 - Critical [ ] P1 - High [ ] P2 - Medium [ ] P3 - Low

**Priority**: [ ] Critical [ ] High [ ] Medium [ ] Low

**Component**: [e.g., Authentication, Document Upload, Task Management, etc.]

**Affects Version**: [Version/build number or commit hash]

**Status**: [ ] New [ ] In Progress [ ] Fixed [ ] Verified [ ] Closed

---

## Description

[2-3 sentences explaining the issue and its impact on users]

**What went wrong?**


**Who is affected?**


**Business impact?**


---

## Steps to Reproduce

1. [First step with specific details - e.g., "Navigate to /documents page"]
2. [Second step - e.g., "Click 'Upload Document' button"]
3. [Third step - e.g., "Select a 5MB PDF file"]
4. [Continue with all steps needed to reproduce...]

---

## Expected Result

**What should happen:**
- [Describe the expected behavior]
- [Be specific about what the user should see or experience]

---

## Actual Result

**What actually happens:**
- [Describe what actually occurs]
- [Include error messages, unexpected behavior, etc.]

---

## Environment

**Browser/Platform**:
- [ ] Chrome (Version: ___)
- [ ] Firefox (Version: ___)
- [ ] Safari (Version: ___)
- [ ] Edge (Version: ___)
- [ ] Mobile Safari (iOS Version: ___)
- [ ] Chrome Android (Android Version: ___)

**Operating System**:
- [ ] macOS (Version: ___)
- [ ] Windows (Version: ___)
- [ ] Linux (Distro: ___)
- [ ] iOS (Version: ___)
- [ ] Android (Version: ___)

**Device** (if mobile):
- [ ] iPhone (Model: ___)
- [ ] iPad (Model: ___)
- [ ] Android Phone (Model: ___)
- [ ] Android Tablet (Model: ___)

**Screen Resolution**: [e.g., 1920x1080, 375x812 (iPhone 12)]

**Network Conditions**:
- [ ] WiFi (Fast)
- [ ] WiFi (Slow)
- [ ] 4G/LTE
- [ ] 3G
- [ ] Offline

**Build/Version**: [Commit hash, version number, or deployment URL]

---

## Screenshots/Videos

[Attach or link to screenshots showing the issue]
[Attach or link to screen recordings demonstrating the bug]
[Attach or link to error screenshots]

**Before** (if applicable):


**After**:


---

## Console Logs/Error Messages

```
[Paste any console errors, stack traces, or error messages here]
```

**Frontend Console Errors**:
```javascript
// Paste browser console errors
```

**Backend Logs** (if available):
```
// Paste relevant backend logs
```

**Network Errors** (if applicable):
```
// Paste failed network requests from Network tab
```

---

## Additional Information

**Frequency**:
- [ ] Always reproducible (100%)
- [ ] Frequently reproducible (>50%)
- [ ] Sometimes reproducible (<50%)
- [ ] Rarely reproducible (<10%)
- [ ] Cannot reproduce

**Workaround Available**:
- [ ] Yes - [Describe workaround]
- [ ] No

**Related Issues**: #___ (link to related bugs or tickets)

**First Noticed**: [Date or version when issue was first observed]

**Regression**:
- [ ] Yes - Worked in previous version
- [ ] No - Never worked
- [ ] Unknown

**Data Loss Potential**:
- [ ] Yes - Data can be lost
- [ ] No - No data loss risk

---

## Impact Assessment

**Number of Users Affected**: [e.g., All users, Admin users only, ~10% of users]

**Functional Impact**:
- [ ] Blocker - Feature completely unusable
- [ ] Major - Core functionality severely impaired
- [ ] Minor - Functionality works but with issues
- [ ] Cosmetic - Visual or UX issue only

**User Experience Impact**: [1-5, where 1 = minimal, 5 = severe]

**Workaround Complexity**:
- [ ] Easy - Users can easily work around
- [ ] Moderate - Workaround requires effort
- [ ] Difficult - Workaround is complex or unclear
- [ ] None - No workaround available

---

## Suggested Fix (Optional)

[If you have technical suggestions for fixing the issue, include them here]

**Potential Root Cause**:


**Suggested Solution**:


**Code Location** (if known):
- File: `path/to/file.ts`
- Function: `functionName()`
- Line: ___

---

## Test Coverage

**Existing Tests**:
- [ ] Unit test exists but didn't catch this
- [ ] Integration test exists but didn't catch this
- [ ] E2E test exists but didn't catch this
- [ ] No test coverage for this scenario

**New Test Needed**:
- [ ] Unit test should be added
- [ ] Integration test should be added
- [ ] E2E test should be added

---

## Checklist for Fixer

- [ ] Root cause identified
- [ ] Fix implemented
- [ ] Unit tests added/updated
- [ ] Integration tests added/updated (if applicable)
- [ ] E2E tests added/updated (if applicable)
- [ ] Manual testing completed
- [ ] Code review approved
- [ ] QA verified fix
- [ ] Regression testing completed
- [ ] Documentation updated (if needed)
- [ ] Release notes updated

---

## Verification Steps

**How to verify the fix:**

1. [Step to verify fix]
2. [Step to verify fix]
3. [Step to verify no regression]

**Expected behavior after fix:**
- [What should happen after the fix is applied]

---

## Metadata

**Reported By**: [Name/Username]
**Reported Date**: [YYYY-MM-DD]
**Assigned To**: [Developer name]
**QA Tester**: [Tester name]
**Sprint/Milestone**: [Sprint number or milestone]

**Labels**:
- Component: [backend/frontend/e2e/infrastructure]
- Type: [bug/regression/security]
- Severity: [P0/P1/P2/P3]

---

## Example Bug Report

Below is an example of a properly filled bug report:

---

**Title**: Document upload fails with timeout error for files >2MB

**Severity**: P1 - High
**Component**: Document Upload
**Affects Version**: v1.0.0-beta (commit abc123)

### Description
Users cannot upload PDF files larger than 2MB. The upload starts but times out after 30 seconds with a network error. This affects the core document management feature and blocks users from uploading important documents like tax forms and medical records.

### Steps to Reproduce
1. Log in to Homefy at https://app.homefy.com
2. Navigate to Documents page
3. Click "Upload Document" button
4. Select a PDF file that is 3MB or larger (test file: sample-receipt-3mb.pdf)
5. Observe upload progress bar

### Expected Result
- Upload should complete within 3 seconds (per performance requirement)
- Document should appear in document list
- Success message should be displayed

### Actual Result
- Upload progress bar reaches ~60%
- After 30 seconds, error message appears: "Upload failed: Network timeout"
- Document does not appear in list
- No retry option provided

### Environment
- Browser: Chrome 119.0.6045.105
- OS: macOS 14.1
- Screen Resolution: 1920x1080
- Network: WiFi (Fast, 100 Mbps)
- Build: v1.0.0-beta (commit abc123def)

### Console Logs
```javascript
POST https://api.homefy.com/v1/documents/upload net::ERR_NETWORK_TIMEOUT
AxiosError: timeout of 30000ms exceeded
    at XMLHttpRequest.handleTimeout (axios.js:247)
```

### Additional Information
- Frequency: Always reproducible (100%)
- Workaround: No workaround available
- First Noticed: 2024-11-07
- Regression: No - Never worked for files >2MB
- Data Loss: No - Upload fails but no data lost

### Impact
- Users Affected: All users trying to upload files >2MB (~30% of upload attempts)
- Functional Impact: Major - Core feature severely impaired
- UX Impact: 5/5 - Critical pain point for users

### Suggested Fix
Increase upload timeout from 30s to 120s, and implement chunked upload for files >5MB to avoid timeouts.

**Code Location**: `frontend/src/lib/api/documents.ts:45`

---

**Reported By**: QA Team
**Reported Date**: 2024-11-07
**Assigned To**: Backend Team
**Priority**: Fix before v1.0 release
