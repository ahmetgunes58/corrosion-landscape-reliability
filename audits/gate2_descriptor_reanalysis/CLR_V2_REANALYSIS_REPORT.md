# CLR v2 reanalysis: descriptor families, ΔZ redesign and series-clustered statistics

## Frozen scope

- The immutable v1.0.1 repository was used as input.
- The finite Fe(110)-like sentinel is excluded from every v2 analysis and claim.
- No quantum-chemical calculation was rerun in this stage.
- Tier-3 parent-to-derivative pairs were excluded from contrast inference.
- Analysis set: 45 eligible tier-1/tier-2 pairs, two molecular states and 810 descriptor-call rows.

## 1. Descriptor dependence

All six reported global/reactivity quantities were algebraically reconstructed from HOMO and LUMO with maximum absolute residual 4.984e-07.

The gap, hardness and softness direction calls are identical for every one of the 96 pair-state units. They are therefore one directional rule, not three independent observations.

The v2 package provides two score systems:

1. **Primitive score:** equal weighting of HOMO, LUMO and dipole calls only.
2. **Family-balanced score:** equal weighting of donor/transfer, acceptor/electrophilicity, gap/softness and dipole/orientation families.

The old nine-descriptor average is retained only as a legacy comparator and is not used as an inferential sample size.

## 2. ΔZ redesign

The common legacy threshold ΔZ ≥ 1 is retired. With sample SD, the theoretical maximum is √[2(n−1)], so the same threshold has different meanings at different series sizes. The two n=2 series also had inconsistent legacy handling.

The replacement is **within-series raw-|ΔIE| rank**:

- It orders pair contrast only inside the same condition-matched series.
- It does not compare response magnitude across sources.
- It is not called an activity-cliff label.
- Upper-versus-lower-half comparisons are exploratory sensitivity analyses; the within-series median is excluded where present.
- Single-pair series cannot enter the contrast comparison.

## 3. Series-clustered results

Five multi-pair series contribute to the upper-versus-lower contrast analysis. Each series contributes one difference and therefore receives equal weight. Uncertainty is estimated by 20,000 whole-series bootstrap resamples; leave-one-series-out and S_UPAD-excluded values are also reported.

### Neutral state

- Family-balanced upper-minus-lower difference: 0.0047
- Series-bootstrap 95% interval: [-0.0842, 0.0644]
- Without S_UPAD: -0.0118
- Primitive-axis difference: -0.0178
- Primitive-axis bootstrap interval: [-0.1778, 0.0978]

**Interpretation:** no stable neutral-state direction is resolved. The result does not support a statement that higher within-series contrast lowers descriptor reliability, but the design is not an equivalence test and cannot establish absence of an effect.

### Lowest-energy protonated state

- Family-balanced upper-minus-lower difference: 0.1858
- Series-bootstrap 95% interval: [0.0683, 0.3658]
- Without S_UPAD: 0.2229
- Positive/zero/negative series: 5/0/0
- Primitive-axis difference: 0.1156
- Primitive-axis bootstrap interval: [0.0356, 0.2267]

**Interpretation:** all five series show a non-negative protonated-state difference and the exploratory mean is positive. This is the opposite of a contrast-enriched failure narrative. Because only five series clusters are available and experimental response uncertainty has not yet been filtered, this remains an exploratory pattern, not a confirmatory discovery.

## 4. MC02 after removing Fe(110)

MC02 remains a high raw-response-contrast pair within S_UPAD:

- raw ΔIE: 13.951 percentage points
- within-series contrast rank: 0.850
- maximum fingerprint Tanimoto: 0.772
- family-balanced score: 0.250 in both states
- primitive score: 0.333 in the neutral state and 0.333 in the protonated state

The family split is:

- donor/transfer family: correct
- acceptor/electrophilicity family: inverted
- gap/softness family: inverted
- dipole/orientation family: inverted

This is a **post hoc selected, multi-layer-tested local case**, not six independent descriptor failures and not a Fe(110)-supported adsorption result.

## 5. Statistical decisions for the manuscript

Remove:

- the 864-call quantity as an inferential sample size;
- aggregate Fisher exact tests and Holm-adjusted headline results;
- the shared ΔZ ≥ 1 cliff contrast;
- all finite Fe(110)-like evidence;
- “no enrichment was found” as a definitive statement.

Retain with revised language:

- pair-resolved direction mapping;
- explicit descriptor algebra and family weighting;
- series-equal summaries;
- whole-series bootstrap and leave-one-series-out sensitivity;
- MC02 as a bounded post hoc local case;
- the conclusion that the present corpus does not provide evidence for contrast-enriched descriptor failure.

## Gate 2 decision

**PASS WITH CLAIM RECONSTRUCTION.**

The descriptor-family analysis and series-clustered reanalysis are internally reproducible after removing Fe(110), retiring the common ΔZ threshold and eliminating call-level pseudo-replication. The next unresolved gate is experimental-condition and response-uncertainty auditing.
