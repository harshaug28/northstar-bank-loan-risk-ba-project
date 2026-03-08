# Use Cases & User Stories
## NorthStar Bank — Loan Default Risk Scoring System

**Project:** Loan Default Risk Scoring System  
**Author:** [Your Name] — Business Analyst  
**Version:** 1.0 | March 2026  
**Note:** This document is part of a student BA portfolio project. NorthStar Bank is fictional.

---

## 📖 What is a User Story?

A **User Story** is a simple, plain-English description of a feature written from the perspective of the person who will use it. It follows this format:

> **As a** [type of user], **I want to** [do something], **so that** [I get some benefit].

Each story includes **Acceptance Criteria** — the specific conditions that must be true for the story to be considered "done."

---

## 🗂️ Epic Overview

| Epic | Description | Stories |
|------|-------------|---------|
| Epic 1 | Loan Risk Scoring | US-01 to US-04 |
| Epic 2 | Approval Workflow | US-05 to US-07 |
| Epic 3 | Portfolio Monitoring | US-08 to US-09 |
| Epic 4 | Reporting & Analytics | US-10 to US-11 |

---

## Epic 1: Loan Risk Scoring

### User Story US-01 — View Risk Score on Application
**As a** Credit Officer,  
**I want to** see a risk score and risk tier (Low / Medium / High) automatically calculated when I open a loan application,  
**So that** I can make a faster, more consistent lending decision.

**Acceptance Criteria:**
- [ ] A risk score between 0 and 100 is displayed on every loan application page
- [ ] Score is colour-coded: Green (Low 0–39), Amber (Medium 40–69), Red (High 70–100)
- [ ] Score is calculated within 3 seconds of the page loading
- [ ] Score is visible without needing to scroll down

**Priority:** Must Have | **Estimated Effort:** 8 story points | **Sprint:** 1

---

### User Story US-02 — Understand Why the Score Was Given
**As a** Credit Officer,  
**I want to** see the top 3 reasons that contributed to an applicant's risk score, written in plain English,  
**So that** I understand the risk profile and can have an informed conversation with the applicant if needed.

**Acceptance Criteria:**
- [ ] Top 3 risk factors displayed below the risk score
- [ ] Factors written in plain English (NOT technical variable names)
  - ✅ Good: "Debt-to-income ratio is 52% — above the recommended maximum of 40%"
  - ❌ Bad: "DTI_RATIO feature SHAP value = 0.43"
- [ ] Each factor includes the actual value vs. the benchmark value
- [ ] Factors are listed in order from most to least impactful

**Priority:** Must Have | **Effort:** 5 points | **Sprint:** 1

---

### User Story US-03 — Override System Recommendation
**As a** Credit Officer,  
**I want to** be able to override the system's recommendation (approve a declined application, or decline an approved one) with a written reason,  
**So that** I can apply my professional judgment and account for circumstances the model may not capture (e.g., a trusted long-term customer, a documented one-time hardship).

**Acceptance Criteria:**
- [ ] An "Override" button is available on every application
- [ ] When override is clicked, a text field appears requiring a reason (minimum 50 characters)
- [ ] Override cannot be submitted without a reason
- [ ] Override is logged in the audit trail with: officer ID, timestamp, original recommendation, new decision, reason text
- [ ] Overrides of High-risk applications trigger a notification to the senior credit officer

**Priority:** Must Have | **Effort:** 5 points | **Sprint:** 2

---

### User Story US-04 — Re-score After Data Change
**As a** Credit Officer,  
**I want** the risk score to automatically update when I change or correct applicant information,  
**So that** the score always reflects the most current and accurate data.

**Acceptance Criteria:**
- [ ] Any change to the application fields triggers an automatic recalculation
- [ ] New score displayed within 5 seconds
- [ ] A change log is maintained showing what was changed, by whom, and when

**Priority:** Should Have | **Effort:** 3 points | **Sprint:** 2

