# 🏦 Loan Default Risk Analysis — Business Analyst Portfolio Project

> **Industry:** Finance / Banking  |  **Level:** Beginner / Student  |  **Status:** Complete

---

## 📌 Problem Statement

**NorthStar Bank**, a mid-sized retail bank, has seen its personal loan **default rate rise from 4.2% to 7.8%** over the last 18 months — nearly double the industry benchmark of 4%. This is costing the bank an estimated **$6.1M in annual loan write-offs**.

The goal of this project is to identify the root causes of rising defaults, define the business requirements for a **Loan Risk Scoring System**, and propose process improvements to help the bank make smarter lending decisions.

---

## 👤 About This Project

This is a **student-level Business Analyst portfolio project** demonstrating core BA skills:

- Requirements gathering and documentation (BRD)
- Use cases and Agile user stories
- Process analysis (AS-IS pain points)
- Data analysis with Python
- Project planning and timeline

**Tools Used:** Python (pandas, matplotlib), Excel, Word  
**Frameworks:** MoSCoW, Use Case modeling, Root Cause Analysis

---

## 📂 Repository Structure

```
├── README.md
├── docs/
│   ├── 01_Project_Charter.docx       ← Scope, objectives, stakeholders, timeline
│   ├── 02_BRD_Business_Requirements.docx  ← Full requirements document
│   └── 03_Use_Cases_User_Stories.md  ← Agile stories & use cases
├── data/
│   ├── loan_data_sample.xlsx         ← Sample dataset + summary dashboard
│   └── data_dictionary.md            ← Field definitions
└── analysis/
    ├── loan_analysis.py              ← Python EDA script (run this!)
    ├── insights_summary.md           ← Key findings
    └── loan_dashboard.png            ← Pre-generated charts
```

---

## 🎯 Key Business Objectives

| Objective | Target |
|-----------|--------|
| Reduce loan default rate | From 7.8% → 4.5% within 12 months |
| Automate risk scoring | Replace manual review for low/medium risk loans |
| Improve approval decision speed | 3 days → same day for standard applications |
| Reduce annual loan write-offs | Save $3M+ per year |

---

## 🔍 Top 5 Findings from Data Analysis

1. **Debt-to-Income ratio > 40%** is the strongest predictor of default (found in 68% of defaults)
2. **Applicants with no credit history** default at 3.4x the average rate
3. **Loan terms > 48 months** show 2.1x higher default rates than shorter terms
4. **Employment tenure < 1 year** correlates with 31% higher default probability
5. **Late payment history** (even 1 incident) raises default risk by 58%

---

## 📊 Deliverables

| Document | Purpose |
|----------|---------|
| Project Charter | Defines the project scope and gets stakeholder buy-in |
| BRD | Lists all business requirements the solution must meet |
| Use Cases & User Stories | Breaks requirements into Agile development tasks |
| Data Sample + Dashboard | Real-world style data with summary analytics |
| Python Analysis Script | Reproducible EDA with visualizations |

---

## 🚀 How to Run the Analysis

```bash
# Install dependencies
pip install pandas matplotlib openpyxl numpy

# Run the analysis
python analysis/loan_analysis.py
```

Charts will be saved to `analysis/loan_dashboard.png`

---

*This project was created as a Business Analyst portfolio piece. All data is synthetic and anonymized.*
