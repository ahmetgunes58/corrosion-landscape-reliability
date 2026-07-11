# Correction notice — v1.0.1

Version 1.0.1 corrects the Fe4 direction-audit ground-truth labels in the
v1.0.0 release. The v1.0.0 Fe4 table carried `observed_higher_IE = i` for
every row instead of deriving the experimental winner from `IE_i` and
`IE_j`.

The Fe4 interaction energies and selected orientations are unchanged. The
corrected result is 3/7 OK in both neutral and lowest-energy protonated
states. MC02, MC04, MC05 and MC12 are wrong; MC06, MC07 and MC08 are correct.

The correction propagates to the Fe4 audit and summaries, master-evidence
interpretation and release regression validation. It does not change the
864-call descriptor audit, cliff-control/Holm results, finite Fe(110)-like
sentinel, r2SCAN-3c sentinel or MC02-specific figure content.

- Correction release DOI: https://doi.org/10.5281/zenodo.21314253
- Previous immutable release DOI: https://doi.org/10.5281/zenodo.21309691
- Concept DOI: https://doi.org/10.5281/zenodo.21309690
