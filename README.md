# Corrosion Landscape Reliability — canonical v2.0.0

**Version:** 2.0.0  
**Status:** final public archive aligned to manuscript/SI v4.3-CS
**Version DOI:** [10.5281/zenodo.21755325](https://doi.org/10.5281/zenodo.21755325)  
**Author:** Ahmet Güneş  
**ORCID:** 0000-0003-0966-4025

## Purpose

This repository supports a condition-matched reliability audit of electronic-descriptor interpretations in corrosion-inhibitor series. It quantifies how algebraically repeated frontier-orbital information changes apparent multi-descriptor agreement and tests the remaining primitive summary against a frozen within-series label-shuffle reference.

## Audited corpus and principal results

- 7 literature series, 27 compounds and 45 eligible within-series pairs;
- 90 neutral/protonated pair-state units and 810 descriptor-direction calls retained as provenance, not independent inferential units;
- exact same-compound nomination by gap, hardness and softness in 90/90 pair-state units;
- equal-series raw-nine A0 score 0.6253, family-balanced A0 score 0.5868 and primitive A0 score 0.5694;
- aggregation difference raw-nine minus primitive: +0.0559;
- frozen within-series label-shuffle upper-tail p(+1): 0.0813 for primitive A0 and 0.0638 for primitive A10;
- seven-series heterogeneity retained explicitly rather than collapsed into call-level inference;
- auditable experimental reporting checklist coverage and bounded local MC02/Dutta/Prajila interpretations.

## Core guardrails

This is a purposively curated methodological case-study corpus. It is not a global predictive QSAR, systematic review, representative field survey, universal chance-accuracy estimate, periodic adsorption study or surface-mechanism validation. Pair-state calls are not independent evidence units. The invalidated finite Fe(110)-like and Fe4 interaction-energy layers remain only as forensic audit trails. r2SCAN-3c is retained only as a selected neutral fixed-geometry molecular method-sensitivity check.

## Repository map

- `data/canonical/` — frozen canonical registries
- `data/v4_3/` — v4.3 dependency, score-decomposition, label-shuffle and checklist outputs
- `data/experimental/`, `data/descriptor/`, `data/tie_margin/` — active audit tables
- `figures/` — active Figures 1-5 and S1a/S1b/S2-S4, source data and scripts
- `manuscript/` — audited v4.3-CS manuscript, SI and Highlights candidate files
- `manuscript_crosswalk/` — numeric, claim and render audits
- `archive/rc2_active_assets/` — prior rc2 active assets retained for provenance only
- `audits/` — Gates 1-6 and v4.3-CS audit records
- `reproduce.py` — standard-library one-command verification of headline values

## One-command numerical verification

```bash
python reproduce.py
```

This verifies corpus counts, four headline scores, the +0.0559 aggregation difference, exact gap/hardness/softness identity, label-shuffle p-values, checklist counts and manuscript headline-number tokens.

## Full release validation

```bash
python scripts/validation/validate_release_v43_v200.py
```

## Figure regeneration

`reproduce.py` verifies the numbers, not pixel identity. Active figure-generation scripts and their source tables are stored under `figures/scripts/` and `figures/source_data/`. Rendering can vary slightly with Matplotlib/font versions; numerical source-data equality is the binding criterion.


## Final figure freeze

Figure correction work is closed. `Figure2_audit_workflow_v43_Q1_FINAL` contains exactly three dashed checkpoint mappings: Descriptor audit to descriptor information lineage; Reliability outputs to the within-series label-shuffle reference; and Reliability outputs to the proposed minimum reporting checklist. `Figure3_algebraic_redundancy_Q1_FINAL` is the author-approved Q1 REV3 asset. The manuscript, figure directory and checksum manifests use identical files.

## Archived release identifier

The final public archive is version `2.0.0` with version-specific DOI [10.5281/zenodo.21755325](https://doi.org/10.5281/zenodo.21755325). The previous published version remains linked through Zenodo versioning and the historical rc2 active assets remain under `archive/rc2_active_assets/` for provenance only.

## Licences

- Code: MIT (`LICENSE-CODE`)
- Author-generated data, documentation and figure provenance: CC BY 4.0 (`LICENSE-DATA.md`)
- Third-party executables and copyrighted literature PDFs are not included.
