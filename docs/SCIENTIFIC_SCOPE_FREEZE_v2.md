# CLR v2 Scientific Scope Freeze

## Freeze status

**SCIENTIFIC SCOPE: FROZEN**

**Change control:** No new descriptor, pair, threshold, experimental endpoint,
surface model, Fe-cluster model, or post hoc mechanistic layer may be added to
the current manuscript without reopening the audit and producing a documented
version increment.

The next permitted operations are manuscript/SI reconstruction, canonical
figure generation, repository packaging, and reviewer simulation.

## Frozen study identity

The work is a **critical methodological reliability audit** of local
electronic-descriptor directions in a purposively curated set of
condition-matched corrosion-inhibitor micro-series.

It is not:

- a global QSAR or QSPR model;
- a systematic review or representative field survey;
- a periodic adsorption study;
- a mechanistic surface-chemistry investigation;
- a universal activity-cliff analysis;
- a prevalence estimate of descriptor failure.

## Frozen empirical scope

- Seven primary-study micro-series
- Twenty-seven discrete compounds
- Forty-five Tier-1/Tier-2 eligible within-series pairs
- Ninety pair-state units across neutral and lowest-energy protonated states
- Three experimental endpoint types: EIS, PDP, and gravimetric
- No pooling of raw inhibition efficiencies across publications

Pair targets must be described as:

> the compound with the higher source-reported inhibition efficiency under the
> selected within-source experimental condition

They must not routinely be described as statistically significant experimental
winners.

## Frozen molecular descriptor architecture

### Primary primitive score

Equal mean of directional calls from:

- HOMO
- LUMO
- dipole moment

### Primary family-balanced score

Equal mean of four families:

1. donor/transfer: HOMO, electronegativity, and ΔN
2. acceptor/electrophilicity: LUMO and electrophilicity
3. gap/softness: one representative gap call
4. dipole/orientation: dipole moment

The nine-descriptor raw score is retained only as a legacy comparator.

## Frozen statistical architecture

- Series is the cluster and equal-weighting unit.
- Whole-series bootstrap is the principal interval procedure.
- Leave-one-series-out analysis is mandatory.
- Tier-3 parent-to-derivative pairs are excluded from contrast inference.
- Shared sample-SD ΔZ≥1 is retired.
- Fisher/Holm call-level inference is removed.
- The 864 descriptor calls are provenance records, not an inferential sample size.
- Within-series raw |ΔIE| rank is an exploratory contrast axis, not an
  activity-cliff label or uncertainty substitute.

## Frozen experimental-evidence architecture

Evidence tiers:

- A: formally assessed and resolved
- B: formally assessed but unresolved
- C: cross-method numerically concordant; uncertainty unreported
- D: selected single-endpoint ordering; uncertainty unreported

Formal selected-endpoint uncertainty is available only for the Dutta series.
Cross-method concordance is descriptive sensitivity evidence and cannot replace
replicate uncertainty.

## Frozen computational-layer disposition

### Removed

- finite Fe(110)-like layer
- Fe4 interaction-energy layer
- all surface-convergence and Fe-coordination claims
- Fe-derived MC02 support

### Retained with strict limitation

The r2SCAN-3c layer is retained only as an eight-compound neutral
fixed-xTB-geometry single-point molecular method-sensitivity sentinel.

For MC02, it may support only that the selected neutral HOMO versus LUMO/gap
directional split persisted after changing the electronic-structure method.
It is not independent validation and does not test protonation, protomers,
conformers, adsorption, or mechanism.

## Frozen headline interpretation

- Neutral contrast behaviour is unresolved.
- The unfiltered protonated positive contrast is exploratory and sensitive to
  minimum-|ΔIE| filtering.
- No field-wide failure enrichment or protonation-improvement claim is allowed.
- MC02 is a bounded post hoc local diagnostic case, not the sole novelty of the paper.
- The primary contribution is an auditable framework that integrates descriptor
  dependence, series clustering, condition matching, and experimental evidence quality.

## Frozen manuscript objective

> To determine how local electronic-descriptor direction reliability should be
> audited within condition-matched corrosion-inhibitor micro-series when
> descriptor dependence, nested pair structure, and uneven experimental
> uncertainty are explicitly accounted for.

## Next authorized operation

Reconstruct manuscript v4 and the Supporting Information from the canonical v2
registries. No further calculation gate remains open.
