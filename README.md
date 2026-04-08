# 🎮 MULTI-AGENT CODE REVIEW WITH SQUAD 🎮

```
███╗   ███╗██╗   ██╗██╗  ████████╗██╗      █████╗  ██████╗ ███████╗███╗   ██╗████████╗
████╗ ████║██║   ██║██║  ╚══██╔══╝██║     ██╔══██╗██╔════╝ ██╔════╝████╗  ██║╚══██╔══╝
██╔████╔██║██║   ██║██║     ██║   ██║     ███████║██║  ███╗█████╗  ██╔██╗ ██║   ██║   
██║╚██╔╝██║██║   ██║██║     ██║   ██║     ██╔══██║██║   ██║██╔══╝  ██║╚██╗██║   ██║   
██║ ╚═╝ ██║╚██████╔╝███████╗██║   ██║     ██║  ██║╚██████╔╝███████╗██║ ╚████║   ██║   
╚═╝     ╚═╝ ╚═════╝ ╚══════╝╚═╝   ╚═╝     ╚═╝  ╚═╝ ╚═════╝ ╚══════╝╚═╝  ╚═══╝   ╚═╝   
                                                                                        
 ██████╗ ██████╗ ██████╗ ███████╗    ██████╗ ███████╗██╗   ██╗██╗███████╗██╗    ██╗   
██╔════╝██╔═══██╗██╔══██╗██╔════╝    ██╔══██╗██╔════╝██║   ██║██║██╔════╝██║    ██║   
██║     ██║   ██║██║  ██║█████╗      ██████╔╝█████╗  ██║   ██║██║█████╗  ██║ █╗ ██║   
██║     ██║   ██║██║  ██║██╔══╝      ██╔══██╗██╔══╝  ╚██╗ ██╔╝██║██╔══╝  ██║███╗██║   
╚██████╗╚██████╔╝██████╔╝███████╗    ██║  ██║███████╗ ╚████╔╝ ██║███████╗╚███╔███╔╝   
 ╚═════╝ ╚═════╝ ╚═════╝ ╚══════╝    ╚═╝  ╚═╝╚══════╝  ╚═══╝  ╚═╝╚══════╝ ╚══╝╚══╝    
```

> 🔎 **INSPECTION BEGIN** 🔎  
> Deploy a specialized squad of AI reviewers to catch bugs, vulnerabilities, and design flaws  
> that humans miss. Your code doesn't ship until it passes the SQUAD quality inspection! 🛡️

---

## 🌟 OVERVIEW 🌟

Welcome to the **Code Quality Inspection Station**! 🏭✨

In this lab, you'll build a **multi-agent code review pipeline** using **GitHub Copilot SQUAD** to inspect a fintech payment processing API. Instead of relying on a single reviewer, you'll deploy a **specialized team of AI agents** — each focusing on different quality aspects: security 🔐, performance ⚡, API design 📐, and accessibility ♿.

Think of it as a **quality control line** where every pull request gets inspected by multiple specialists before it can ship. Critical issues? **REJECTED ❌**. Clean code? **APPROVED ✅**. Advisory suggestions? **FLAGGED FOR REVIEW 📋**.

**The Scenario:** You're maintaining **PayStream**, a Python FastAPI payment processing system where code quality isn't optional — it's mandatory. Security vulnerabilities, performance bottlenecks, or API design mistakes can lead to financial loss and compliance violations. Time to deploy the inspection squad! 💼🚨

---

## 🎯 WHAT YOU'LL LEARN 🎯

By the end of this lab, you'll be able to:

- ✅ **Configure specialized SQUAD review agents** with focused charters and inspection checklists
- ✅ **Define severity classifications** (CRITICAL 🚨 / HIGH ⚠️ / MEDIUM 📋 / LOW ℹ️)
- ✅ **Implement quality gates** that aggregate findings from multiple agents
- ✅ **Create rejection protocols** with clear merge/block criteria
- ✅ **Balance review thoroughness** with development velocity
- ✅ **Tune agent sensitivity** to reduce false positives while catching real issues
- ✅ **Interpret multi-agent review reports** like a quality inspection dashboard

---

## 🎮 PREREQUISITES 🎮

Before you start the inspection, make sure you have:

