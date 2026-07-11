# Fe4 direction-audit correction - v1.0.1

## Root cause

The v1.0.0 Fe4 direction-audit table carried `observed_higher_IE = i`
for every row instead of deriving the experimental winner from `IE_i`
and `IE_j`. The Fe4 interaction energies and orientation selections were
not changed.

## Corrected logic

- Experimental winner: the higher of `IE_i` and `IE_j`.
- Fe4-predicted winner: the more negative of `Eint_i_eV` and `Eint_j_eV`.
- Direction call: equality of the experimental and Fe4-predicted winners.

## Corrected result

Both neutral and lowest-energy protonated states give 3/7 OK (0.4286).
The wrong pairs are MC02, MC04, MC05 and MC12; the correct pairs are
MC06, MC07 and MC08.

## Scope of the correction

The correction updates the Fe4 audit, interpreted table, aggregate summary,
pair-stability summary, next-action note, master-evidence table, master-evidence
summary and release validation invariants. The descriptor audit, cliff-control
statistics, Fe(110)-like sentinel, r2SCAN-3c sentinel and MC02-specific figure
content are unchanged.

Because the Fe4 and Fe(110)-like proxy sets contain only seven and six pairs,
respectively, their OK-rates are diagnostic stress-test summaries rather than
accuracy estimates for finite-cluster adsorption models.
