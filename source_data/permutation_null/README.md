# Permutation-null release layer

This folder exposes the frozen machine-readable endpoint summary and the interpretation guardrail used in the manuscript/SI:

- `permutation_null_summary_v03.csv`
- `permutation_null_interpretation_v03.txt`

The analysis used 20,000 within-series label shuffles with seed `20260708`, while holding the structural pair graph, similarities and tier assignments fixed. The summary is a release-aligned machine-readable transcription of the locked endpoints in the interpretation file.

The full 20,000-row permutation distribution and the original calculation scratch environment are not redistributed in this release. The permutation layer therefore supports endpoint verification and claim bounding; it is not presented as a fresh discovery computation within the public reporting-layer rebuild.