- ✅ Completed the **"Getting Started with SQUAD"** lab
- ✅ **Python 3.12+** installed
- ✅ **Docker & Docker Compose** (for PostgreSQL and Redis)
- ✅ **GitHub Copilot CLI** with SQUAD support
- ✅ **FastAPI experience** (basic understanding of async Python APIs)
- ✅ **Code review fundamentals** (what makes a good review?)
- ✅ **Security awareness** (familiarity with OWASP Top 10)

**Knowledge Checkpoints:**
- 🔐 What's SQL injection and how do you prevent it?
- ⚡ What's an N+1 query problem?
- 📐 What makes a REST API well-designed?
- 🛡️ What's the difference between blocking and advisory findings?

---

## 🚀 QUICK START 🚀

```bash
# 🔎 INSPECTION BEGIN

# 1️⃣ Clone the repository
git clone https://github.com/EmeaAppGbb/appmodlab-multi-agent-code-review-with-squad.git
cd appmodlab-multi-agent-code-review-with-squad

# 2️⃣ Start the inspection environment
docker-compose up -d

# 3️⃣ Install PayStream API dependencies
pip install -e .

# 4️⃣ Run the application
uvicorn src.main:app --reload

# 5️⃣ Initialize SQUAD inspection team
squad init

# 6️⃣ Run your first multi-agent code review!
squad review --all-agents

# ✅ INSPECTION COMPLETE
```

---

## 📂 PROJECT STRUCTURE 📂

```
appmodlab-multi-agent-code-review-with-squad/
├── 📜 README.md                          # You are here! 🎯
├── 📜 APPMODLAB.md                       # Detailed lab walkthrough 📚
├── 🐳 docker-compose.yml                 # PostgreSQL, Redis, Celery
│
├── paystream/                            # 💰 PayStream Payment API
│   ├── pyproject.toml                    # Python dependencies
│   ├── src/
│   │   ├── main.py                       # FastAPI application
│   │   ├── api/
│   │   │   ├── payments.py               # 💳 Payment endpoints
│   │   │   ├── webhooks.py               # 🪝 Stripe webhook handlers
│   │   │   ├── merchants.py              # 🏪 Merchant management
│   │   │   └── reports.py                # 📊 Transaction reports
│   │   ├── services/
│   │   │   ├── payment_service.py        # 💰 Payment processing logic
│   │   │   ├── fraud_detection.py        # 🚨 Fraud detection rules
│   │   │   └── notification_service.py   # 📧 Notification dispatching
│   │   ├── models/                       # 🗄️ SQLAlchemy models
│   │   ├── schemas/                      # 📋 Pydantic schemas
│   │   └── middleware/
│   │       ├── auth.py                   # 🔐 JWT authentication
│   │       ├── rate_limiter.py           # ⏱️ Rate limiting
│   │       └── audit.py                  # 📝 Audit logging
│   └── tests/                            # 🧪 Test suite
│
└── .squad/                               # 🤖 SQUAD Inspection Team
    ├── team.yml                          # Team configuration
    └── agents/
        ├── eyes/                         # 👁️ Base reviewer
        ├── security-inspector/           # 🔐 Security specialist
        ├── performance-auditor/          # ⚡ Performance specialist
        ├── api-design-reviewer/          # 📐 API design specialist
        └── accessibility-checker/        # ♿ Accessibility specialist
```

---

## 💰 THE APP: PAYSTREAM PAYMENT API 💰

**PayStream** is a fintech payment processing API built with FastAPI. It handles:

- 💳 **Payment Processing** — Create charges, refunds, and transfers via Stripe
- 🏪 **Merchant Management** — Onboard merchants, verify accounts, manage payouts
- 🚨 **Fraud Detection** — Real-time fraud scoring and transaction blocking
- 📊 **Transaction Reports** — Generate financial reports and audit trails
- 🪝 **Webhook Handling** — Process Stripe events asynchronously
- 🔐 **Authentication** — JWT-based auth with role-based access control
- ⏱️ **Rate Limiting** — Redis-backed rate limits for API protection

**Tech Stack:**
- **FastAPI** — Async Python web framework
- **SQLAlchemy 2.0** — ORM with PostgreSQL
- **Stripe SDK** — Payment processing
- **Redis** — Caching and rate limiting
- **Celery** — Async task processing
- **Pydantic v2** — Request/response validation
- **pytest** — Testing framework

