# PayStream API — Code Review Guide

> How the multi-agent code review process works for the PayStream fintech payment API.

---

## 1. Review Process Overview

Every pull request is reviewed by a squad of **three specialized AI agents**, each
examining the code from a different quality dimension. The agents run sequentially
and their findings are combined into a single quality score and verdict.

```
┌──────────────┐    ┌─────────────────────┐    ┌───────────────┐
│ SecurityGuard │ →  │ PerformanceOptimizer │ →  │ APIArchitect  │
│  (security)   │    │  (performance)       │    │ (API design)  │
└──────┬───────┘    └──────────┬────────────┘    └───────┬───────┘
       │                       │                         │
       └───────────┬───────────┘─────────────────────────┘
                   ▼
          ┌────────────────┐
          │ Quality Score  │  Weighted average of gate scores
          │ (0–100)        │
          └───────┬────────┘
                  ▼
          ┌────────────────┐
          │ Verdict        │  BLOCK / WARN / APPROVE / AUTO-APPROVE
          └────────────────┘
```

### Agent Responsibilities

| Agent | Focus | Weight |
|-------|-------|--------|
| **SecurityGuard** | SQL injection, auth, secrets, PCI DSS, input validation, CORS, rate limiting | 40% |
| **PerformanceOptimizer** | N+1 queries, pagination, async patterns, Decimal for currency, caching, indexes | 30% |
| **APIArchitect** | REST conventions, idempotency, error envelopes, HTTP status codes, versioning | 20% |
| *Code Quality* (baseline) | Readability, structure, test coverage, documentation | 10% |

### Execution Order

1. **SecurityGuard** runs first (security is the highest priority in fintech).
2. **PerformanceOptimizer** runs second.
3. **APIArchitect** runs third.
4. Results are consolidated into a single review summary.

Timeout per agent: **100 seconds** (1 retry on timeout).
Total review SLA: **≤ 5 minutes**.

---

## 2. Severity Levels

Each finding is classified into one of four severity levels. The meaning is
consistent across all agents, though the specific examples differ by domain.

| Level | Label | Meaning | PR Impact |
|-------|-------|---------|-----------|
| 🔴 | **Critical** | Exploitable vulnerability, data loss risk, broken API contract, or production-down scenario. Must be fixed before merge. | **Blocks merge** |
| 🟠 | **High** | Significant risk that could cause incidents under load, degrade security posture, or break consumers. Should be fixed before merge. | **Blocks merge** (above threshold) |
| 🟡 | **Medium** | Suboptimal pattern that increases technical debt or could cause issues at scale. Should be addressed before next release. | **Warning** |
| 🔵 | **Low** | Minor improvement opportunity. Nice to fix but not urgent. | **Informational** |

### Per-Gate Severity Thresholds

| Gate | Critical Max | High Max | Medium Max | Low Max |
|------|-------------|----------|------------|---------|
| Security | 0 (block) | 2 (block) | 10 (warn) | ∞ (info) |
| Performance | 0 (block) | 5 (warn) | 15 (info) | ∞ (info) |
| API Design | 0 (block) | 3 (warn) | 10 (info) | ∞ (info) |

---

## 3. Quality Score Calculation

The overall quality score is a **weighted average** of per-gate scores:

```
Overall Score = (Security × 0.40) + (Performance × 0.30) + (API Design × 0.20) + (Code Quality × 0.10)
```

Each gate score is on a **0–100 scale**, where:
- **100** = no findings
- Points are deducted per finding based on severity:
  - 🔴 Critical: −25 points each
  - 🟠 High: −10 points each
  - 🟡 Medium: −5 points each
  - 🔵 Low: −2 points each
- Minimum gate score is **0** (does not go negative).

### Score Labels

| Score Range | Label | Meaning |
|-------------|-------|---------|
| 90–100 | ✅ Excellent | Production-ready, minimal risk |
| 75–89 | 👍 Good | Solid quality, minor improvements possible |
| 60–74 | ⚠️ Acceptable | Functional but has notable issues |
| 0–59 | ❌ Poor | Significant issues must be addressed |

---

## 4. Merge Criteria

### Block (PR cannot merge)

A PR is **blocked** when ANY of these conditions are true:

- Any gate reports **≥ 1 critical** finding
- Overall quality score is **< 60**
- Security gate has **> 2 high** findings
- Performance gate has **> 0 critical** findings
- API Design gate has **> 0 critical** findings

### Warn (PR approved with warnings)

A PR receives **warnings** when:

- Overall quality score is **≥ 60 and < 75** with no critical findings
- Performance gate has **> 5 high** findings (but zero critical)
- API Design gate has **> 3 high** findings (but zero critical)

Warnings are non-blocking. Authors should address them before the next release.

### Approve (standard)

A PR is **approved** when:

- Overall quality score is **≥ 75**
- No critical findings across any gate
- No gate-specific threshold violations

### Auto-Approve (no human review needed)

A PR is **auto-approved** when ALL of these are true:

- Overall quality score is **> 90**
- **Zero** critical findings across all gates
- **Zero** high findings across all gates

Auto-approved PRs are still logged for audit.

---

## 5. Handling False Positives

### When a Finding Is a False Positive

Not every finding is a real issue. False positives can occur when:

