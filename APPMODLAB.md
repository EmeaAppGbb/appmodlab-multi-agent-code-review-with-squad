---
title: "Multi-Agent Code Review with SQUAD"
description: "Comprehensive code review pipeline with specialized SQUAD agents and quality gates"
authors: ["marconsilva"]
category: "Agentic Software Development"
industry: "Financial Services"
services: []
languages: ["Python"]
frameworks: ["FastAPI", "SQLAlchemy", "PostgreSQL", "Redis", "Celery"]
modernizationTools: []
agenticTools: ["SQUAD"]
tags: ["code-review", "fintech", "payment-processing", "security", "quality-gates"]
extensions: ["github.copilot"]
thumbnail: "https://raw.githubusercontent.com/EmeaAppGbb/appmodlab-multi-agent-code-review-with-squad/main/assets/thumbnail-gpt-image.png"
video: ""
version: "1.0.0"
---

# Multi-Agent Code Review with SQUAD

## Overview

In this lab, you'll build a comprehensive multi-agent code review system using SQUAD for PayStream, a fintech payment processing API. You'll configure specialized review agents that focus on security, performance, API design, and accessibility—catching issues that human reviewers often miss.

The lab demonstrates how to balance automated review rigor with development velocity by configuring quality gates, severity thresholds, and rejection protocols.

## Lab Application: PayStream API

PayStream is a Python FastAPI payment processing system where code quality is critical. Security vulnerabilities, performance issues, or API design mistakes can have significant financial and compliance impact.

![Project Structure — PayStream fintech API layout with source code, Docker config, CI/CD workflow, and test suite](assets/screenshots/01-project-structure.png)

**Tech Stack:**
- Python 3.12 with FastAPI
- SQLAlchemy 2.0 with PostgreSQL
- Stripe SDK for payment processing
- Redis for rate limiting and caching
- Celery for async task processing
- Pydantic v2 for validation

The application runs as a four-service Docker Compose architecture with FastAPI, PostgreSQL 16, Redis 7, and a Celery worker.

![Docker Compose Architecture — Four-service stack: FastAPI app (port 8000), PostgreSQL 16, Redis 7, and Celery worker](assets/screenshots/02-docker-compose-architecture.png)

**Key Features:**
- Payment processing with Stripe integration
- Webhook handling for payment events
- Merchant management
- Transaction reporting
- Fraud detection
- Audit logging

## Intentional Issues (For Reviewers to Find)

The codebase contains intentional issues across multiple categories:

### Security Issues
- SQL injection vulnerabilities in merchant queries and webhooks
- API keys stored in plaintext
- Weak JWT secrets and long token expiration
- CORS configured to allow all origins
- Missing webhook signature verification
- Sensitive data exposure in error messages and logs
- No rate limiting on authentication attempts

![Security Issues — Intentional vulnerabilities: SQL injection, permissive CORS, and error exposure](assets/screenshots/03-security-issues.png)

### Performance Issues
- N+1 query problems when loading related data
- Missing database indexes on frequently queried columns
- Unbounded queries without pagination
- Inefficient aggregations in Python instead of SQL
- Synchronous webhook processing
- Float usage for currency (precision issues)
- No connection pooling configuration

### API Design Issues
- Inconsistent error response formats
- Missing pagination on list endpoints
- No idempotency keys for critical operations
- Different response structures across endpoints
- Missing input validation
- No API versioning
- Poor error messages

![Performance & API Design Issues — N+1 queries, unbounded result sets, and inconsistent error handling](assets/screenshots/04-performance-api-issues.png)

### Code Quality Issues
- Missing docstrings
- Incomplete test coverage
- No structured logging
- Missing retry mechanisms
- Hardcoded configuration values
- Dead code (unused functions)

## Step-by-Step Instructions

### Step 1: Explore Application

Begin by reviewing the PayStream project structure and source code to understand the codebase:

