# CLR v4.2 Figure Integration and Crosswalk Audit

- Manuscript: `Gunes_CLR_Manuscript_v4_2.docx`
- Supplementary Information: `Gunes_CLR_Supplementary_Information_v4_2.docx`
- Frozen figure source: `CLR_Q1_FINAL_FIGURES_v1_1_fix1`

- [PASS] Registry has 27 compounds — n=27
- [PASS] Registry compound IDs unique — unique=27
- [PASS] Seven source series represented — n=7
- [PASS] All registry SMILES validated
- [PASS] Prajila IE order HATD < MATD < DMATD — [94.05, 95.19, 97.02]
- [PASS] MC02 L3 > L6 source-reported IE
- [PASS] Figure 3 summary Pooled raw-9 (call-weighted) — 0.565432098765
- [PASS] Figure 3 summary Equal-series raw-9 — 0.625321239607
- [PASS] Figure 3 summary Equal-series primitive — 0.569387755102
- [PASS] Figure 3 summary A10 tie-adjusted primitive — 0.564058956916
- [PASS] Figure 4 profiles A0/A1/A5/A10 complete — ['A0', 'A1', 'A10', 'A5']
- [PASS] Figure 4 contains primitive and family-balanced endpoints
- [PASS] Figure 5 family matrix has 8 cells — n=8
- [PASS] Figure 5 provenance has MC02 tier D and Dutta tier A — [['MC02 (Upadhyay)', 'D'], ['DUT_4NPBI / DUT_PBI', 'A']]
- [PASS] Figure 5 r2SCAN axes HOMO/LUMO/gap complete
- [PASS] r2SCAN favors L3 for HOMO only
- [PASS] Manuscript contains final Figure 1 caption
- [PASS] Manuscript contains final Figure 2 caption
- [PASS] Manuscript contains final Figure 3 caption
- [PASS] Manuscript contains final Figure 4 caption
- [PASS] Manuscript contains final Figure 5 caption
- [PASS] Manuscript contains HATD < MATD < DMATD correction
- [PASS] Figure 5 nonzero-margin clarification present
- [PASS] SI contains Figure S1a
- [PASS] SI contains Figure S1b
- [PASS] Obsolete selected-15-compound S1 caption removed
- [PASS] Obsolete standalone Figure S1 caption removed
- [PASS] Version-specific manuscript v4.1 wording removed
- [PASS] Active figure captions contain no Fe layer claims
- [PASS] Manuscript has 5 inline figures — n=5
- [PASS] SI has 2 inline atlas figures — n=2

**AUDIT RESULT: PASS (31/31)**

## Integration actions
- Replaced all five manuscript figures with the frozen v1.1-fix1 PNG outputs while preserving aspect ratio.
- Replaced and expanded all manuscript captions to match the current scientific guardrails.
- Replaced the former one-page SI atlas with landscape Figures S1a and S1b.
- Updated SI Table S23 to the final figure filenames and provenance.
- Removed internal v4.1 wording where it would become stale in the submission candidate.
- Kept Fe4 and finite Fe(110)-like calculations excluded from active scientific figure claims.