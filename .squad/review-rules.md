# Review Rules

> Policies governing automated code review for the PayStream fintech payment API.
> These rules are enforced by the Squad coordinator across all three reviewer agents:
> **SecurityGuard**, **PerformanceOptimizer**, and **APIArchitect**.

---

## Rejection Protocol

### What Blocks a PR

A pull request is **blocked from merge** when any of the following conditions are true:

| Condition | Reason |
|-----------|--------|
| Any gate reports **critical** findings | Critical issues represent security vulnerabilities, data-loss risks, or broken API contracts that must never reach production. |
| Overall quality score **< 60** | A score below 60 indicates systemic issues across multiple review dimensions. |
| Security gate exceeds **2 high** findings | High-severity security issues in a fintech API carry unacceptable risk. |
| Performance gate exceeds **0 critical** findings | Critical performance issues (e.g., N+1 queries on payment paths) cause production incidents. |
| API design gate exceeds **0 critical** findings | Critical API issues break consumer contracts. |

### What Triggers a Warning

A pull request is **approved with warnings** when:

- Overall quality score is **≥ 60 and < 75** with no critical findings.
- Performance gate has **> 5 high** findings (but zero critical).
- API design gate has **> 3 high** findings (but zero critical).

Warnings are non-blocking but are surfaced in the PR review summary. Authors are expected to address them before the next release cycle.

### What Gets Auto-Approved

A pull request is **auto-approved** (no human review required) when all of the following are true:

- Overall quality score is **> 90**.
- **Zero critical** findings across all gates.
- **Zero high** findings across all gates.

Auto-approved PRs are still logged for audit purposes.

---

## Escalation Rules

### When to Escalate to Human Reviewers

The automated review system escalates to a human reviewer when:

| Trigger | Escalation Target |
|---------|-------------------|
| Agent flags a finding it cannot classify with confidence (ambiguous severity) | Team lead or senior engineer |
| PR modifies authentication, authorization, or encryption logic | Security team lead — mandatory human sign-off |
| PR changes payment processing, settlement, or ledger code | Fintech domain expert — mandatory human sign-off |
| Two or more agents disagree on severity for the same finding (see Conflict Resolution) | Team lead arbitrates |
| Author disputes an automated rejection and requests override | Two approving human reviewers required |
| Quality score is between 55–60 (borderline rejection) | Team lead for final decision |

Escalations are tracked in `.squad/decisions/` with timestamps, rationale, and resolution.

---

## Override Procedures

### How to Override an Automated Rejection

Automated rejections can be overridden through the following process:

1. **Author requests override** — Add a comment to the PR with the tag `[override-request]` and a written justification explaining why the flagged finding is a false positive or an accepted risk.

2. **Two human reviewers approve** — At least two team members with write access must review the override request and approve the PR. One reviewer must have domain expertise relevant to the flagged gate (security, performance, or API design).

3. **Override is logged** — The Squad coordinator records the override in `.squad/decisions/` with:
   - Override timestamp
   - Original rejection reason and findings
   - Justification provided by the author
   - Names of the approving reviewers
   - Any conditions or follow-up actions (e.g., "fix in next sprint")

4. **Follow-up ticket created** — If the override accepts a known risk, a follow-up issue must be filed to track remediation.

> **Overrides are never silent.** Every override is auditable and visible in the decision log.

---

## Review SLA

| Metric | Target |
|--------|--------|
| **Total review time** | ≤ 5 minutes from trigger to posted review |
| **Per-agent timeout** | 100 seconds (with 1 retry on timeout) |
| **Agent execution order** | SecurityGuard → PerformanceOptimizer → APIArchitect (sequential) |
| **SLA breach action** | Post partial results with a note that review is incomplete; escalate to human reviewer |

If the 5-minute SLA is breached:
1. Post whatever results have completed so far.
2. Mark the review as `incomplete` in the PR status.
3. Notify the team channel and escalate to a human reviewer for the remaining gates.

---

## Conflict Resolution

### When Agents Disagree on Severity

When two or more agents flag the same code location but assign different severity levels:

1. **Highest severity wins** — The most severe classification is used for the quality score calculation and gate evaluation. Safety-first principle: in a fintech system, we err on the side of caution.

2. **Disagreement is surfaced** — The review summary includes a "Conflicts" section listing:
   - The code location in question
   - Each agent's classification and reasoning
   - The resolved severity (highest)

3. **Escalation if needed** — If the severity disagreement spans critical vs. low (a 2+ level gap), the finding is escalated to a human reviewer for final classification (see Escalation Rules).

4. **Feedback loop** — Conflict patterns are logged in `.squad/decisions/` and reviewed during retrospectives to improve agent calibration over time.
