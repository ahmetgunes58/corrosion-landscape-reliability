# Gate 6 definitive descriptor tie/margin audit

## Gate decision

**PASS WITH CLAIM REFINEMENT**

The overall equal-series descriptor-concordance architecture is not driven by
arbitrarily small numerical differences. However, the upper-versus-lower
within-series contrast is sensitive to the tie policy and must not remain a
headline inference.

## Audit population

- 45 Tier-1/Tier-2 pairs
- two descriptor states
- 90 pair-state units
- nine descriptor calls per pair-state
- 810 eligible raw calls
- no new compounds, endpoints, descriptors or models

## Tie prevalence

Using the absolute unit-aware grid:

- A1 reporting scale: **59/810**
  (7.3%) calls indeterminate
- A5 moderate margin: **154/810**
  (19.0%) calls indeterminate
- A10 conservative stress: **274/810**
  (33.8%) calls indeterminate

Gap, hardness and softness remain strongly coupled in both their signs and
low-margin status, reinforcing the decision not to count all nine descriptors
as independent votes.

## Overall equal-series scores

With primary neutral 0.5 credit for tied calls:

| State | Endpoint | A0 | A10 | Absolute change |
|---|---:|---:|---:|---:|
| neutral | primitive | 0.5694 | 0.5641 | 0.0053 |
| neutral | family-balanced | 0.5868 | 0.5592 | 0.0276 |
| protonated | primitive | 0.6200 | 0.6137 | 0.0062 |
| protonated | family-balanced | 0.6576 | 0.6414 | 0.0162 |

Across A1, A5 and A10, the maximum deviation from the A0 baseline is:

- neutral primitive: **0.0108**
- neutral family-balanced: **0.0276**
- protonated primitive: **0.0136**
- protonated family-balanced: **0.0162**

The qualitative conclusion therefore survives: the selected heuristic directions
show moderate, not near-perfect, local concordance.

## Within-series contrast

### Neutral state

Primitive contrast changes from
**-0.0178** at A0 to
**+0.0367** at A10.

Family-balanced contrast changes from
**+0.0047** at A0 to
**+0.0669** at A10.

Intermediate profiles can produce a positive contrast, whereas the no-tie
primitive estimate is slightly negative. The series-sign pattern also changes.
The neutral contrast is therefore not stable to numerical-margin handling.

### Protonated state

Primitive contrast changes from
**+0.1156** at A0 to
**+0.0989** at A10.

Family-balanced contrast changes from
**+0.1858** at A0 to
**+0.1161** at A10.

The positive average remains visible, but its magnitude attenuates and individual
series become mixed. Together with the earlier minimum-|ΔIE| sensitivity, this
pattern remains exploratory and must not support a claim that protonation
improves descriptor reliability.

## Tie-rule effect

Removing tied calls from the denominator is not neutral. At A10 it increases the
equal-series score relative to 0.5 neutral credit by as much as:

- **0.1318**

This demonstrates selection-induced score inflation. The manuscript should use
neutral 0.5 credit as the primary rule and report the indeterminate-call fraction.

## MC02

All 18 MC02 descriptor calls across neutral and protonated states remain
determinate at A10. The smallest ratio of raw margin to its A10 threshold is:

- **2.95**

Thus, the MC02 descriptor-class split is not a rounding-scale or low-margin
artefact. Its other limitations remain unchanged: it is post hoc selected,
belongs to experimental provenance class D, and lacks reported selected-endpoint
uncertainty.

## Manuscript consequence

1. Retain the overall equal-series primitive and family-balanced results.
2. Add the numerical-margin protocol and indeterminate-call fractions.
3. Do not headline either upper-versus-lower contrast.
4. Keep the protonated contrast explicitly exploratory.
5. Keep MC02 as a compact worked example rather than confirmatory evidence.
6. Do not describe A1-A10 as numerical error bars or chemical-equivalence bounds.

## Gate closure

**Gate 6 is CLOSED: PASS WITH CLAIM REFINEMENT.**

The next authorized step is manuscript v4.1 and SI revision using the Gate 6
results and the prior red-team action list.
