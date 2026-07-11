# CLR v3.4 statistical update

This patch adds Holm-adjusted p values for the six frozen state-specific aggregate Fisher exact contrasts reported in manuscript Table 4 and Supplementary Table S10.

- Raw p values are copied from `cliff_noncliff_reliability_summary_by_scope_state_v03.csv`.
- Adjustment family: six frozen aggregate tests (three contrast definitions × two protonation states).
- Procedure: Holm step-down family-wise error control.
- No descriptor calls, pair assignments, bootstrap intervals, figures, or scientific conclusions were changed.

The two raw p values below 0.05 become 0.105 and 0.078 after adjustment; neither remains below 0.05. All observed rate differences are opposite to the hypothesised cliff-enriched failure direction.