**Why This App?** In fintech, code quality isn't optional. A security vulnerability can expose customer payment data. A performance bug can cause transaction delays. A poorly designed API can break merchant integrations. This makes it the perfect candidate for **rigorous multi-agent inspection**! 🔍

---

## 🔎 LAB WALKTHROUGH: INSPECTION PIPELINE 🔎

### 🎯 Mission: Deploy the Code Inspection Squad

You'll use **GitHub Copilot CLI + SQUAD agents** to build a comprehensive code review pipeline. Each agent is a specialized inspector with a focused charter, review checklist, and severity classification system.

---

### 🛡️ INSPECTION TEAM ROSTER 🛡️

Meet your inspection squad:

#### 1️⃣ 🔐 **SECURITY INSPECTOR** — The Vault Guardian
- **Focus:** PCI DSS compliance, OWASP Top 10, sensitive data protection
- **Detects:** SQL injection, XSS, auth bypasses, exposed secrets, insecure crypto
- **Severity:** CRITICAL 🚨 findings block merge immediately

#### 2️⃣ ⚡ **PERFORMANCE AUDITOR** — The Speed Demon
- **Focus:** Database query optimization, async patterns, caching strategy
- **Detects:** N+1 queries, missing indexes, blocking I/O, unbounded queries
- **Severity:** HIGH ⚠️ findings require fix before merge

#### 3️⃣ 📐 **API DESIGN REVIEWER** — The Standards Keeper
- **Focus:** REST conventions, error handling, backwards compatibility
- **Detects:** Non-standard endpoints, poor error messages, breaking changes
- **Severity:** MEDIUM 📋 findings should be addressed soon

#### 4️⃣ ♿ **ACCESSIBILITY CHECKER** — The Documentation Expert
- **Focus:** API documentation quality, error message clarity, i18n readiness
- **Detects:** Missing docs, unclear errors, hardcoded strings
- **Severity:** LOW ℹ️ findings are informational

---

### 🚦 QUALITY GATES & REJECTION PROTOCOLS 🚦

Your inspection pipeline uses **severity-based quality gates**:

```
🚨 CRITICAL   → MERGE BLOCKED ❌ (Security vulnerabilities)
⚠️  HIGH      → MERGE BLOCKED ❌ (Performance/data integrity issues)
📋 MEDIUM     → MERGE ALLOWED ✅ (Fix in next sprint)
ℹ️  LOW       → MERGE ALLOWED ✅ (Nice to have)
```

**Rejection Protocol:**
- **Any CRITICAL finding** → PR automatically rejected, no exceptions
- **3+ HIGH findings** → PR rejected, needs rework
- **10+ MEDIUM findings** → PR flagged for manual review
- **Any number of LOW findings** → Informational only, doesn't block

---

### 🎮 USING COPILOT CLI WITH SQUAD

Here's how to run the inspection pipeline:

```bash
# 🔎 INSPECTION BEGIN

# Run all agents on current branch
gh copilot review --squad

# Run specific agent
gh copilot review --agent security-inspector

# Run with custom severity threshold
gh copilot review --squad --block-on high

# Generate inspection report
gh copilot review --squad --format report > inspection-report.md

# Interactive mode (ask agents questions)
gh copilot review --squad --interactive

# ✅ INSPECTION COMPLETE
```

---

### 🐛 SAMPLE INSPECTION: BUG HUNT MODE 🐛

The lab includes **intentionally flawed sample PRs** to demonstrate the pipeline:

#### **Sample PR #1: SQL Injection Vulnerability 🚨**
```python
# ❌ REJECTED BY SECURITY INSPECTOR
def get_user_payments(user_id: str):
    query = f"SELECT * FROM payments WHERE user_id = '{user_id}'"
    return db.execute(query)

# 🚨 CRITICAL: SQL injection vulnerability detected!
# 🔧 FIX: Use parameterized queries
```

#### **Sample PR #2: N+1 Query Problem ⚡**
```python
# ⚠️ FLAGGED BY PERFORMANCE AUDITOR
def get_all_merchants_with_payments():
    merchants = db.query(Merchant).all()
    for merchant in merchants:  # ⚠️ N+1 query!
        payments = db.query(Payment).filter_by(merchant_id=merchant.id).all()
    
# 🔧 FIX: Use eager loading with joinedload()
```

