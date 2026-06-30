# India Education Policy Case Study

> Why do government schools underperform in India despite record enrolment?

A self-initiated policy case study built to practice structured consulting analysis — MECE issue trees, quantitative economic modelling, state-level benchmarking, and evidence-based intervention recommendations. Written in the answer-first format.

---

## The Problem

India's Gross Enrolment Ratio hit **96%** in 2023-24 (UDISE+). But only **~50% of Grade 5 students can read a Grade 2-level text** (ASER 2024). Getting children into school worked. Keeping them learning did not.

This case argues the root cause is structural: the **RTE Act 2009 is an input law, not an outcome law.** It funds toilets and teacher headcount — not pedagogy quality.

---

## Repository Structure

```
india-education-policy-case/
│
├── notebooks/
│   ├── sizing_model.ipynb         # Mincer model with charts (renders on GitHub)
│   └── state_benchmarking.ipynb   # State comparison with charts (renders on GitHub)
│
├── models/
│   └── sizing_model.py            # Mincer equation economic cost model + sensitivity analysis
│
├── data/
│   └── state_benchmarking.py      # ASER 2024 + UDISE+ state data + correlation finding
│
├── outputs/
│   └── India_Education_Case_Study.pdf   # Full 8-page case study report
│
├── requirements.txt
└── README.md
```

---

## View the Analysis

The `.ipynb` notebooks in `notebooks/` render directly on GitHub with code, output, and charts visible — no need to run anything. Start there if you just want to see the work.

## Run It Yourself

```bash
pip install -r requirements.txt

# Economic cost sizing (Mincer equation)
python models/sizing_model.py

# State benchmarking + correlation analysis
python data/state_benchmarking.py

# Or launch the notebooks
jupyter notebook notebooks/
```

---

## Key Findings

| Finding | Detail |
|--------|--------|
| Scale of problem | ~130M children learning-poor (57% of enrolled) |
| Economic cost | USD ~1.3 trillion in foregone lifetime earnings (~36% of GDP) |
| Root cause | RTE 2009 funds inputs, not learning outcomes — no accountability loop |
| Central paradox | Punjab (89% RTE compliance) saw reading *decline* −7pp; UP (62% compliance) improved +11pp by prioritising FLN pedagogy |
| Best intervention | FLN/TaRL pedagogy reform: INR 800/child/year → ~469x ROI |
| Worst ROI | Infrastructure spend: ~1–2x ROI, near-zero correlation with learning gains |

---

## Analytical Framework

**1. Issue Tree (MECE)**
Three branches — Demand, Supply, Governance — each tested with data. Supply (pedagogy quality) is the primary driver. Governance (RTE design) is the enabling driver. Demand (attendance) is improving and not the binding constraint.

**2. 5-Why Root Cause**
Children don't learn → instruction pitched wrong → teacher training is credential-based, not diagnostic → RTE defines quality by credentials → RTE was designed as an access law → no accountability loop linking funding to outcomes.

**3. Mincer Equation Sizing Model**
```
Annual wage loss/child  = median_wage × mincer_return × schooling_gap_years
PV lifetime loss/child  = annuity(annual_loss, discount_rate, working_years)
Total economic cost     = PV/child × 130M learning-poor children
```
Base case: **USD 1,334 billion** (36% of GDP). Robust across bear/base/bull scenarios.

**4. Cost-Effectiveness Comparison**

| Intervention | Cost/child/yr | Learning gain | ROI |
|---|---|---|---|
| FLN / TaRL pedagogy | INR 800 | 1.5 equiv. yrs | ~469x |
| Teacher CPD | INR 2,400 | 0.8 equiv. yrs | ~82x |
| Infrastructure | INR ~25,000 (amortised) | 0.2 equiv. yrs | ~1–2x |

**5. 100-Day Pilot Roadmap**
5 districts, 3 states. Ends with a Go/No-Go decision gate — not a national rollout claim.

---

## Data Sources

| Source | Used for |
|--------|----------|
| [ASER 2024](https://asercentre.org) | Learning outcome data by state and grade |
| [UDISE+ 2023-24](https://education.gov.in) | Enrolment, infrastructure, teacher data |
| [World Bank HCI 2024](https://www.worldbank.org/en/publication/human-capital) | Learning-Adjusted Years of Schooling (LAYS = 5.1) |
| Duflo (2001), *AER* 91(4) | Mincer return estimate (8.5%) for India-region context |
| PLFS 2023 | Wage base (INR 180,000/yr formal sector median) |
| NIPUN Bharat evaluation (MoE 2023) | FLN cost (INR 800/child/yr) and learning gain (1.5 yrs) |
| Banerjee et al. (2007, 2016, 2017) | TaRL RCT evidence base for FLN effectiveness |

---

## Caveats

- Mincer return of 8.5% is a India-region proxy (Duflo 2001); India-specific estimates range 7–10%. Sensitivity table in `sizing_model.py` covers this range.
- The model attributes the full learning gap to school quality. True causal share is likely 60–70%.
- State RTE compliance scores are composite analytical estimates built from UDISE+ state cards — not an officially published index.
- Wage base uses formal sector median; informal sector gains may differ in absolute but not directional terms.

---

*All data from publicly available sources cited above. Built for portfolio purposes.*
