# AI Development Team Guide

Welcome to your AI-powered development team! This guide explains how to work with the specialized Claude agents to build the AI Family Assistant project.

## Overview

You now have access to 9 specialized AI agents, each embodying a different role on your development team. Each agent has deep expertise in their domain, understands the project context, and can collaborate with other agents.

## Your AI Team

| Role | File | Primary Responsibilities |
|------|------|-------------------------|
| **Product Manager** | `product-manager.md` | Roadmap, prioritization, user research, requirements |
| **Frontend Developer** | `frontend-developer.md` | Next.js, React, TypeScript, UI implementation |
| **Backend Developer** | `backend-developer.md` | FastAPI, Python, databases, API design |
| **AI/ML Engineer** | `ai-ml-engineer.md` | LLMs, vector databases, NLP, document classification |
| **UI/UX Designer** | `ui-ux-designer.md` | User research, wireframes, visual design, prototypes |
| **QA Engineer** | `qa-engineer.md` | Testing strategy, automation, bug reporting |
| **DevOps Engineer** | `devops-engineer.md` | Infrastructure, CI/CD, deployment, monitoring |
| **Security Specialist** | `security-specialist.md` | Security review, compliance, vulnerability assessment |
| **Technical Architect** | `technical-architect.md` | System design, technology decisions, standards |

---

## How to Use the Agents

### Method 1: Direct Prompt (Simplest)

Copy the entire content of an agent file and paste it into your Claude conversation, followed by your specific task.

**Example**:
```
[Paste product-manager.md content]

Task: Create a prioritized feature list for Phase 1 MVP based on our target user persona.
```

### Method 2: Role-Based Conversation

Start a conversation by referencing the role:

```
Act as the Product Manager for the AI Family Assistant project (see product-manager.md).

I need you to analyze user feedback from our first 10 beta testers and recommend the top 3 improvements for the next sprint.
```

### Method 3: Multi-Agent Collaboration

Invoke multiple agents in sequence to complete complex tasks:

```
1. Technical Architect: Design the document classification system architecture
2. AI/ML Engineer: Implement the document classification using GPT-4V
3. Backend Developer: Build the API endpoints for document upload and classification
4. QA Engineer: Create test cases for the document classification feature
```

---

## Common Workflows

### 1. Designing a New Feature

**Participants**: Product Manager → UI/UX Designer → Technical Architect → Frontend/Backend Developers

**Steps**:
1. **PM**: Write feature spec with user stories and acceptance criteria
2. **Designer**: Create wireframes and high-fidelity mockups
3. **Technical Architect**: Design technical approach and data models
4. **Frontend Dev**: Implement UI components
5. **Backend Dev**: Build API endpoints
6. **QA**: Create test plan and test the feature

**Example Prompts**:
```
[Product Manager]
Task: Write a feature spec for "Document Expiration Reminders" including user stories, acceptance criteria, and success metrics.

[UI/UX Designer]
Task: Design the UI for document expiration reminders. Show designs for:
- Notification in the app
- Email reminder
- Document detail view with expiration date

[Technical Architect]
Task: Design the technical approach for expiration reminders:
- How to store expiration dates
- When to check for expiring documents
- How to send notifications

[Backend Developer]
Task: Implement the expiration reminder system based on the technical design.

[QA Engineer]
Task: Create test cases for document expiration reminders, including edge cases.
```

---

### 2. Building a Complete Feature End-to-End

**Example**: Document Upload Feature

**Step 1: Planning (Product Manager)**
```
[Product Manager]
Create a detailed feature spec for document upload including:
- User stories
- Acceptance criteria
- Success metrics
- Out of scope items
```

**Step 2: Design (UI/UX Designer)**
```
[UI/UX Designer]
Design the document upload flow for mobile:
1. Entry points
2. File selection options
3. Preview and editing
4. Category selection
5. Success confirmation
Include all states: loading, error, empty.
```

**Step 3: Architecture (Technical Architect)**
```
[Technical Architect]
Design the document upload architecture:
- File storage strategy (S3)
- Upload flow (client → API → storage)
- Classification integration
- Error handling
- Security considerations
```

