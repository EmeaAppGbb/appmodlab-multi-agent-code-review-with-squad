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
thumbnail: ""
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

### Step 1: Review Base Configuration

Start by examining the existing SQUAD setup:

```bash
# Switch to legacy branch
git checkout legacy

# Review the base Eyes agent configuration
cat .squad/team.yml
cat .squad/agents/eyes/config.yml
```

The base Eyes agent provides general code quality review but lacks specialized domain knowledge.

### Step 2: Create Security Review Agent

Create a specialized security reviewer:

```bash
git checkout step-1-security-agent
```

**Create `.squad/agents/security/config.yml`:**

```yaml
name: SecurityGuard
role: Security Reviewer
focus: Security vulnerabilities and PCI DSS compliance

checklist:
  - SQL injection prevention (parameterized queries)
  - XSS and CSRF protection
  - Authentication and authorization
  - Sensitive data protection (PII, API keys, secrets)
  - Input validation and sanitization
  - Secure password hashing
  - Rate limiting on critical endpoints
  - CORS configuration
  - Webhook signature verification
  - Error messages don't expose internals

severity_classification:
  critical:
    - SQL injection vulnerabilities
    - API keys or secrets in plaintext
    - Missing authentication on sensitive endpoints
    - Webhook signature verification bypassed
  high:
    - Weak JWT configuration
    - Missing rate limiting
    - Overly permissive CORS
    - Sensitive data in logs or error messages
  medium:
    - Missing input validation
    - Incomplete authorization checks
    - Weak password requirements
  low:
    - Security headers not set
    - Logging configuration issues

patterns_to_detect:
  sql_injection:
    - String interpolation in SQL queries
    - f-strings with user input in queries
    - .execute() with unparameterized strings
  
  secrets_exposure:
    - Plaintext API keys in database models
    - Default secrets in config
    - Credentials in error messages
  
  auth_bypass:
    - Endpoints without authentication decorators
    - Missing authorization checks
    - No token blacklist for logout
```

**Update `.squad/team.yml`:**

```yaml
agents:
  - name: eyes
    role: Base Code Reviewer
    config: agents/eyes/config.yml
  
  - name: security
    role: Security Reviewer
    config: agents/security/config.yml
```

Test the security agent:

```bash
# Create a sample PR with security issues
git checkout -b test/security-issues
# Make changes to introduce SQL injection
squad review --agent security
```

### Step 3: Create Performance Review Agent

```bash
git checkout step-2-performance-agent
```

**Create `.squad/agents/performance/config.yml`:**

```yaml
name: PerformanceOptimizer
role: Performance Reviewer
focus: Database queries, caching, and async operations

checklist:
  - N+1 query detection
  - Missing database indexes
  - Unbounded queries (no pagination)
  - Inefficient aggregations (Python vs SQL)
  - Proper use of async/await
  - Connection pooling configuration
  - Cache usage for expensive operations
  - Bulk operations instead of loops
  - Proper data types (Decimal for currency)

severity_classification:
  critical:
    - Unbounded queries that could return millions of rows
    - N+1 queries in high-traffic endpoints
  high:
    - Missing indexes on frequently queried columns
    - Synchronous processing in webhooks
    - Float for currency values
  medium:
    - Inefficient aggregations
    - Missing connection pooling
    - No caching strategy
  low:
    - Missing async/await opportunities
    - Suboptimal query structure

detection_patterns:
  n_plus_one:
    - Loop over relationship without eager loading
    - Multiple queries in iteration
    - Missing joinedload() or selectinload()
  
  unbounded_query:
    - .all() without .limit()
    - No pagination parameters
    - Large dataset processing in memory
  
  float_currency:
    - Column(Float) for amount fields
    - float type in Pydantic models for money
```

### Step 4: Create API Design Review Agent

```bash
git checkout step-3-api-design-agent
```

**Create `.squad/agents/api-design/config.yml`:**

```yaml
name: APIArchitect
role: API Design Reviewer
focus: REST conventions, consistency, and developer experience

checklist:
  - Consistent error response format
  - Proper HTTP status codes
  - Pagination on list endpoints
  - Idempotency for non-idempotent operations
  - Resource naming conventions
  - API versioning
  - Request/response validation
  - Clear error messages
  - Consistent date/time formats
  - Proper use of HTTP methods

severity_classification:
  critical:
    - Breaking API changes without versioning
    - Missing idempotency on critical operations (payments, refunds)
  high:
    - Inconsistent error formats
    - Wrong HTTP status codes
    - Missing pagination on large datasets
  medium:
    - Unclear error messages
    - Inconsistent response structures
    - Missing validation
  low:
    - Style inconsistencies
    - Missing optional fields
    - Documentation gaps

standards:
  error_format:
    required_fields: [error, message, status_code]
    optional_fields: [details, timestamp, request_id]
  
  pagination:
    required_params: [page, per_page]
    response_meta: [total, page, per_page, pages]
  
  http_status_codes:
    - 200: Success
    - 201: Created
    - 400: Bad Request (validation)
    - 401: Unauthorized
    - 403: Forbidden
    - 404: Not Found
    - 409: Conflict
    - 422: Unprocessable Entity
    - 429: Too Many Requests
    - 500: Internal Server Error
```

