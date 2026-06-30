"""
India Education Underperformance — Quantitative Sizing Model
============================================================
Uses the Mincer (1974) earnings equation to estimate the economic cost
of learning poverty in India's government school system.

Data sources:
    - ASER 2024 (asercentre.org)
    - World Bank Human Capital Index 2024
    - UDISE+ 2023-24 (education.gov.in)
    - Duflo (2001) — Mincer return estimate for India/similar contexts
    - PLFS 2023 — wage base
    - NIPUN Bharat mid-term evaluation — FLN cost/gain estimates

Author: [Your Name]
"""

import math


# ── INPUT PARAMETERS ──────────────────────────────────────────────────────────

# Problem scope
ENROLLED_CHILDREN       = 229_000_000   # UDISE+ 2023-24 total enrolled
LEARNING_POVERTY_RATE   = 0.57          # World Bank / ASER 2024: ~57% can't read basic text
LEARNING_POOR_CHILDREN  = int(ENROLLED_CHILDREN * LEARNING_POVERTY_RATE)  # ~130M

# Learning gap (World Bank HCI 2024)
NOMINAL_SCHOOLING_YRS   = 8.5           # Average years completed
LAYS                    = 5.1           # Learning-Adjusted Years of Schooling (quality-adjusted)
SCHOOLING_GAP           = NOMINAL_SCHOOLING_YRS - LAYS  # 3.4 years "wasted"

# Mincer equation parameters
MINCER_RETURN           = 0.085         # 8.5% wage premium per extra effective year (Duflo 2001)
MEDIAN_WAGE_INR         = 180_000       # INR/year, PLFS 2023 formal sector median
WORKING_YEARS           = 35            # Working life (ages ~25–60)
DISCOUNT_RATE           = 0.05          # Real social discount rate

# Exchange rate
INR_PER_USD             = 83
INDIA_GDP_USD           = 3.7e12        # 2024 estimate

# FLN intervention parameters (NIPUN Bharat / TaRL evidence base)
FLN_COST_PER_CHILD_YR   = 800           # INR — teacher training + materials
FLN_LEARNING_GAIN_YRS   = 1.5           # Equivalent years of learning (RCT evidence)
FLN_TARGET_CHILDREN     = 50_000_000    # NIPUN Bharat scope: Gr.1-3

# Infrastructure spend (UDISE+ / RTE compliance data)
INFRA_COST_PER_SCHOOL   = 500_000       # INR avg construction/upgrade cost
TOTAL_GOVT_SCHOOLS      = 1_500_000     # ~1.5M government schools
INFRA_AMORT_YEARS       = 20            # Amortization period
INFRA_LEARNING_GAIN_YRS = 0.2           # Marginal learning gain (observational evidence)


# ── HELPER FUNCTIONS ──────────────────────────────────────────────────────────

def present_value_annuity(annual_amount, rate, years):
    """PV of a flat annuity: PV = C * [(1 - (1+r)^-n) / r]"""
    return annual_amount * ((1 - (1 + rate) ** -years) / rate)


def mincer_pv(wage, mincer_rate, gap_years, discount_rate, working_years):
    """
    Present value of lifetime wage loss from a schooling quality gap.
    Annual loss = wage * mincer_rate * gap_years
    PV = annuity of that loss over working life, discounted at discount_rate
    """
    annual_loss = wage * mincer_rate * gap_years
    return present_value_annuity(annual_loss, discount_rate, working_years)


def roi(pv_benefit, cost_per_child):
    return (pv_benefit - cost_per_child) / cost_per_child


# ── MODEL RUNS ────────────────────────────────────────────────────────────────

def run_base_case():
    pv_per_child = mincer_pv(
        MEDIAN_WAGE_INR, MINCER_RETURN, SCHOOLING_GAP,
        DISCOUNT_RATE, WORKING_YEARS
    )
    total_inr    = pv_per_child * LEARNING_POOR_CHILDREN
    total_usd    = total_inr / INR_PER_USD
    pct_gdp      = total_usd / INDIA_GDP_USD * 100

    print("=" * 60)
    print("BASE CASE — PROBLEM SIZING")
    print("=" * 60)
    print(f"  Learning-poor children      : {LEARNING_POOR_CHILDREN/1e6:.0f}M")
    print(f"  Effective schooling gap     : {SCHOOLING_GAP:.1f} years")
    print(f"  Annual wage premium lost    : INR {MEDIAN_WAGE_INR * MINCER_RETURN * SCHOOLING_GAP:,.0f} / child")
    print(f"  PV lifetime loss / child    : INR {pv_per_child:,.0f}")
    print(f"  TOTAL economic cost         : INR {total_inr/1e12:.1f} trillion")
    print(f"  TOTAL economic cost (USD)   : USD {total_usd/1e9:.0f} billion")
    print(f"  As % of India GDP           : {pct_gdp:.1f}%")
    print()
    return pv_per_child, total_usd


