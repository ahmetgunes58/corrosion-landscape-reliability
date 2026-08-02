# Reproducibility limits

## Fully machine-checkable in this release

- canonical series, compound, pair-state and series-state registries;
- descriptor-family and primitive scores;
- equal-series summaries;
- whole-series resampling and leave-one-series-out outputs;
- experimental provenance/evidence tiers;
- Gate 6 numerical-margin tables;
- selected r2SCAN-3c input/output parsing;
- figure source tables and final outputs;
- release checksums and active-content policy checks.

## Not reconstructed retrospectively

- a systematic-review screening denominator or complete historical exclusion log;
- unreported replicate uncertainty from the primary experimental papers;
- complete fingerprint-generation settings from the earliest exploratory stage;
- pH-dependent speciation, counterion, ionic-strength or explicit-electrolyte ensembles;
- valid periodic surface adsorption thermodynamics.

The Gate 2 analysis launcher in the earlier audit package was a compact settings
record rather than the exact full historical execution script. Version 2 therefore
includes a new transparent core reproduction script that recomputes the frozen
primary summaries from the archived call matrix and canonical registries.