- The agent lacks full context (e.g., a security middleware exists but isn't visible in the reviewed file)
- A pattern is flagged in non-production code (tests, examples, dev config)
- A tradeoff was made intentionally and documented

### Override Process

1. **Author requests override** — Add a PR comment with `[override-request]` and a
   written justification.
2. **Two human reviewers approve** — At least two team members review the request.
   One must have domain expertise for the flagged gate.
3. **Override is logged** — Recorded in `.squad/decisions/` with timestamp,
   original rejection, justification, approver names, and any follow-up actions.
4. **Follow-up ticket** — If the override accepts a known risk, a tracking issue
   must be filed.

### Known False Positive Patterns

The following patterns are pre-configured to reduce noise:

| Pattern | Scope | Reason |
|---------|-------|--------|
| SQL injection warnings | `tests/**` | Test files often use raw SQL for fixtures/setup |
| API key references | `.env.example` | Example files contain placeholder keys, not real secrets |
| CORS wildcard warnings | `localhost` origins in dev config | Development-only; production config uses explicit allowlist |
| Missing rate limiting | Test endpoints | Test-only routes don't need rate limiting |

### Disputing a Finding

If you believe a finding is incorrect:

1. Check the agent's charter for the exact rule that triggered it.
2. If context was missing, add a code comment explaining the design decision.
3. If the finding is genuinely wrong, request an override with evidence.
4. Report persistent false positives to the team so agent tuning rules can be added.

---

## 6. Lessons Learned — `fraud.py` Review Cycle

### What Happened

The initial `src/api/fraud.py` was submitted with **intentional security and
design issues** as part of a review process demonstration. The multi-agent review
correctly identified all critical problems.

### Original Findings (Before Fix)

| Agent | Finding | Severity |
|-------|---------|----------|
| SecurityGuard | SQL injection via string interpolation (2 instances) | 🔴 Critical |
| SecurityGuard | No authentication on fraud check endpoint | 🔴 Critical |
| SecurityGuard | Logging sensitive data (email, amounts) | 🟠 High |
| SecurityGuard | Sensitive data (customer_email) in response | 🟠 High |
| PerformanceOptimizer | Unbounded query — no LIMIT/OFFSET | 🔴 Critical |
| PerformanceOptimizer | Float used for monetary calculations | 🟠 High |
| PerformanceOptimizer | Float in response serialization | 🟠 High |
| APIArchitect | No idempotency key on state-changing POST | 🔴 Critical |
| APIArchitect | Inconsistent error format (dict vs HTTPException) | 🟠 High |
| APIArchitect | No pagination on collection endpoint | 🟠 High |

**Original verdict:** ❌ **BLOCKED** — 4 critical findings, score ~25/100.

### What Was Fixed

All 10 original findings were addressed:

- ✅ SQL injection → ORM parameterized queries
- ✅ Authentication → `Depends(get_current_user)` on both endpoints
- ✅ PII logging → Only payment_id and score logged
- ✅ PII in response → customer_email removed
- ✅ Unbounded query → Proper pagination with LIMIT/OFFSET
- ✅ Float arithmetic → Decimal throughout
- ✅ Float serialization → `str(Decimal(...))` for amounts
- ✅ Idempotency → Idempotency-Key header support added
- ✅ Error format → HTTPException used consistently
- ✅ Pagination → page/per_page with SQL COUNT

### Post-Fix Re-Review Scores

| Agent | Before | After | Change |
|-------|--------|-------|--------|
| SecurityGuard | ~20 | 62 | +42 |
| PerformanceOptimizer | ~30 | 62 | +32 |
| APIArchitect | ~25 | 50 | +25 |
| **Weighted Overall** | **~25** | **~59** | **+34** |

### Key Takeaways

1. **Fix the criticals first.** The biggest score jump came from eliminating SQL
   injection and adding authentication. Always prioritize critical findings.

2. **Idempotency needs infrastructure, not just code.** The in-memory dict for
   idempotency keys was flagged as critical by APIArchitect because it doesn't
   survive restarts or scale across workers. Idempotency in fintech requires a
   durable store (Redis/DB).

3. **Authorization ≠ Authentication.** Adding `get_current_user` solved the
   authentication gap but introduced an IDOR risk — any authenticated user can
   access any payment. Authorization scoping is a separate concern.

4. **Async + sync ORM is a hidden performance issue.** Using `async def` with
   synchronous SQLAlchemy blocks the event loop. Either use `AsyncSession` or
   drop the `async` to let FastAPI auto-threadpool.

5. **Response contracts matter.** Both endpoints return raw dicts with no
   `response_model`. This means the OpenAPI spec is incomplete and consumers
   have no guaranteed schema.

6. **Multi-agent review catches cross-cutting issues.** No single reviewer would
   have caught all 10+ issues. The security agent focused on injection, the
   performance agent on Decimal precision, and the API agent on idempotency.
   Together they provided comprehensive coverage.

---

## Quick Reference

```
Score ≥ 90, 0 critical, 0 high  →  ✅ AUTO-APPROVE
Score ≥ 75, 0 critical          →  👍 APPROVE
Score ≥ 60, 0 critical          →  ⚠️ WARN (approved with warnings)
Score < 60 OR any critical      →  ❌ BLOCK
```