def run_intervention_model():
    print("=" * 60)
    print("INTERVENTION COST-EFFECTIVENESS")
    print("=" * 60)

    # FLN
    fln_annual_gain = MEDIAN_WAGE_INR * MINCER_RETURN * FLN_LEARNING_GAIN_YRS
    fln_pv_benefit  = present_value_annuity(fln_annual_gain, DISCOUNT_RATE, WORKING_YEARS)
    fln_roi         = roi(fln_pv_benefit, FLN_COST_PER_CHILD_YR)
    fln_total_cost  = FLN_COST_PER_CHILD_YR * FLN_TARGET_CHILDREN

    print(f"\n  [FLN / TaRL Pedagogy Reform]")
    print(f"  Cost per child/year         : INR {FLN_COST_PER_CHILD_YR:,}")
    print(f"  Learning gain               : {FLN_LEARNING_GAIN_YRS} equivalent years")
    print(f"  PV benefit per child        : INR {fln_pv_benefit:,.0f}")
    print(f"  ROI                         : {fln_roi:.0f}x")
    print(f"  Total programme cost (50M)  : INR {fln_total_cost/1e9:.0f} billion")

    # Infrastructure
    infra_annual_cost = INFRA_COST_PER_SCHOOL / INFRA_AMORT_YEARS  # per school per year amortized
    infra_annual_gain = MEDIAN_WAGE_INR * MINCER_RETURN * INFRA_LEARNING_GAIN_YRS
    infra_pv_benefit  = present_value_annuity(infra_annual_gain, DISCOUNT_RATE, WORKING_YEARS)
    # Rough per-child amortized cost (avg 200 students/school)
    infra_cost_per_child = infra_annual_cost / 200
    infra_roi = roi(infra_pv_benefit, infra_cost_per_child)

    print(f"\n  [Infrastructure Spend]")
    print(f"  Cost per school             : INR {INFRA_COST_PER_SCHOOL:,}")
    print(f"  Amortized cost/child/yr     : INR {infra_cost_per_child:,.0f}")
    print(f"  Learning gain               : {INFRA_LEARNING_GAIN_YRS} equivalent years")
    print(f"  PV benefit per child        : INR {infra_pv_benefit:,.0f}")
    print(f"  ROI                         : {infra_roi:.1f}x")
    print(f"  Total cost (all schools)    : INR {INFRA_COST_PER_SCHOOL * TOTAL_GOVT_SCHOOLS / 1e12:.1f} trillion")
    print()


def run_sensitivity():
    print("=" * 60)
    print("SENSITIVITY ANALYSIS")
    print("=" * 60)
    print(f"  {'Scenario':<10} {'Mincer':>8} {'LP Rate':>8} {'LP Children':>13} {'Cost USD B':>12} {'FLN ROI':>9}")
    print(f"  {'-'*65}")

    scenarios = [
        ("Bear",  0.060, 0.30, int(ENROLLED_CHILDREN * 0.30)),
        ("Base",  0.085, 0.57, LEARNING_POOR_CHILDREN),
        ("Bull",  0.100, 0.65, int(ENROLLED_CHILDREN * 0.65)),
    ]

    for name, mincer, lp_rate, lp_n in scenarios:
        pv = mincer_pv(MEDIAN_WAGE_INR, mincer, SCHOOLING_GAP, DISCOUNT_RATE, WORKING_YEARS)
        cost_usd_b = (pv * lp_n) / INR_PER_USD / 1e9

        fln_gain = MEDIAN_WAGE_INR * mincer * FLN_LEARNING_GAIN_YRS
        fln_pv   = present_value_annuity(fln_gain, DISCOUNT_RATE, WORKING_YEARS)
        fln_r    = roi(fln_pv, FLN_COST_PER_CHILD_YR)

        print(f"  {name:<10} {mincer:>7.1%} {lp_rate:>8.0%} {lp_n/1e6:>11.0f}M {cost_usd_b:>11.0f}B {fln_r:>8.0f}x")

    print()
    print("  Finding: FLN ROI is positive and high across all scenarios.")
    print("  The recommendation is robust to key assumption changes.")
    print()


# ── MAIN ──────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    run_base_case()
    run_intervention_model()
    run_sensitivity()