```bash
# Review project structure
ls -R src/
cat docker-compose.yml
cat pyproject.toml
cat src/main.py
cat src/api/merchants.py
cat src/api/payments.py
```

Tag: `step-01-explore-app`

### Step 2: Initialize Squad

Initialize the SQUAD framework in the repository:

```bash
npx @bradygaster/squad-cli init
```

This creates the `.squad/` directory with `team.md`, default agents (`scribe`, `ralph`), ceremonies, identity, skills, and GitHub workflows.

Tag: `step-02-initialize-squad`

### Step 3: Configure Reviewer Agents

Use GitHub Copilot CLI to create three specialized reviewer agents:

```bash
gh copilot -- -p 'Create three specialized reviewer agents in .squad/agents/: SecurityGuard (security/charter.md), PerformanceOptimizer (performance/charter.md), APIArchitect (api-design/charter.md). Each with severity classification, review checklist, and work style. Update team.md.' --allow-all-tools --yolo
```

This creates three agents with charters covering SQL injection, N+1 queries, REST conventions, and more. Each agent has a defined focus area, severity classification, and detection patterns.

Tag: `step-03-reviewer-agents`

### Step 4: Set Up Review Rules

Define quality gates, review rules, and ceremonies:

```bash
gh copilot -- -p 'Create .squad/quality-gates.yml with security/performance/api-design gates, weighted scoring, and rejection protocol. Create .squad/review-rules.md with escalation rules and override procedures. Update ceremonies.md with review ceremony.' --allow-all-tools --yolo
```

This defines: block on critical findings, warn on high findings, auto-approve above quality score 90. Weighted scoring: Security 40%, Performance 30%, API Design 20%, Code Quality 10%.

Tag: `step-04-review-rules`

### Step 5: Create Test PR for Review

Create a fraud detection module with intentional issues for the agents to review:

```bash
gh copilot -- -p 'Add src/api/fraud.py with intentional issues: SQL injection, missing auth, float currency, no pagination, inconsistent errors, PII logging. Update main.py to include router.' --allow-all-tools --yolo
```

This creates fraud detection endpoints with known vulnerabilities (SQL injection, missing authentication, float for currency, no pagination, inconsistent error formats, and PII logging).

Tag: `step-05-test-pr`

### Step 6: Run Multi-Agent Review

Execute the multi-agent code review across all API files:

```bash
gh copilot -- -p 'Review src/api/fraud.py, merchants.py, payments.py as SecurityGuard, PerformanceOptimizer, and APIArchitect. Provide structured findings with severity, line numbers, and quality scores.' --allow-all-tools --yolo
```

Results: All files **BLOCKED**. Quality scores: fraud.py = 16.5, merchants.py = 54.6, payments.py = 35.2.

![SQUAD Pipeline & Quality Gates — Four specialized review agents with severity-based rejection protocol and CI/CD workflow](assets/screenshots/05-squad-pipeline-quality-gates.png)

Tag: `step-06-multi-agent-review`

### Step 7: Handle Rejection & Revision

Fix all critical and high severity issues identified in the review:

```bash
gh copilot -- -p 'Fix all critical/high issues in fraud.py: SQL injection->ORM, add auth, add pagination, add idempotency key, use Decimal, use HTTPException, remove PII logging.' --allow-all-tools --yolo
```

All 7 critical/high issues resolved: SQL injection replaced with ORM queries, authentication added, pagination implemented, idempotency keys added, Decimal used for currency, HTTPException for errors, and PII logging removed.

Tag: `step-07-rejection-revision`

### Step 8: Quality Gates & Retrospective

Re-review the fixed code and create documentation:

```bash
gh copilot -- -p 'Re-review fixed fraud.py with all 3 agents. Create REVIEW_GUIDE.md. Update security charter with false positive reduction rules.' --allow-all-tools --yolo
```

Before: **BLOCKED** (score ~25). After: **WARNING** (score ~59). Created `REVIEW_GUIDE.md` with review process documentation and updated the security charter with false positive reduction rules.

