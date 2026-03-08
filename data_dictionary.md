# Data Dictionary
## NorthStar Bank — Loan Default Risk Scoring System

**Purpose:** Defines all data fields used in this project — their meaning, data type, source, and how they relate to loan default risk.

**Beginner Tip:** A data dictionary is one of the most important BA deliverables. It ensures everyone (business team, developers, analysts) uses the same definition for every piece of data.

---

## Table: loan_applications

| Field | Type | Description | Example | Source | Null? |
|-------|------|-------------|---------|--------|-------|
| application_id | Text | Unique ID for each loan application | LOAN-2026-00423 | Loan Origination System | Never |
| application_date | Date | Date application was submitted | 2026-02-14 | Loan Origination System | Never |
| applicant_id | Text | Unique customer identifier (anonymised) | CUST-00891 | CRM | Never |
| loan_amount | Number ($) | Amount of money the customer is applying to borrow | 18,500 | Application form | Never |
| loan_term_months | Number | Repayment period in months | 36 | Application form | Never |
| loan_purpose | Text | What the loan will be used for | Debt consolidation | Application form | Never |
| annual_income | Number ($) | Applicant's self-reported gross annual income | 72,000 | Application form | Never |
| employment_status | Text | Current employment status | Full-time employed | Application form | Never |
| employment_tenure_years | Number | Years with current employer | 3.5 | Application form | Never |
| monthly_debt_payments | Number ($) | Total existing monthly debt obligations | 1,200 | Credit bureau + application | No |
| credit_score | Number | Credit bureau score (300–900 scale) | 687 | Equifax API | No |
| num_late_payments | Number | Count of late payments (30+ days) in last 24 months | 1 | Credit bureau | No |
| num_credit_inquiries | Number | Hard credit inquiries in last 6 months | 2 | Credit bureau | No |
| existing_accounts | Number | Number of active credit accounts | 4 | Credit bureau | No |
| owns_property | Boolean | Whether applicant owns a home | true | Application form | No |

---

## Table: loan_risk_scores (Derived / Calculated)

| Field | Type | Description | Example | Source |
|-------|------|-------------|---------|--------|
| application_id | Text | Links back to loan_applications | LOAN-2026-00423 | System |
| risk_score | Number (0–100) | Overall risk score — higher = more risk | 63 | ML Model |
| risk_tier | Text | Low / Medium / High | Medium | Derived from risk_score |
| dti_ratio | Decimal (%) | Debt-to-income ratio = monthly debt / (annual income / 12) | 0.40 | Calculated |
| recommendation | Text | AUTO-APPROVE / MANUAL REVIEW / DECLINE | MANUAL REVIEW | Business Rules |
| top_factor_1 | Text | #1 risk factor in plain English | "DTI ratio of 40% is at the maximum threshold" | Model explanation |
| top_factor_2 | Text | #2 risk factor | "1 late payment recorded in past 12 months" | Model explanation |
| top_factor_3 | Text | #3 risk factor | "Loan term of 60 months increases repayment risk" | Model explanation |
| scored_at | DateTime | When the score was calculated | 2026-02-14 09:32:17 | System |
| model_version | Text | Which version of the scoring model was used | v1.2 | System |

---

## Table: loan_outcomes (Historical Data for Model Training)

| Field | Type | Description | Example | Source |
|-------|------|-------------|---------|--------|
| application_id | Text | Links to original application | LOAN-2024-00129 | System |
| approved | Boolean | Was the loan approved? | true | Decision system |
| disbursed_date | Date | When the loan funds were released | 2024-03-01 | Core banking |
| current_status | Text | ACTIVE / PAID_OFF / DEFAULTED / DELINQUENT | ACTIVE | Core banking |
| days_past_due | Number | How many days overdue (if applicable) | 0 | Core banking |
| defaulted | Boolean | True if loan reached 90+ days past due | false | Derived |
| default_date | Date | Date the loan was classified as defaulted | NULL | Core banking |
| write_off_amount | Number ($) | Amount written off (if applicable) | NULL | Finance system |

---

## Key Calculated Metrics (Business Definitions)

| Metric | Formula | What It Tells Us |
|--------|---------|-----------------|
| Debt-to-Income Ratio | Total monthly debt payments ÷ Monthly gross income | How much of income is already committed to debt. >40% = high risk |
| Default Rate | (Defaulted loans ÷ Total loans approved) × 100 | % of loans that went bad. NorthStar current: 7.8%. Target: 4.5% |
| Loan-to-Income Ratio | Loan amount ÷ Annual income | How large the loan is relative to income. >3× = elevated risk |
| Approval Rate | (Approved ÷ Total applications) × 100 | % of applicants approved |
| Override Rate | (Overridden decisions ÷ Total decisions) × 100 | How often officers override the model. High rate = model needs review |

---

## Risk Score Inputs — What Factors the Model Uses

| Factor | Weight (Approx.) | Why It Matters |
|--------|-----------------|----------------|
| Credit Score | ~30% | Strong predictor of repayment behaviour |
| Debt-to-Income Ratio | ~25% | Shows how stretched finances are |
| Payment History (late payments) | ~20% | Past behaviour predicts future behaviour |
| Loan Term | ~10% | Longer terms = more exposure |
| Employment Tenure | ~10% | Job stability indicates income security |
| Credit Inquiries (6 months) | ~5% | Many inquiries may signal financial distress |

*Note: Weights are illustrative. Actual model weights are determined during training and validated by the Data Science team.*

---

## Beginner Notes

**What is a Primary Key?** — A field that uniquely identifies each row. In `loan_applications`, `application_id` is the primary key.

**What is a Foreign Key?** — A field that links to the primary key in another table. `application_id` in `loan_risk_scores` is a foreign key linking back to `loan_applications`.

**What is a derived field?** — A value calculated from other fields. `dti_ratio` is derived by dividing `monthly_debt_payments` by `(annual_income / 12)`.
