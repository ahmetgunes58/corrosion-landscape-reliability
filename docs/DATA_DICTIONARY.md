# Data dictionary

## Canonical registries

- `canonical_series_registry_v2.csv`: 7 source series with fixed experimental conditions and corpus-boundary fields.
- `canonical_compound_endpoint_registry_v2.csv`: 27 compounds with selected-endpoint provenance.
- `canonical_pair_state_registry_v2.csv`: 90 pair-state rows = 45 eligible pairs x 2 descriptor states.
- `canonical_series_state_results_v2.csv`: series-level primary and secondary summaries.

## Call-level margin registry

`02_DESCRIPTOR_MARGIN_REGISTRY.csv` contains 810 raw descriptor-direction calls.
A1/A5/A10 are pre-specified sensitivity margins, not calibrated quantum-chemical
error bars or chemical-equivalence thresholds.

## Boolean descriptor columns

In the pair-state registry, descriptor columns such as `E_HOMO_eV` are direction
calls (1 = concordant; 0 = discordant), not the original orbital energies. Original
pairwise values and margins are retained in the 810-call margin registry and source
input matrix.

## Evidence tiers

- A: formally assessed and approximately 95% resolved
- B: formally assessed but unresolved
- C: cross-method numerically concordant; selected-endpoint uncertainty unreported
- D: one selected endpoint; uncertainty unreported

These are provenance categories, not a validated ordinal quality scale.