Tag: `step-08-quality-gates`

## Key Concepts

### Specialized Review Agents

Each agent has:
- **Charter**: Specific focus area (security, performance, etc.)
- **Checklist**: What to review
- **Severity Classification**: How to categorize findings
- **Detection Patterns**: What to look for

### Quality Gates

Quality gates aggregate findings across agents:
- **Blocking gates**: Prevent merge
- **Warning gates**: Flag concerns but allow merge
- **Score-based gates**: Require minimum quality threshold

### Rejection Protocols

Clear criteria for what blocks vs. what advises:
- **Critical findings**: Always block
- **High severity**: Block if count exceeds threshold
- **Medium/Low**: Warn but allow merge
- **Quality score**: Block if below threshold

### Balancing Rigor and Velocity

Strategies for finding the right balance:
1. Start strict, gradually relax based on false positive rate
2. Different thresholds for different branches (main vs. feature)
3. Auto-approve trivial changes (docs, tests)
4. Escalation path for overrides

## Best Practices

1. **Start with One Agent**: Add agents incrementally
2. **Calibrate Thresholds**: Tune based on team tolerance
3. **Document Decisions**: Why certain findings are ignored
4. **Review the Reviewers**: Periodically audit agent effectiveness
5. **Fast Feedback**: Reviews should complete in < 2 minutes
6. **Actionable Findings**: Each finding should have clear fix
7. **Learn from Patterns**: Update checklists based on recurring issues

## Expected Outcomes

After completing this lab, you should be able to:

- Configure specialized SQUAD agents for your domain
- Define meaningful quality gates and rejection criteria
- Balance automated review strictness with team velocity
- Interpret multi-agent review results
- Tune agent sensitivity to reduce false positives
- Create a review process that catches real issues

## Troubleshooting

**Issue**: Too many false positives
**Solution**: Tune detection patterns, adjust severity levels, add exclusions

**Issue**: Agents missing obvious issues
**Solution**: Add specific patterns to checklists, review agent focus areas

**Issue**: Reviews taking too long
**Solution**: Reduce scope of each agent, optimize detection patterns, run in parallel

**Issue**: Quality score too harsh/lenient
**Solution**: Adjust severity weights, recalibrate scoring thresholds

## Additional Resources

- [SQUAD Documentation](https://github.com/squad-ai/docs)
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [FastAPI Best Practices](https://fastapi.tiangolo.com/tutorial/best-practices/)
- [SQLAlchemy Performance Tips](https://docs.sqlalchemy.org/en/20/faq/performance.html)

## Initial Application Screenshots

### Project Structure
The PayStream fintech API project layout showing source code, Docker configuration, CI/CD workflow, and test suite:

![Project Structure](assets/screenshots/01-project-structure.png)

### Docker Compose Architecture
Four-service architecture: FastAPI app (port 8000), PostgreSQL 16, Redis 7, and Celery worker:

![Docker Compose Architecture](assets/screenshots/02-docker-compose-architecture.png)

### Security Vulnerabilities (Intentional)
Sample issues the SQUAD Security Inspector is designed to catch — SQL injection, permissive CORS, and error exposure:

![Security Issues](assets/screenshots/03-security-issues.png)

### Performance & API Design Issues (Intentional)
N+1 queries, unbounded result sets, and inconsistent error handling patterns for the Performance Auditor and API Design Reviewer:

![Performance & API Design Issues](assets/screenshots/04-performance-api-issues.png)

### SQUAD Inspection Pipeline & Quality Gates
The four specialized review agents, severity-based rejection protocol, and CI/CD workflow configuration:

![SQUAD Pipeline & Quality Gates](assets/screenshots/05-squad-pipeline-quality-gates.png)

## Next Steps

- Explore "Advanced SQUAD Workflows" lab
- Try "Custom Review Agent Development" lab
- Implement SQUAD in your own projects
