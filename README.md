# HLTH-20046: Lean 4 Mathematical Model Formalization for HLTH-20046: HLTH-20046: Formal HIV–Mental Health Integration & Syndemic Suppression Theory (Lean 4)

[![Verify Lean 4](https://github.com/sntntHb/hlth-20046-hiv-mental-health-integration-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20046-hiv-mental-health-integration-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25473236.svg)](https://doi.org/10.5281/zenodo.25473236)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) theoretical model formalization inspired by **HLTH-20046** (Sylvia Kaaya, Eddy Eustache, Ilana Lapidos-Salaiz, Seggane Musisi, Christina Psaros, and Lawrence Wissow, *"Grand Challenges: Improving HIV Treatment Outcomes by Integrating Interventions for Co-Morbid Mental Illness"*, *PLOS Medicine*, 10(5): e1001447, May 2013, `doi:10.1371/journal.pmed.1001447`).

## Main Formalized Theorems (`HIVMentalHealthIntegrationResolution.lean`)
1. `syndemic_viral_suppression_deficit`: Exact population viral-suppression deficit $v q (a_0 - a_1) > 0$ induced by untreated co-morbid mental illness.
2. `integrated_care_retention_adherence_supermodularity` & `integrated_vs_siloed_referral_gain`: Strict retention–adherence supermodularity ($\Delta r \Delta a > 0$) and exact viral-suppression advantage of co-located integration over siloed referral.
3. `u_equals_u_epidemic_threshold_crossing`: Exact $U = U$ treatment-as-prevention reduction in $R_{\mathrm{eff}}$ and exact threshold characterization $R_{\mathrm{eff}}(V) < 1 \iff (c \beta_U - 1)/(c(\beta_U - \beta_S)) < V$.
4. `task_shifting_cost_effectiveness_dominance` & `multi_clinic_suppression_gain`: Strict cost-per-virally-suppressed-patient dominance of stepped-care task-shifting and `finSum` multi-clinic aggregate suppression gain.
5. `hiv_mental_health_integration_witness`: Concrete verified `RatQ` witness crossing $R_{\mathrm{eff}} > 1 \to R_{\mathrm{eff}} < 1$ under integrated mental-health care.

## Verification
```bash
lean -o HIVMentalHealthIntegrationResolution.olean HIVMentalHealthIntegrationResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25473236`](https://doi.org/10.5281/zenodo.25473236)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25473235`](https://doi.org/10.5281/zenodo.25473235)

## Scope & Limitations

This repository provides a standalone Lean 4 (`v4.36.0`, `Init`-only) formalization of a theoretical mathematical model inspired by the cited literature. The machine-checked proofs establish properties of the formal mathematical model itself and **do not claim to resolve the underlying empirical, clinical, epidemiological, or public-health policy open problems** discussed in the referenced work.