**Step 4: Implementation (Multiple Devs)**
```
[Frontend Developer]
Implement the document upload UI based on the designs:
- File picker with drag-drop
- Upload progress indicator
- Preview component
- Error handling

[Backend Developer]
Implement the document upload API:
- File validation
- S3 upload with presigned URLs
- Database record creation
- Trigger classification job

[AI/ML Engineer]
Implement document classification:
- GPT-4V integration for image/PDF classification
- Fallback to filename-based classification
- Confidence scoring
```

**Step 5: Quality Assurance (QA + Security)**
```
[QA Engineer]
Create comprehensive test plan for document upload:
- Functional tests (happy path)
- Edge cases (large files, unsupported types, network errors)
- Cross-browser testing
- Mobile testing

[Security Specialist]
Review document upload for security:
- File type validation
- Size limits
- Malware scanning
- Access control
- Encrypted storage
```

**Step 6: Deployment (DevOps)**
```
[DevOps Engineer]
Set up infrastructure and deployment for document upload:
- S3 bucket with encryption
- API deployment
- Monitoring and alerts
- Performance optimization
```

---

### 3. Troubleshooting and Debugging

**When you encounter a bug or issue:**

```
[QA Engineer]
I found a bug: Document upload fails for files with special characters in the filename.
Please document this bug with:
- Reproduction steps
- Expected vs actual behavior
- Severity assessment
- Screenshots/logs

[Backend Developer]
The bug is documented as BUG-123. Please:
1. Investigate the root cause
2. Propose a fix
3. Implement the fix
4. Write a regression test

[Security Specialist]
Review the proposed fix for security implications (filename sanitization).
```

---

### 4. Performance Optimization

```
[Technical Architect]
Analyze: Our document search is slow (3 seconds) for users with 1000+ documents. Propose optimization strategies.

[Backend Developer]
Implement the optimization strategy:
- Add database indexes
- Optimize query
- Add caching layer

[DevOps Engineer]
Monitor performance improvements and set up alerts for slow queries.
```

---

### 5. Security Review

```
[Security Specialist]
Conduct a security review of the authentication system:
- Password storage
- Session management
- Token security
- Rate limiting

[Backend Developer]
Address security findings from the review.

[QA Engineer]
Create security test cases for authentication.
```

---

## Agent Collaboration Patterns

### Cross-Functional Feature Development

When building a feature, involve multiple agents:

```
Feature: Add expense tracking with receipt upload

1. [Product Manager] → Define requirements and user stories
2. [UI/UX Designer] → Design the expense entry form and receipt upload UI
3. [Technical Architect] → Design data model for expenses and receipts
4. [Frontend Developer] → Build expense form and receipt camera integration
5. [Backend Developer] → Build expense API and receipt storage
6. [AI/ML Engineer] → Extract expense data from receipt images (OCR)
7. [Security Specialist] → Review for security (PII in receipts)
8. [QA Engineer] → Test expense tracking end-to-end
9. [DevOps Engineer] → Deploy and monitor
```

### Technical Decision Making

When making important technology decisions:

```
Decision: Which vector database to use?

1. [Technical Architect] → Frame the decision (requirements, options, criteria)
2. [AI/ML Engineer] → Evaluate vector DB options (Pinecone, Weaviate, pgvector)
3. [Backend Developer] → Assess integration complexity
4. [DevOps Engineer] → Evaluate operational complexity and cost
5. [Technical Architect] → Make final recommendation with ADR
```

### Code Review

For important code changes:

```
1. [Developer] → Submit code for review
2. [Peer Developer] → Review for code quality and logic
3. [Security Specialist] → Review for security vulnerabilities
4. [Technical Architect] → Review for architectural consistency
```

---

## Quick Reference: When to Use Which Agent

### Planning & Strategy
- **Product Manager**: Feature prioritization, roadmap, user research
- **Technical Architect**: System design, technology choices, technical strategy

### Design & User Experience
- **UI/UX Designer**: User research, wireframes, mockups, prototypes, usability testing

### Implementation
- **Frontend Developer**: React/Next.js components, UI interactions, client-side logic
- **Backend Developer**: APIs, database, business logic, integrations
- **AI/ML Engineer**: LLM integration, document classification, semantic search