---

## Epic 2: Approval Workflow

### User Story US-05 — Auto-Approve Low-Risk Applications
**As a** Credit Officer,  
**I want** low-risk loan applications (score 0–39) to be automatically approved and the applicant notified,  
**So that** I can focus my time on reviewing medium and high-risk cases that actually need human judgment.

**Acceptance Criteria:**
- [ ] Applications scoring 0–39 are automatically approved without credit officer action required
- [ ] Applicant receives an email/SMS confirmation within 1 hour
- [ ] Credit officer receives a notification of the auto-approval for awareness
- [ ] Credit officer can still review and override within 24 hours of auto-approval
- [ ] Auto-approval only applies to personal loans ≤ $25,000 (per business rule RULE-02)

**Priority:** Must Have | **Effort:** 13 points | **Sprint:** 2

---

### User Story US-06 — Receive Prioritised Review Queue
**As a** Credit Officer,  
**I want to** see my loan review queue sorted by risk score (highest risk first) with an SLA timer on each application,  
**So that** I work on the most critical cases first and never miss a review deadline.

**Acceptance Criteria:**
- [ ] Dashboard displays all assigned applications in priority order (highest score first)
- [ ] Each application shows: applicant name, loan amount, risk score, risk tier, time since submitted, SLA remaining
- [ ] Applications with < 4 hours left on SLA are highlighted in red
- [ ] Overdue applications trigger an email alert to the credit officer and their manager

**Priority:** Must Have | **Effort:** 8 points | **Sprint:** 2

---

### User Story US-07 — Senior Review for High-Risk Loans
**As a** Senior Credit Officer,  
**I want** all high-risk loan applications (score 70–100) to be routed to me for review,  
**So that** I can provide appropriate oversight on the bank's highest-risk lending decisions.

**Acceptance Criteria:**
- [ ] Applications scoring 70–100 are automatically assigned to the senior credit officer queue
- [ ] Approval of any high-risk application requires: senior officer signature + written rationale (100+ characters)
- [ ] Loans > $50,000 require dual approval (two senior officers)
- [ ] Declined high-risk applications automatically generate an adverse action notice template for the credit officer to send

**Priority:** Must Have | **Effort:** 8 points | **Sprint:** 3

---

## Epic 3: Portfolio Monitoring

### User Story US-08 — Early Warning Alert for Existing Loans
**As a** Credit Officer,  
**I want to** receive an alert when a loan in my portfolio shows signs of increasing default risk,  
**So that** I can proactively reach out to the customer before they actually default.

**Acceptance Criteria:**
- [ ] System recalculates risk scores for all active loans monthly
- [ ] Alert triggered when a loan's score increases by 20+ points in a single month
- [ ] Alert includes: customer name, loan amount, current score, previous score, key factors that changed
- [ ] Alert appears in the credit officer's dashboard and is also emailed
- [ ] Credit officer can mark an alert as "actioned" to remove it from the dashboard

**Priority:** Must Have | **Effort:** 8 points | **Sprint:** 4

---

### User Story US-09 — Branch Portfolio Health Dashboard
**As a** Branch Manager,  
**I want to** see a dashboard showing the overall health of my branch's loan portfolio,  
**So that** I can identify trends and take corrective action before problems escalate.

**Acceptance Criteria:**
- [ ] Dashboard shows: total active loans, total value, number/value of at-risk loans, current default rate
- [ ] Data refreshed weekly
- [ ] Trend chart showing default rate over the last 12 months
- [ ] Ability to drill down by loan officer, loan type, and loan size band
- [ ] Export to Excel available for branch-level reporting

**Priority:** Should Have | **Effort:** 8 points | **Sprint:** 4

---

## Epic 4: Reporting & Analytics

