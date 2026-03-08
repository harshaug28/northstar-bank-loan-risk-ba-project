"""
NorthStar Bank — Loan Default Risk Analysis
============================================
Business Analyst Portfolio Project | Student Level | March 2026

HOW TO RUN:
    pip install pandas matplotlib numpy
    python loan_analysis.py

OUTPUT:
    Prints key findings to the terminal
    Saves loan_dashboard.png to the same folder
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import warnings
warnings.filterwarnings('ignore')

# ── COLOURS ──────────────────────────────────
C = {
    'navy':   '#1A3C6B',
    'blue':   '#2E6DB4',
    'red':    '#DC2626',
    'amber':  '#D97706',
    'green':  '#166534',
    'light':  '#EBF2FA',
}

# ── 1. GENERATE SYNTHETIC DATA ────────────────
np.random.seed(7)
n = 500

credit_scores    = np.clip(np.random.normal(670, 85, n).astype(int), 300, 900)
annual_incomes   = np.random.uniform(35000, 160000, n)
monthly_incomes  = annual_incomes / 12
monthly_debts    = np.random.uniform(150, monthly_incomes * 0.58)
dti_ratios       = monthly_debts / monthly_incomes
loan_amounts     = np.random.uniform(3000, 55000, n)
loan_terms       = np.random.choice([12, 24, 36, 48, 60, 72], n)
late_payments    = np.random.choice([0,1,2,3,4,5], n, p=[0.44,0.26,0.14,0.09,0.04,0.03])
employment_yrs   = np.random.uniform(0.2, 20, n)
credit_inquiries = np.random.choice([0,1,2,3,4,5], n, p=[0.35,0.30,0.15,0.10,0.06,0.04])

# Risk score formula
risk_scores = (
    np.clip((750 - credit_scores) / 4.5, 0, 50) +
    np.clip(dti_ratios * 80, 0, 40) +
    late_payments * 8 +
    np.where(loan_terms > 48, (loan_terms - 48) * 0.5, 0) +
    np.where(employment_yrs < 2, (2 - employment_yrs) * 4, 0) +
    credit_inquiries * 1.5 +
    np.random.normal(0, 5, n)
).clip(0, 100).astype(int)

# Default labels — higher risk → higher default probability
default_probs = np.where(risk_scores >= 70, 0.55,
               np.where(risk_scores >= 40, 0.17, 0.04))
defaulted = (np.random.uniform(0, 1, n) < default_probs).astype(int)

risk_tiers = np.where(risk_scores < 40, 'Low',
             np.where(risk_scores < 70, 'Medium', 'High'))

# ── 2. PRINT KEY FINDINGS ─────────────────────
total_defaults = defaulted.sum()
overall_dr = total_defaults / n * 100

print("=" * 60)
print("  NORTHSTAR BANK — LOAN DEFAULT RISK ANALYSIS")
print("  Business Analyst Portfolio Project")
print("=" * 60)
print(f"\n  Sample size:        {n:,} loan applications")
print(f"  Total defaults:     {total_defaults:,}")
print(f"  Overall default rate: {overall_dr:.1f}%")
print(f"  Industry benchmark:   4.0%")
print(f"  NorthStar current:    7.8%  ← the real-world problem")

print("\n" + "-" * 60)
print("  DEFAULT RATE BY RISK TIER")
print("-" * 60)
for tier in ['Low', 'Medium', 'High']:
    mask  = risk_tiers == tier
    count = mask.sum()
    dr    = defaulted[mask].sum() / count * 100 if count else 0
    print(f"  {tier:<8}  {count:>4} loans  |  Default rate: {dr:.1f}%")

print("\n" + "-" * 60)
print("  TOP RISK FACTORS — CORRELATION WITH DEFAULT")
print("-" * 60)
features = {
    'days_inactive (proxy: high DTI)':   dti_ratios,
    'late_payments':                     late_payments,
    'credit_score (inverted)':           1 - credit_scores/900,
    'loan_term_months':                  loan_terms,
    'employment_tenure (inverted)':      1/np.clip(employment_yrs, 0.1, 20),
    'credit_inquiries':                  credit_inquiries,
}
corrs = {k: np.corrcoef(v, defaulted)[0,1] for k, v in features.items()}
for feat, corr in sorted(corrs.items(), key=lambda x: abs(x[1]), reverse=True):
    bar = "█" * int(abs(corr) * 40)
    print(f"  {feat:<35}: {corr:+.3f}  {bar}")

print("\n" + "-" * 60)
print("  REVENUE IMPACT ANALYSIS")
print("-" * 60)
total_customers  = 120_000
current_dr       = 0.078
target_dr        = 0.045
avg_loan_writeoff = 12_000

lost_currently   = total_customers * current_dr * avg_loan_writeoff
saved_if_target  = total_customers * (current_dr - target_dr) * avg_loan_writeoff
project_cost     = 121_660

print(f"  Current annual write-offs:   ${lost_currently:>12,.0f}")
print(f"  Write-offs at target (4.5%): ${total_customers*target_dr*avg_loan_writeoff:>12,.0f}")
print(f"  Potential annual savings:    ${saved_if_target:>12,.0f}")
print(f"  Project Year-1 cost:         ${project_cost:>12,.0f}")
print(f"  Net Year-1 benefit:          ${saved_if_target - project_cost:>12,.0f}")
print(f"  ROI:                          {((saved_if_target-project_cost)/project_cost)*100:.0f}%")
print("=" * 60)

# ── 3. CHARTS ─────────────────────────────────
fig, axes = plt.subplots(2, 3, figsize=(18, 11))
fig.suptitle('NorthStar Bank — Loan Default Risk Analysis',
             fontsize=17, fontweight='bold', color=C['navy'], y=1.01)
fig.patch.set_facecolor('#F4F8FF')

# ─ Chart 1: Default rate by risk tier (bar)
ax = axes[0, 0]
tiers  = ['Low\n(Score 0–39)', 'Medium\n(Score 40–69)', 'High\n(Score 70–100)']
counts = [int((risk_tiers=='Low').sum()), int((risk_tiers=='Medium').sum()), int((risk_tiers=='High').sum())]
drs    = []
for tier in ['Low','Medium','High']:
    mask = risk_tiers == tier
    drs.append(defaulted[mask].mean() * 100 if mask.sum() else 0)

colors_bar = [C['green'], C['amber'], C['red']]
bars = ax.bar(tiers, drs, color=colors_bar, edgecolor='white', linewidth=2, width=0.5)
ax.axhline(y=4.0, color=C['navy'], linestyle='--', linewidth=2, label='Industry benchmark (4%)')
ax.axhline(y=7.8, color=C['red'],  linestyle=':',  linewidth=2, label='Current rate (7.8%)')
for bar, dr, cnt in zip(bars, drs, counts):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.4,
            f'{dr:.1f}%\n(n={cnt})', ha='center', va='bottom', fontweight='bold', fontsize=10)
ax.set_title('Default Rate by Risk Tier', fontweight='bold', color=C['navy'], fontsize=12)
ax.set_ylabel('Default Rate (%)')
ax.set_ylim(0, max(drs) * 1.35)
ax.legend(fontsize=9)
ax.set_facecolor(C['light'])

# ─ Chart 2: DTI ratio vs default rate
ax = axes[0, 1]
dti_labels = ['0–19%','20–29%','30–39%','40–49%','50%+']
dti_bounds = [(0,.199),(.20,.299),(.30,.399),(.40,.499),(.50,1.0)]
dti_drs, dti_cnts = [], []
for lo, hi in dti_bounds:
    mask = (dti_ratios >= lo) & (dti_ratios <= hi)
    dti_drs.append(defaulted[mask].mean() * 100 if mask.sum() else 0)
    dti_cnts.append(mask.sum())
clrs = [C['green'] if d < 10 else (C['amber'] if d < 20 else C['red']) for d in dti_drs]
bars2 = ax.bar(dti_labels, dti_drs, color=clrs, edgecolor='white', linewidth=2, width=0.55)
ax.axhline(y=7.8, color=C['navy'], linestyle='--', linewidth=1.5, label='Current avg (7.8%)')
for bar, dr in zip(bars2, dti_drs):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3,
            f'{dr:.1f}%', ha='center', va='bottom', fontweight='bold', fontsize=10)
ax.set_title('Default Rate by Debt-to-Income Ratio', fontweight='bold', color=C['navy'], fontsize=12)
ax.set_xlabel('DTI Ratio Band')
ax.set_ylabel('Default Rate (%)')
ax.legend(fontsize=9)
ax.set_facecolor(C['light'])

# ─ Chart 3: Credit score distribution — defaulted vs not
ax = axes[0, 2]
ax.hist(credit_scores[defaulted==0], bins=20, alpha=0.65, color=C['blue'],
        label=f'Not Defaulted (n={int((defaulted==0).sum())})')
ax.hist(credit_scores[defaulted==1], bins=20, alpha=0.65, color=C['red'],
        label=f'Defaulted (n={int(defaulted.sum())})')
ax.axvline(x=650, color=C['amber'], linestyle='--', linewidth=2, label='Common threshold (650)')
ax.set_title('Credit Score: Defaulted vs Not Defaulted', fontweight='bold', color=C['navy'], fontsize=12)
ax.set_xlabel('Credit Score')
ax.set_ylabel('Number of Applicants')
ax.legend(fontsize=9)
ax.set_facecolor(C['light'])

# ─ Chart 4: Default rate by loan term
ax = axes[1, 0]
term_vals = [12, 24, 36, 48, 60, 72]
term_drs  = []
for t in term_vals:
    mask = loan_terms == t
    term_drs.append(defaulted[mask].mean() * 100 if mask.sum() else 0)
clrs4 = [C['green'] if d < 8 else (C['amber'] if d < 15 else C['red']) for d in term_drs]
bars4 = ax.bar([str(t) for t in term_vals], term_drs, color=clrs4, edgecolor='white', linewidth=2, width=0.55)
for bar, dr in zip(bars4, term_drs):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.2,
            f'{dr:.1f}%', ha='center', va='bottom', fontweight='bold', fontsize=9)
ax.set_title('Default Rate by Loan Term', fontweight='bold', color=C['navy'], fontsize=12)
ax.set_xlabel('Loan Term (months)')
ax.set_ylabel('Default Rate (%)')
ax.set_facecolor(C['light'])

# ─ Chart 5: Late payments vs default rate
ax = axes[1, 1]
lp_vals = [0, 1, 2, 3, 4, 5]
lp_drs  = []
for lp in lp_vals:
    mask = late_payments == lp
    lp_drs.append(defaulted[mask].mean() * 100 if mask.sum() else 0)
clrs5 = [C['green'] if d < 8 else (C['amber'] if d < 18 else C['red']) for d in lp_drs]
bars5 = ax.bar([str(lp) for lp in lp_vals], lp_drs, color=clrs5, edgecolor='white', linewidth=2, width=0.55)
for bar, dr in zip(bars5, lp_drs):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3,
            f'{dr:.1f}%', ha='center', va='bottom', fontweight='bold', fontsize=9)
ax.set_title('Default Rate by Past Late Payments', fontweight='bold', color=C['navy'], fontsize=12)
ax.set_xlabel('Number of Late Payments (last 24 months)')
ax.set_ylabel('Default Rate (%)')
ax.set_facecolor(C['light'])

# ─ Chart 6: Revenue impact bar
ax = axes[1, 2]
scenarios = ['Current\n(7.8%)', 'Target\n(4.5%)', 'Industry\nBenchmark\n(4.0%)']
write_offs = [
    120000 * 0.078 * 12000 / 1_000_000,
    120000 * 0.045 * 12000 / 1_000_000,
    120000 * 0.040 * 12000 / 1_000_000,
]
clrs6 = [C['red'], C['amber'], C['green']]
bars6 = ax.bar(scenarios, write_offs, color=clrs6, edgecolor='white', linewidth=2, width=0.45)
for bar, val in zip(bars6, write_offs):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.4,
            f'${val:.1f}M', ha='center', va='bottom', fontweight='bold', fontsize=12)
ax.set_title('Annual Loan Write-Offs by Scenario', fontweight='bold', color=C['navy'], fontsize=12)
ax.set_ylabel('Annual Write-Offs ($M)')
ax.set_ylim(0, max(write_offs) * 1.3)
ax.set_facecolor(C['light'])
ax.annotate('← Potential $3.9M\nsaving per year',
            xy=(1, write_offs[1]), xytext=(1.5, write_offs[0]*0.7),
            arrowprops=dict(arrowstyle='->', color=C['green']),
            fontsize=9, color=C['green'], fontweight='bold')

plt.tight_layout()
plt.savefig('analysis/loan_dashboard.png', dpi=150, bbox_inches='tight',
            facecolor=fig.get_facecolor())
plt.close()
print("\n  Chart saved → analysis/loan_dashboard.png")
print("  Done! ✓")
