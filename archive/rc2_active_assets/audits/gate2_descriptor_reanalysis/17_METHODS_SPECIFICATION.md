# Reanalysis methods specification

- Input version: immutable CLR repository v1.0.1.
- Fe(110)-like layer: excluded before analysis.
- Eligible pair set: tier-1 and tier-2 pairs only; tier-3 pairs excluded.
- Primitive endpoint: mean correctness of HOMO, LUMO and dipole calls.
- Family-balanced endpoint: equal mean of four family scores.
- Legacy nine-descriptor score: retained only as a comparator.
- Legacy ΔZ: provenance only; no common threshold used.
- New contrast axis: within-series rank of raw absolute ΔIE, scaled to 0–1.
- Upper/lower comparison: rank above/below 0.5; median and single-pair cases excluded.
- Cluster unit: literature series.
- Cluster weighting: one series, one weight.
- Bootstrap: whole-series resampling with replacement, 20000 replicates, seed 20260720.
- Additional sensitivity: leave-one-series-out and S_UPAD-excluded estimates.
- Inferential guardrail: bootstrap intervals are exploratory because only five multi-pair contrast clusters are available.