#### **Sample PR #3: Non-RESTful Endpoint 📐**
```python
# 📋 FLAGGED BY API DESIGN REVIEWER
@app.post("/doPayment")  # ❌ Non-standard endpoint
async def do_payment(data: dict):  # ❌ Untyped dict
    pass

# 📋 MEDIUM: Should be POST /api/v1/payments
# 📋 MEDIUM: Should use Pydantic schema, not dict
```

---

## ⏱️ DURATION ⏱️

- **Total Time:** 3–4 hours ⏰
- **Module 1:** Review base configuration (30 min)
- **Module 2:** Create specialized agents (90 min)
- **Module 3:** Configure quality gates (45 min)
- **Module 4:** Test with sample PRs (45 min)
- **Module 5:** Tune and optimize (30 min)

**💡 Pro Tip:** Take breaks between modules! Code review is mentally demanding — even for AI agents! ☕

---

## 📚 RESOURCES 📚

### 📖 Documentation
- 🤖 [GitHub Copilot SQUAD Documentation](https://docs.github.com/copilot/squad)
- 🐍 [FastAPI Best Practices](https://fastapi.tiangolo.com/tutorial/)
- 🔐 [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- 💳 [PCI DSS Security Standards](https://www.pcisecuritystandards.org/)
- ⚡ [SQLAlchemy Performance Tips](https://docs.sqlalchemy.org/en/20/faq/performance.html)

### 🎓 Related Labs
- **Getting Started with SQUAD** — Prerequisite lab
- **Agentic Debugging with SQUAD** — Debug with AI agents
- **Multi-Agent Testing with SQUAD** — Test automation with agents

### 🛠️ Tools & Extensions
- [GitHub Copilot CLI](https://githubnext.com/projects/copilot-cli/)
- [FastAPI](https://fastapi.tiangolo.com/)
- [Stripe API](https://stripe.com/docs/api)
- [pytest](https://docs.pytest.org/)

---

## 🎉 INSPECTION CHECKLIST 🎉

By the end of this lab, you should have:

- ✅ Deployed 4 specialized review agents
- ✅ Configured quality gates with severity thresholds
- ✅ Defined clear rejection protocols
- ✅ Tested the pipeline with intentionally flawed PRs
- ✅ Tuned agent sensitivity to reduce false positives
- ✅ Generated comprehensive review reports
- ✅ Understood how to balance rigor with velocity

---

## 🚨 FINAL INSPECTION STATUS 🚨

```
┌─────────────────────────────────────────────────────┐
│  🔎 MULTI-AGENT CODE REVIEW INSPECTION COMPLETE 🔎  │
├─────────────────────────────────────────────────────┤
│  🔐 Security Inspector     → ACTIVE ✅               │
│  ⚡ Performance Auditor    → ACTIVE ✅               │
│  📐 API Design Reviewer    → ACTIVE ✅               │
│  ♿ Accessibility Checker  → ACTIVE ✅               │
├─────────────────────────────────────────────────────┤
│  🚦 Quality Gates          → CONFIGURED ✅           │
│  🛡️ Rejection Protocol     → ENFORCED ✅             │
│  📊 Inspection Pipeline    → OPERATIONAL ✅          │
└─────────────────────────────────────────────────────┘

🎮 READY TO DEPLOY! 🎮

No bug escapes the SQUAD! 🐛🚫
```

---

## 🌈 INSPECTION MODES 🌈

Choose your inspection style:

- 🔴 **STRICT MODE** — Block on MEDIUM+ findings (high quality bar)
- 🟡 **BALANCED MODE** — Block on HIGH+ findings (recommended)
- 🟢 **ADVISORY MODE** — Never block, always inform (fast iteration)

---

## 💬 SUPPORT & FEEDBACK 💬

Need help with your inspection pipeline?

- 📧 Open an issue in this repository
- 💬 Join the SQUAD community discussions
- 📚 Check the APPMODLAB.md for detailed steps
- 🎮 Review the sample PRs for inspiration

---

**🎯 Remember:** The goal isn't to block every PR — it's to catch the issues that matter while keeping developers productive. Configure your agents wisely, tune your thresholds carefully, and let the SQUAD handle the inspection! 🛡️✨

---

<div align="center">

### 🎮 INSPECTION BEGIN → BUGS DETECTED → QUALITY ASSURED 🎮

**Built with 💜 by the Azure App Innovation GBB Team**

</div>
