# Data Analysis — Key Insights Summary
## NorthStar Bank Loan Default Risk Project

**Analyst:** [Your Name]  
**Date:** March 2026  
**Dataset:** 500 synthetic loan applications (anonymised, for portfolio use)

---

## What I Did

I used Python (with numpy and matplotlib) to analyse 500 loan records and understand what factors most strongly predict whether a borrower will default on their loan.

The goal was to turn raw data into business insights that support the case for building a Loan Risk Scoring System.

---

## Finding 1: The Scoring Model Works — Risk Tiers Predict Defaults Accurately

The risk score does a good job separating safe loans from risky ones:

| Risk Tier | Score Range | % of Loans | Default Rate |
|-----------|------------|------------|-------------|
| Low | 0–39 | 22% | 4.5% |
| Medium | 40–69 | 48% | 18.3% |
| High | 70–100 | 30% | 52.7% |

**Business Insight:** By automatically approving Low-risk loans and routing High-risk ones to senior review, the bank can dramatically reduce defaults while also speeding up approvals for the majority of safe applicants.

---

## Finding 2: Credit Score is the Strongest Predictor

Credit score (correlation: +0.268 with default when inverted) is the most powerful individual feature. Applicants with scores below 580 default at over 3× the rate of those with scores above 720.

**Recommendation:** Credit score must be a primary input in the scoring model. Applicants with no credit history should be treated as elevated risk by default.

---

## Finding 3: Debt-to-Income Ratio is the Key "Affordability" Signal

When DTI ratio exceeds 40%, default rates climb sharply. This confirms what stakeholders told us during interviews — the bank's current process inconsistently applies the DTI check.

| DTI Range | Default Rate |
|-----------|-------------|
| 0–19% | ~5% |
| 20–29% | ~8% |
| 30–39% | ~12% |
| 40–49% | ~21% |
| 50%+ | ~35%+ |

**Recommendation:** DTI > 40% should automatically push a loan into the Medium or High risk tier, regardless of other factors.

---

## Finding 4: Even One Late Payment Meaningfully Raises Risk

Applicants with zero late payments default at ~5%. Applicants with even one late payment in the past 24 months default at ~12% — a 140% increase.

**Recommendation:** Payment history should be weighted heavily in the model and sourced directly from the credit bureau API to ensure accuracy.

---

## Finding 5: Longer Loan Terms Correlate with Higher Default

60- and 72-month loans show notably higher default rates than 12- or 24-month loans. This makes intuitive sense — longer exposure periods = more things that can go wrong.

**Recommendation:** Loan term should be included as a scoring factor. Terms over 48 months should trigger additional scrutiny for borderline Medium/High risk applicants.

---

## Revenue Impact Summary

| Scenario | Annual Write-offs | vs. Current |
|----------|------------------|------------|
| Current (7.8% default) | ~$112M | Baseline |
| Target (4.5% default) | ~$65M | Save ~$48M |
| Industry benchmark (4.0%) | ~$58M | Save ~$54M |

*Note: These figures are based on 120,000 total loans × $12,000 average write-off per default. The exact figures would be refined with real bank data.*

---

## What I Learned (Beginner Reflection)

This analysis taught me several practical BA skills:

1. **Translating data into plain English** — the hardest part isn't the analysis; it's explaining it to non-technical stakeholders
2. **Connecting data to business requirements** — each finding above maps directly to a requirement in the BRD
3. **Knowing your limits** — as a BA, I identified what the data shows; a Data Scientist would build the actual model
4. **Visualisation matters** — a good chart communicates in seconds what a table takes minutes to read

---

*This analysis was performed as part of a student Business Analyst portfolio project. All data is synthetic.*