### Step 5: Configure Quality Gates

The SQUAD pipeline brings together all specialized agents with severity-based rejection protocols and CI/CD integration.

![SQUAD Pipeline & Quality Gates — Four specialized review agents with severity-based rejection protocol and CI/CD workflow](assets/screenshots/05-squad-pipeline-quality-gates.png)

```bash
git checkout step-4-quality-gates
```

**Create `.squad/quality-gates.yml`:**

```yaml
version: 1.0

gates:
  security_gate:
    description: Blocks merge if critical security issues found
    rules:
      - agent: security
        severity: critical
        max_findings: 0
        action: block
      
      - agent: security
        severity: high
        max_findings: 2
        action: block
  
  performance_gate:
    description: Blocks merge if critical performance issues found
    rules:
      - agent: performance
        severity: critical
        max_findings: 0
        action: block
      
      - agent: performance
        severity: high
        max_findings: 5
        action: warn
  
  api_design_gate:
    description: Ensures API consistency
    rules:
      - agent: api-design
        severity: critical
        max_findings: 0
        action: block
      
      - agent: api-design
        severity: high
        max_findings: 3
        action: warn

overall_quality_score:
  calculation: weighted_average
  weights:
    security: 0.4
    performance: 0.3
    api_design: 0.2
    code_quality: 0.1
  
  thresholds:
    excellent: 90
    good: 75
    acceptable: 60
    poor: 0

rejection_protocol:
  block_conditions:
    - Any critical findings from security agent
    - Any critical findings from performance agent
    - Any critical findings from api-design agent
    - Quality score below 60
  
  warn_conditions:
    - More than 5 high severity findings total
    - Quality score between 60-75
  
  auto_approve_conditions:
    - No critical or high findings
    - Quality score above 90
    - All automated tests passing
```

### Step 6: Test with Sample PRs

```bash
git checkout step-5-demonstration
```

Create sample PRs demonstrating the review pipeline:

**PR #1: SQL Injection Fix**
```bash
git checkout -b fix/sql-injection
# Fix the SQL injection in merchants.py
# Change: query = f"SELECT * FROM merchants WHERE id = {merchant_id}"
# To: merchant = db.query(Merchant).filter(Merchant.id == merchant_id).first()

squad review
# Expected: Security agent approves, quality score increases
```

**PR #2: Add Pagination**
```bash
git checkout -b feature/add-pagination
# Add pagination to list_payments endpoint

squad review
# Expected: API design agent notes improvement, performance agent approves
```

**PR #3: Fix N+1 Query**
```bash
git checkout -b perf/fix-n-plus-one
# Add eager loading to merchant stats endpoint

squad review
# Expected: Performance agent approves, quality score increases
```

### Step 7: Tune Agent Sensitivity

Based on review results, adjust severity levels and detection patterns to reduce false positives:

```yaml
# In security/config.yml
tuning:
  false_positive_reduction:
    - Ignore SQL injection warnings in test files
    - Allow developer API keys in .env.example
    - Skip CORS warnings for localhost in development
  
  custom_rules:
    - name: production_secrets
      pattern: "JWT_SECRET.*=.*default"
      severity: critical
      message: "Production must not use default JWT secret"
```

### Step 8: Document Review Process

Create `.squad/REVIEW_GUIDE.md`:

```markdown
# SQUAD Review Process Guide

## Understanding Review Results

Each PR receives reviews from multiple specialized agents:

1. **SecurityGuard**: Focuses on vulnerabilities and compliance
2. **PerformanceOptimizer**: Identifies query and scaling issues
3. **APIArchitect**: Ensures REST consistency and usability
4. **Eyes**: General code quality baseline

## Interpreting Severity Levels

- **Critical**: Must fix before merge (blocks PR)
- **High**: Should fix before merge (may block based on count)
- **Medium**: Address in this PR or create follow-up issue
- **Low**: Consider for future improvement
- **Info**: FYI, no action required

## Quality Score Breakdown

The overall quality score (0-100) is calculated as:
- Security: 40%
- Performance: 30%
- API Design: 20%
- Code Quality: 10%

## Merge Criteria

**Blocked if:**
- Any critical findings
- Quality score < 60
- More than 2 high severity security findings
- Failing automated tests

**Warning if:**
- Quality score 60-75
- More than 5 total high severity findings

**Auto-approved if:**
- No critical or high findings
- Quality score > 90
- All tests passing

## Handling False Positives

If an agent flags a false positive:
1. Add explanation in PR comments
2. Request reviewer override
3. Update agent configuration if pattern is common
```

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
