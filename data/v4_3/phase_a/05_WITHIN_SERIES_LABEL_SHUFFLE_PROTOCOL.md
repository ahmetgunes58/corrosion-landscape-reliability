# Within-series compound-label shuffle reference - frozen protocol

**Project:** Corrosion Landscape Reliability (CLR), v4.3-CS Phase A  
**Protocol status:** FROZEN BEFORE EXECUTION  
**Authority:** `CLR_V4_3_CS_MASTER_HANDOFF_2026-08-01.md`  
**Frozen manuscript/repository authorities:** manuscript v4.2; repository v2.0.0-rc2  

## Purpose

Calibrate the observed neutral primitive directional-concordance score against a corpus-specific randomization reference without treating 810 descriptor calls or 45 nested pairs as independent observations. The result is named the **within-series label-shuffle reference**; it is not universal chance accuracy, external validation, or population inference.

## Frozen analysis population

- Seven literature series.
- All 27 compounds in the frozen compound-endpoint registry are retained in their original series.
- The eligible pair graph is fixed to the 45 Tier-1/Tier-2 `cliff_eligible` pairs in the canonical registry.
- The 90 pair-state registry and 810 eligible descriptor calls are not altered.
- Neutral molecular descriptors are the primary layer.
- Only the primitive descriptors are scored: HOMO, LUMO, and dipole.
- Descriptor values, favourable-direction rules, A10 tie flags, pair graph, series membership, and equal-series weighting are fixed.
- The Gopi parent compound `GOP_TA`, although absent from the eligible Tier-1/Tier-2 graph, remains in the four-compound Gopi label-permutation set. It can receive or donate a shuffled inhibition-efficiency label, while only the three frozen eligible Gopi edges are scored.

## Randomization operation

Within each series independently, permute the frozen source-reported inhibition-efficiency labels among all compounds in that series. Compound identities, descriptor values, molecular states, and eligible edges remain fixed. For each shuffled assignment, the higher shuffled inhibition-efficiency label defines the pair winner on every frozen eligible edge.

No cross-series label exchange is permitted. No descriptor value is shuffled. No new pair is created. No Tier-3 edge is scored.

## Score definitions

For each eligible neutral pair and primitive descriptor:

- A0: score 1 when the frozen descriptor nomination matches the shuffled pair winner, otherwise 0.
- A10: if the frozen A10 margin rule classifies the descriptor call as indeterminate, assign 0.5 neutral credit; otherwise assign 1 or 0 as above.

The pair primitive score is the mean of HOMO, LUMO, and dipole call scores. The series score is the mean across eligible pairs in that series. The overall score is the unweighted mean of the seven series scores.

## Enumeration plan

Use exact enumeration within each series and exact convolution of the seven series-level score distributions. Series permutation counts are factorials of the full frozen series sizes: 7!, 5!, 4!, 4!, 3!, 2!, and 2!, as applicable. The joint reference therefore represents every permitted series-wise label assignment, summarized by weighted score multiplicities rather than iterated as a flat Cartesian product.

Report separately for A0 and A10:

- observed equal-series neutral primitive score;
- exact null mean;
- exact weighted 2.5th and 97.5th percentiles;
- number of joint label assignments;
- number of assignments with score greater than or equal to observed;
- upper-tail randomization p-value with the +1 correction: `(N_ge + 1) / (N_total + 1)`.

Discrete weighted quantiles use the smallest score whose cumulative probability is at least the requested probability.

## Interpretation guardrails

- Do not call the reference a universal chance benchmark.
- Do not call the result predictive accuracy or external validation.
- Do not infer field-wide performance from seven purposively curated series.
- Do not treat pair rows, descriptor calls, or permuted assignments as independent experimental observations.
- If the observed score is not extreme, use: “The audited primitive score did not exceed the within-series label-shuffle reference in this seven-series corpus.”
- If the observed score is extreme, report the exact randomization result without field-wide generalization.
- The series-resampling sensitivity interval remains descriptive and is not converted into a calibrated confidence interval.

## Reproducibility and audit

The execution script must verify this protocol file’s SHA-256 before calculation and write the verified hash into every result row. An independent audit implementation must reproduce the exact summary from the frozen source files.
