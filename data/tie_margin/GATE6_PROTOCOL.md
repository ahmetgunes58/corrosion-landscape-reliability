# Gate 6 — Descriptor numerical-margin and tie-sensitivity protocol

## Trigger

The pre-submission red-team audit identified one unresolved statistical risk:
an arbitrarily small descriptor difference received the same binary correct/wrong
weight as a large difference.

## Scope

Gate 6 reopens only the numerical-margin treatment of the already frozen
810 eligible descriptor-direction calls:

- 45 Tier-1/Tier-2 pairs
- two molecular states
- nine descriptor calls per pair-state
- 90 pair-state units

No compound, pair, experimental endpoint, descriptor, protonation state,
surface model or mechanistic layer is added.

## Absolute margin grid

A fixed unit-aware sensitivity grid is applied:

- A1: reporting-scale margin
- A5: fivefold moderate margin
- A10: tenfold conservative stress margin

The thresholds are sensitivity settings, not calibrated xTB error bars,
equivalence bounds or claims of chemical insignificance. No threshold is selected
as an optimum from the outcome.

## Relative margin grid

A secondary dimensionless audit identifies calls whose absolute margin is at most
5%, 10% or 25% of the median absolute margin for the same descriptor and
molecular state.

## Tie treatment

Primary rule:

> A tied or indeterminate descriptor call contributes 0.5.

This avoids converting an uncertain sign into either a success or failure and
preserves the original score denominator.

Secondary rule:

> Tied calls are excluded from the denominator.

This is reported only as a diagnostic because selective exclusion can inflate
apparent concordance when low-margin calls are systematically difficult.

## Recomputed endpoints

- primitive score: mean of HOMO, LUMO and dipole calls
- family-balanced score:
  - donor/transfer
  - acceptor/electrophilicity
  - gap/softness
  - dipole/orientation
- equal-series overall score
- upper-minus-lower within-series contrast
- whole-series resampling sensitivity intervals
- leave-one-series-out contrast
- MC02 margin stability

## Decision rules

1. Overall-score robustness passes when the score architecture and qualitative
   interpretation do not materially change across A1–A10.
2. A contrast cannot remain a headline result when its sign, magnitude, interval
   or series-sign pattern depends on the tie policy.
3. MC02 passes the margin audit only when its descriptor-class split remains
   determinate at A10.