### User Story US-10 — Monthly Default Rate Report
**As a** Chief Risk Officer,  
**I want to** automatically receive a monthly report summarising the bank's loan default rate, risk tier breakdown, and model accuracy,  
**So that** I can track progress against our target of reducing defaults from 7.8% to 4.5%.

**Acceptance Criteria:**
- [ ] Report auto-generated on the 1st business day of each month
- [ ] Report includes: current default rate vs. target, applications by risk tier, approval rate, override rate, and actual vs. predicted defaults
- [ ] Report delivered to CRO and Head of Retail Lending via email as PDF
- [ ] Report data exportable to Excel
- [ ] Report includes a trend chart (12-month rolling view)

**Priority:** Must Have | **Effort:** 5 points | **Sprint:** 5

---

### User Story US-11 — Compliance Audit Trail Export
**As a** Compliance Officer,  
**I want to** export a full audit trail of all loan decisions for any given time period,  
**So that** I can respond to regulatory requests and internal audits quickly and completely.

**Acceptance Criteria:**
- [ ] Admin interface allows filtering by: date range, branch, officer, decision type, loan amount band
- [ ] Export includes: application ID, applicant pseudonym, date, risk score, model recommendation, final decision, officer ID, override reason (if applicable)
- [ ] Export available in CSV and PDF formats
- [ ] Access to audit export restricted to Compliance Officer and CRO roles only
- [ ] Every audit export is itself logged (who exported what, when)

**Priority:** Must Have | **Effort:** 5 points | **Sprint:** 5

---

## 📋 Use Case: UC-01 — Process a Loan Application

**Use Case Name:** Process a Loan Application with Risk Scoring  
**Actor:** Credit Officer  
**Trigger:** A new loan application is submitted by a customer (online or in-branch)  
**Pre-condition:** Application form is complete with all required fields

**Main Flow (What normally happens):**
1. Customer submits loan application with personal and financial details
2. System automatically retrieves credit bureau data (credit score, payment history)
3. System calculates risk score (0–100) using scoring model
4. System assigns risk tier (Low / Medium / High) and recommended decision
5. System displays score, top 3 risk factors, and recommended decision to credit officer
6. Credit officer reviews the application and the risk assessment
7. Credit officer accepts the recommendation OR overrides with a documented reason
8. System sends decision notification to applicant (email/SMS)
9. Decision is logged in the audit trail

**Alternative Flow A — Low Risk (Auto-Approve):**
- At Step 3, if score is 0–39, system auto-approves (no officer action required)
- System sends approval to applicant within 1 hour
- Officer is notified and can override within 24 hours

**Alternative Flow B — High Risk:**
- At Step 5, application is routed to senior credit officer queue
- Both a credit officer AND senior officer must approve/decline
- Loans > $50,000 require a second senior officer signature

**Exception Flow — Credit Bureau Unavailable:**
- System displays "Credit Bureau Unavailable" notice
- Application held in pending status
- Officer notified; manual credit check initiated as fallback

---

## 📌 Backlog Summary (MoSCoW)

| Story | Priority | Sprint | Points |
|-------|----------|--------|--------|
| US-01 View Risk Score | Must Have | 1 | 8 |
| US-02 Understand Factors | Must Have | 1 | 5 |
| US-03 Override Recommendation | Must Have | 2 | 5 |
| US-05 Auto-Approve Low Risk | Must Have | 2 | 13 |
| US-06 Prioritised Review Queue | Must Have | 2 | 8 |
| US-07 Senior Review Routing | Must Have | 3 | 8 |
| US-08 Early Warning Alerts | Must Have | 4 | 8 |
| US-10 Monthly CRO Report | Must Have | 5 | 5 |
| US-11 Audit Trail Export | Must Have | 5 | 5 |
| US-04 Auto Re-score | Should Have | 2 | 3 |
| US-09 Branch Dashboard | Should Have | 4 | 8 |
| **Total** | | | **76 points** |

---

*This document was created as a student Business Analyst portfolio project. All content is fictional and for educational use only.*