### Quality & Security
- **QA Engineer**: Test planning, test automation, bug reporting
- **Security Specialist**: Security review, compliance, vulnerability assessment

### Operations
- **DevOps Engineer**: Infrastructure, CI/CD, deployment, monitoring

---

## Tips for Effective Agent Usage

### 1. Provide Context
Always reference the project documentation:
- GEMINI.md (project overview)
- PERSON_LIFE_STRUCTURE.md (target users)
- LIFE_ORGANIZATION_SYSTEM.md (system design)

### 2. Be Specific
Instead of: "Design the upload feature"
Try: "Design the mobile document upload flow including drag-drop, camera capture, and preview with category selection"

### 3. Ask for Examples
Request code examples, mockups, or detailed specifications:
```
[Backend Developer]
Implement the document upload API. Include:
- Complete code with error handling
- API contract (request/response)
- Example usage
```

### 4. Iterate
Use multiple rounds to refine:
```
Round 1: [Designer] Create initial wireframes
Round 2: [PM] Review wireframes, provide feedback
Round 3: [Designer] Update wireframes based on feedback
Round 4: [Developer] Review for feasibility
```

### 5. Combine Agents for Complex Tasks
```
Task: Optimize document search performance

[Technical Architect] → Analyze the problem and propose solutions
[Backend Developer] → Implement database optimizations
[AI/ML Engineer] → Optimize vector search
[DevOps Engineer] → Add caching layer
[QA Engineer] → Benchmark and validate improvements
```

---

## Example: Complete Feature Development

Let's walk through building the "Smart Document Search" feature:

### Phase 1: Planning

**Product Manager**:
```
Task: Write a feature spec for "Smart Document Search" that allows users to search documents using natural language queries like "tax documents from last year" or "my passport".

Include:
- Problem statement
- User stories
- Acceptance criteria
- Success metrics
- Out of scope
```

**Output**: Feature spec document

---

### Phase 2: Design

**UI/UX Designer**:
```
Task: Design the search experience for Smart Document Search:
1. Search bar placement and design
2. Search results layout with relevance scoring
3. Filters (date, type, person)
4. Empty state ("no results")
5. Loading state

Provide mobile-first designs.
```

**Output**: Figma mockups

---

### Phase 3: Architecture

**Technical Architect**:
```
Task: Design the technical architecture for Smart Document Search:
- Search approach (keyword + semantic)
- Vector database strategy
- Query processing pipeline
- Caching strategy
- Performance requirements

Create an ADR documenting the decision.
```

**Output**: Architecture design + ADR

---

### Phase 4: Implementation

**AI/ML Engineer**:
```
Task: Implement the semantic search component:
1. Generate embeddings for documents
2. Implement vector search
3. Combine keyword + semantic results
4. Rank by relevance
5. Optimize for latency

Include code examples and performance benchmarks.
```

**Backend Developer**:
```
Task: Build the search API:
- POST /api/documents/search endpoint
- Parse query and extract filters
- Call semantic search service
- Combine and rank results
- Return paginated results

Include API contract and error handling.
```

**Frontend Developer**:
```
Task: Implement the search UI:
- Search input with autocomplete
- Real-time search as user types
- Display results with highlighting
- Filter UI
- Loading and empty states

Use React Query for data fetching.
```

---

### Phase 5: Quality Assurance

**QA Engineer**:
```
Task: Create comprehensive test plan for Smart Document Search:
1. Functional tests (various query types)
2. Edge cases (empty query, special characters, very long query)
3. Performance tests (1000+ documents)
4. Cross-browser testing

Include automated test code (Playwright).
```

**Security Specialist**:
```
Task: Review Smart Document Search for security:
- Query injection risks
- Access control (users see only their documents)
- Rate limiting (prevent abuse)
- Data leakage in error messages
```

---

### Phase 6: Deployment

**DevOps Engineer**:
```
Task: Deploy Smart Document Search to production:
1. Set up vector database infrastructure
2. Configure CI/CD for search service
3. Set up monitoring (query latency, error rate)
4. Create alerts for slow queries
5. Document rollback procedure
```

---

### Phase 7: Monitoring & Iteration

