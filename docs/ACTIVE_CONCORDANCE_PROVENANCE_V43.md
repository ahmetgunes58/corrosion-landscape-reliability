# Active descriptor-concordance provenance in v4.3-CS

The v4.2/rc2 helper table named `03_DESCRIPTOR_CALL_CONCORDANCE.csv` originated from a historical 96-unit diagnostic corpus. It is preserved only inside `archive/rc2_active_assets/`.

The active v4.3-CS file at both:

- `data/descriptor/03_DESCRIPTOR_CALL_CONCORDANCE.csv`
- `audits/gate2_descriptor_reanalysis/03_DESCRIPTOR_CALL_CONCORDANCE.csv`

was rebuilt directly from `data/canonical/canonical_pair_state_registry_v2.csv` after filtering to the 45 eligible Tier-1/Tier-2 pairs and both descriptor states. It contains 36 unique descriptor pairs, each evaluated over exactly 90 pair-state units. This active table is the direct numerical source for Figure 3B and the manuscript call-identity statements.
