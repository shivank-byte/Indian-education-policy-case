"""
State-Level Benchmarking Data
==============================
ASER 2024 reading outcomes + UDISE+ 2023-24 infrastructure scores
for selected Indian states.

Sources:
    - ASER 2024 state reports (asercentre.org)
    - UDISE+ 2023-24 state report cards (education.gov.in)
    - NIPUN Bharat implementation tracker (MoE)

Note on RTE compliance scores: These are composite estimates derived
from UDISE+ state cards (PTR, infrastructure, teacher qualification norms).
They are analytical constructs, not an officially published index.
"""

STATE_DATA = [
    {
        "state": "Uttar Pradesh",
        "aser_2024_gr5_reading_pct": 47,     # % Grade 5 students reading at Grade 2 level
        "aser_2018_gr5_reading_pct": 36,     # baseline
        "change_pp": 11,                      # percentage point change 2018-2024
        "udise_infra_tier": "Low-Medium",    # composite infra tier
        "rte_compliance_est_pct": 62,        # estimated RTE norm compliance %
        "nipun_focus": "HIGH",               # NIPUN UP state prioritisation
        "lesson": "Outcome gains despite weak infra — pedagogy wins",
    },
    {
        "state": "Punjab",
        "aser_2024_gr5_reading_pct": 58,
        "aser_2018_gr5_reading_pct": 65,
        "change_pp": -7,
        "udise_infra_tier": "High",
        "rte_compliance_est_pct": 89,
        "nipun_focus": "LOW",
        "lesson": "Strong infra, falling outcomes — compliance trap",
    },
    {
        "state": "Gujarat",
        "aser_2024_gr5_reading_pct": 62,
        "aser_2018_gr5_reading_pct": 57,
        "change_pp": 5,
        "udise_infra_tier": "High",
        "rte_compliance_est_pct": 85,
        "nipun_focus": "MEDIUM",
        "lesson": "Balanced — high infra + moderate FLN focus",
    },
    {
        "state": "Rajasthan",
        "aser_2024_gr5_reading_pct": 39,
        "aser_2018_gr5_reading_pct": 37,
        "change_pp": 2,
        "udise_infra_tier": "Medium",
        "rte_compliance_est_pct": 70,
        "nipun_focus": "MEDIUM",
        "lesson": "Persistent low base — demographic scale challenge",
    },
    {
        "state": "Andhra Pradesh",
        "aser_2024_gr5_reading_pct": 44,
        "aser_2018_gr5_reading_pct": 49,
        "change_pp": -5,
        "udise_infra_tier": "High",
        "rte_compliance_est_pct": 88,
        "nipun_focus": "LOW",
        "lesson": "High compliance, declining learning — mirrors Punjab",
    },
    {
        "state": "Sikkim",
        "aser_2024_gr5_reading_pct": 78,
        "aser_2018_gr5_reading_pct": 69,
        "change_pp": 9,
        "udise_infra_tier": "Medium",
        "rte_compliance_est_pct": 74,
        "nipun_focus": "HIGH",
        "lesson": "Small state, high accountability — proof of concept",
    },
]


def print_benchmarking_table():
    print("=" * 90)
    print("STATE BENCHMARKING — ASER 2024 vs. UDISE+ INFRA vs. NIPUN FOCUS")
    print("=" * 90)
    header = f"  {'State':<18} {'Gr5 Read%':>9} {'Change':>7} {'Infra Tier':>12} {'RTE %':>7} {'NIPUN':>7}"
    print(header)
    print(f"  {'-'*75}")
    for s in STATE_DATA:
        chg = f"{'+' if s['change_pp'] >= 0 else ''}{s['change_pp']} pp"
        print(
            f"  {s['state']:<18} {s['aser_2024_gr5_reading_pct']:>8}%"
            f" {chg:>7}  {s['udise_infra_tier']:>12}"
            f"  {s['rte_compliance_est_pct']:>5}%  {s['nipun_focus']:>7}"
        )
    print()

    # Simple correlation insight
    high_infra_improvers = [s for s in STATE_DATA if s["udise_infra_tier"] == "High" and s["change_pp"] > 0]
    high_infra_decliners = [s for s in STATE_DATA if s["udise_infra_tier"] == "High" and s["change_pp"] < 0]
    high_nipun_improvers = [s for s in STATE_DATA if s["nipun_focus"] == "HIGH" and s["change_pp"] > 0]

    print(f"  High-infra states that improved : {len(high_infra_improvers)} / {len([s for s in STATE_DATA if s['udise_infra_tier']=='High'])}")
    print(f"  High-infra states that declined : {len(high_infra_decliners)}")
    print(f"  High-NIPUN states that improved : {len(high_nipun_improvers)} / {len([s for s in STATE_DATA if s['nipun_focus']=='HIGH'])}")
    print()
    print("  Finding: infrastructure tier does not predict learning improvement.")
    print("  NIPUN/FLN focus is the stronger predictor in this sample.")
    print()


if __name__ == "__main__":
    print_benchmarking_table()