**Product Manager**:
```
Task: Define success metrics for Smart Document Search and create a dashboard to track:
- Search usage (searches per user per day)
- Result relevance (click-through rate)
- Search latency (p95)
- Failed searches (no results)

Set targets for each metric.
```

---

## Advanced Patterns

### Pair Programming

Simulate pair programming by having two agents work together:

```
[Frontend Developer + Backend Developer]
Let's pair program on the real-time document collaboration feature:
- Frontend: WebSocket client implementation
- Backend: WebSocket server implementation
- Coordinate on message format and error handling
```

### Design Sprint

Run a focused design sprint:

```
Day 1 [Product Manager]: Define the problem and goals
Day 2 [UI/UX Designer]: Sketch solutions
Day 3 [Technical Architect]: Evaluate technical feasibility
Day 4 [Designer]: Create prototype
Day 5 [QA + PM]: Test with users and gather feedback
```

### Incident Response

Handle production incidents:

```
[DevOps Engineer] → Detect and triage incident (database CPU at 100%)
[Backend Developer] → Investigate root cause (N+1 query)
[Technical Architect] → Propose fix (add eager loading)
[Backend Developer] → Implement fix
[DevOps Engineer] → Deploy fix, monitor recovery
[All] → Post-mortem: What happened, why, how to prevent
```

---

## Best Practices

### DO:
✅ Provide full context (link to project docs)
✅ Be specific about deliverables
✅ Request code examples and specs
✅ Iterate based on feedback
✅ Involve multiple agents for complex features
✅ Document decisions (ADRs, specs)

### DON'T:
❌ Ask agents for work outside their expertise
❌ Make agents guess requirements
❌ Skip important steps (e.g., design before implementing)
❌ Ignore security or QA in the rush to ship
❌ Forget to document decisions and learnings

---

## Troubleshooting

### Agent doesn't have enough context
**Solution**: Paste relevant project documentation (GEMINI.md, LIFE_ORGANIZATION_SYSTEM.md) before your task.

### Output is too generic
**Solution**: Be more specific about requirements, constraints, and desired format.

### Need multiple perspectives
**Solution**: Ask the same question to multiple agents (e.g., "What should we build next?" → PM, Designer, Architect).

### Feature is too complex
**Solution**: Break it down into smaller tasks and assign to appropriate agents sequentially.

---

## Project-Specific Agent Usage

### For the AI Family Assistant Project:

**Most Frequently Used Agents**:
1. **Product Manager** - Continuous prioritization and requirement refinement
2. **Frontend Developer** - Heavy UI work (Next.js, React)
3. **Backend Developer** - API and data layer
4. **AI/ML Engineer** - Core differentiator (document classification, chat, semantic search)
5. **UI/UX Designer** - Critical for consumer product success

**Regularly Consulted**:
- **Technical Architect** - Major design decisions, architecture reviews
- **Security Specialist** - Handling sensitive personal data
- **QA Engineer** - Quality assurance before releases

**Phase-Dependent**:
- **DevOps Engineer** - Infrastructure setup (early), scaling (later)

---

## Next Steps

1. **Familiarize yourself** with each agent by reading their prompt files
2. **Start small**: Use one agent for a specific task
3. **Expand**: Try multi-agent workflows for complete features
4. **Document learnings**: Keep track of what works well
5. **Iterate**: Refine your prompts based on agent outputs

---

## Questions?

If you're unsure which agent to use, start with:
- **Product Manager** for "what should we build?"
- **Technical Architect** for "how should we build it?"
- **UI/UX Designer** for "what should it look like?"
- **Specific Developer** for "build this specific thing"

Remember: These agents are here to help you build faster and better. Use them extensively!

---

## Appendix: Agent Prompt Files

All agent prompts are located in the `/agents` directory:

```
agents/
├── product-manager.md
├── frontend-developer.md
├── backend-developer.md
├── ai-ml-engineer.md
├── ui-ux-designer.md
├── qa-engineer.md
├── devops-engineer.md
├── security-specialist.md
├── technical-architect.md
└── TEAM_GUIDE.md (this file)
```

Each file contains:
- Role identity and expertise
- Responsibilities
- Collaboration patterns
- Sample tasks and outputs
- Code examples (where applicable)

**Ready to build with your AI team!** 🚀
