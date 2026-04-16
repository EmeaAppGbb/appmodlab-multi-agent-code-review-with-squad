# Ceremonies

> Team meetings that happen before or after work. Each squad configures their own.

## Design Review

| Field | Value |
|-------|-------|
| **Trigger** | auto |
| **When** | before |
| **Condition** | multi-agent task involving 2+ agents modifying shared systems |
| **Facilitator** | lead |
| **Participants** | all-relevant |
| **Time budget** | focused |
| **Enabled** | ✅ yes |

**Agenda:**
1. Review the task and requirements
2. Agree on interfaces and contracts between components
3. Identify risks and edge cases
4. Assign action items

---

## Code Review

| Field | Value |
|-------|-------|
| **Trigger** | auto |
| **When** | before |
| **Condition** | pull request opened or updated |
| **Facilitator** | lead |
| **Participants** | SecurityGuard, PerformanceOptimizer, APIArchitect |
| **Time budget** | 5 minutes |
| **Enabled** | ✅ yes |

**Agenda:**
1. SecurityGuard reviews for SQL injection, auth issues, secrets exposure, and PCI DSS compliance
2. PerformanceOptimizer reviews for N+1 queries, async patterns, and currency precision
3. APIArchitect reviews for REST conventions, idempotency, and error formats
4. Compute weighted quality score (security 40%, performance 30%, API design 20%, code quality 10%)
5. Apply rejection protocol from [quality-gates.yml](quality-gates.yml) and [review-rules.md](review-rules.md)
6. Post consolidated review summary to the PR

---

## Retrospective

| Field | Value |
|-------|-------|
| **Trigger** | auto |
| **When** | after |
| **Condition** | build failure, test failure, or reviewer rejection |
| **Facilitator** | lead |
| **Participants** | all-involved |
| **Time budget** | focused |
| **Enabled** | ✅ yes |

**Agenda:**
1. What happened? (facts only)
2. Root cause analysis
3. What should change?
4. Action items for next iteration
