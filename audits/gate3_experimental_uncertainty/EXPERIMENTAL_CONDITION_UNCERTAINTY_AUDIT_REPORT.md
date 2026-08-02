# Experimental-condition and uncertainty audit

## Scope

This audit verifies the selected experimental endpoint used for all seven condition-matched literature series, checks source-to-repository transcription, inventories replicate and uncertainty reporting, propagates the only available selected-endpoint uncertainty, tests cross-method direction concordance, and assesses the sensitivity of the v2 series-clustered contrast to minimum raw-ΔIE filters.

The finite Fe(110)-like layer remains excluded.

## Condition and endpoint integrity

- All seven series use one fixed condition across the compounds compared inside that series.
- All 27 repository inhibition-efficiency values match the values reported in the selected source tables.
- Selected endpoints are heterogeneous across sources: three EIS series, three potentiodynamic-polarization series and one gravimetric series. Raw efficiencies therefore remain non-poolable across sources.
- The Gopi source contains an internal concentration-unit discrepancy: Table 1 says M, while the text and figure identify the tested range as mM. The audit adopts 0.30 mM.
- The Prajila Table 3 MATD 303 K/400 ppm corrosion-rate cell appears anomalous, while its Rct and IE are mutually consistent.
- Odewole's NPPABT source IE of 64.93% is not exactly reproducible from the rounded corrosion-rate values shown in the table; the source-reported IE is preserved.

## Experimental uncertainty

Only the Dutta series reports the selected endpoint in triplicate with mean ± SD for the underlying EIS resistance. Thus:

- 10 of 45 eligible pair directions are formally uncertainty-assessable.
- 9 of those 10 have an approximate propagated 95% interval that excludes zero.
- DUT_2APBI versus DUT_PBI is not resolved at that level.
- The remaining 35 eligible pairs are source-reported directions whose experimental uncertainty cannot be formally assessed from the publications.

Odewole states that gravimetric analyses were performed in triplicate, but no SD, SE or CI is supplied. Gopi states triplicate weight-loss measurements, whereas the selected endpoint is potentiodynamic polarization and has no reported uncertainty.

## Cross-method robustness

Five series provide complete numeric rankings from a second electrochemical method:

- Dutta: EIS versus PDP
- Okey: PDP versus EIS
- Prajila: EIS versus PDP
- Gopi: PDP versus EIS
- Indazole: PDP versus EIS

All 26 possible within-series pair directions agree across the two methods; 23 of these are in the v2 eligible pair set. This is useful descriptive support, but it does not replace replicate-level uncertainty.

## Evidence tiers for the 45 eligible pairs

- A — formally resolved: 9
- B — formally assessed but unresolved: 1
- C — cross-method concordant, uncertainty unreported: 13
- D — single selected endpoint, uncertainty unreported: 22

MC02 belongs to Tier D. Its source-reported separation is 13.951 percentage points, so it survives all 0.5, 1, 2 and 5 percentage-point magnitude filters, but it cannot be called statistically resolved because the source does not report uncertainty for the selected EIS endpoint.

## Impact on the series-clustered contrast

Removing small-response pairs changes the earlier protonated-state pattern:

- no filter: five positive/non-negative series;
- ΔIE ≥ 0.5 or ≥ 1.0 pp: S_UPAD becomes negative;
- ΔIE ≥ 2.0 pp: only four series retain an upper/lower contrast, and both S_UPAD and S_OKEY are negative, although the equal-series mean remains positive.

Therefore the positive protonated contrast is threshold-sensitive and must not be presented as a stable discovery. The neutral-state result remains unresolved.

## Gate 3 decision

**CONDITIONAL PASS — SOURCE-REPORTED DIRECTION AUDIT ONLY.**

The phrase “condition-matched” is supportable. The corpus also supports pair-resolved auditing of source-reported directions and an explicit evidence-tier framework. It does not support treating all pair winners as experimentally significant or uncertainty-resolved.

Required manuscript changes:

1. Replace “experimentally better compound” with “compound having the higher source-reported IE under the selected condition”, except where formal uncertainty is available.
2. Add the complete series-condition and endpoint-provenance table to the SI.
3. Add the uncertainty evidence tier to every pair.
4. Exclude or separately flag DUT_2APBI/DUT_PBI in uncertainty-resolved sensitivity analyses.
5. Describe MC02 as a large but uncertainty-unreported, post hoc selected local case.
6. Remove the headline claim that the protonated contrast is consistently positive across all series.
7. Retain cross-method concordance as descriptive sensitivity evidence only.
