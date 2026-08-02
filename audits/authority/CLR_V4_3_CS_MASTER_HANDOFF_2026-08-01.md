# CLR v4.3 Corrosion Science Strengthening — Master Handoff

**Authority date:** 2026-08-01  
**Project:** Corrosion Landscape Reliability (CLR)  
**Author:** Ahmet Güneş  
**Target journal for the controlled Q1 attempt:** *Corrosion Science*  
**Current manuscript authority:** v4.2  
**Current repository authority:** v2.0.0-rc2  
**Next planned manuscript:** v4.3-CS  
**Next planned repository release candidate:** v2.0.0-rc3

---

## 1. Executive decision

The v4.2 manuscript is scientifically defensible but became too defensive and too method-list driven. The v4.3-CS revision will **restore scientific impact without restoring invalidated claims**.

The central novelty will not be “algebraic dependence exists”; that is known from the descriptor formulas. The central novelty will be:

> **Quantifying how repeated weighting of algebraically related electronic descriptors changes apparent agreement with condition-matched corrosion-inhibition rankings, and defining an evidence-qualified reporting architecture that prevents this inflation from being mistaken for independent chemical support.**

No new quantum-chemical calculations, no external holdout, no prevalence review, and no Fe-derived scientific claims will be added.

---

## 2. Current authoritative scientific architecture

- Seven condition-matched primary-study micro-series.
- 27 unique compounds.
- 45 eligible Tier-1/Tier-2 within-series pairs.
- 90 pair-state units (45 pairs × neutral/protonated-lowest).
- 810 eligible descriptor calls (90 × 9 descriptors).
- Neutral molecular layer is primary.
- Lowest-energy protonated layer is exploratory SI sensitivity only.
- Primary score: equal-series mean of HOMO, LUMO and dipole direction calls.
- Secondary score: equal mean of four interpretive descriptor families.
- Series is the cluster and generalization unit.
- Whole-series resampling and LOSO are sensitivity procedures, not calibrated population inference.
- A1/A5/A10 numerical margins assign 0.5 neutral credit to indeterminate calls in the primary sensitivity analysis.
- MC02 L3/L6 remains a bounded, post hoc, evidence-tier-D worked example.
- Dutta 4NPBI/PBI is the formally resolved evidence-tier-A comparator.
- r2SCAN-3c remains a selected neutral fixed-xTB-geometry method-sensitivity check, not independent validation.

### Current headline values

- Pooled neutral raw-nine call-weighted score: 0.565432098765.
- Equal-series neutral raw-nine score: 0.625321239607.
- Equal-series neutral primitive A0 score: 0.569387755102.
- Equal-series neutral primitive A10 score: 0.564058956916.
- Equal-series neutral family A0 score: 0.5867913832.
- Equal-series neutral family A10 score: 0.5591553288.
- A1/A5/A10 indeterminate calls: 59 / 154 / 274 of 810.
- Neutral primitive series-resampling sensitivity interval at A0: approximately 0.471–0.661.
- Neutral primitive LOSO range: 0.535–0.609.
- Neutral series scores span approximately 0.333–0.778.

Important: the 0.471–0.661 range is a **series-resampling sensitivity interval**, not a calibrated confidence interval. Its inclusion of 0.5 must not by itself be translated into “no better than chance.”

---

## 3. Non-negotiable scientific guardrails

1. Fe4 and finite Fe(110)-like layers remain invalidated and excluded from active conclusions.
2. No Fe interaction energy, adsorption rate, convergence claim or mechanistic support may return to the manuscript.
3. The manuscript may retain one transparency sentence:
   > Earlier finite-cluster interaction-energy layers failed internal geometry, charge, gradient, orientation and spin-state consistency checks and were therefore excluded before interpretation; their audit trail remains in the repository.
4. Raw inhibition efficiencies are never pooled across publications or experimental methods.
5. The 810 calls are not 810 independent observations.
6. The 45 pairs are nested within only seven independent literature series.
7. MC02 is not a universal p-NO2 rule and is not a formally uncertainty-resolved endpoint.
8. r2SCAN-3c is not independent validation, not a geometry benchmark and not a surface calculation.
9. One protonated minimum is not a strong-HCl speciation model.
10. Similarity and MMP labels remain structural context, not a universal activity-cliff inference.
11. No field-prevalence claim is permitted because the corpus is purposively curated and the historical screening denominator is unavailable.
12. “Standard” should be avoided for the reporting proposal. Use “proposed minimum reporting checklist” or “minimum information framework.”
13. “The field counts nine independent votes” is too broad without prevalence evidence. Use:
   > When algebraically related quantities are tabulated or averaged as separate descriptors, the same frontier-orbital information receives repeated weight.

---

## 4. Why the Corrosion Science version needs strengthening

The current v4.2 manuscript is only 11 rendered pages and its strongest findings are dispersed across Methods, guardrails and limitations. Its title and abstract foreground the audit machinery rather than the general corrosion-science consequence. The revision must answer the editor’s likely question:

> “The algebraic identities are known; what is new here?”

The answer must be explicit:

- Known: gap, hardness and softness are algebraically linked; chi, omega and deltaN reuse HOMO/LUMO information.
- New contribution: the manuscript **quantifies the impact of that repeated information on apparent descriptor concordance under a controlled, condition-matched, series-clustered audit**.
- Under identical equal-series weighting, the raw-nine score is 0.6253 and the low-redundancy primitive score is 0.5694, a difference of approximately +0.0559 attributable to the choice to retain repeated descriptor information in the summary.
- This difference must be called an “aggregation effect” or “apparent concordance increase under redundant weighting,” not universal inflation across all possible datasets.

---

## 5. V4.3-CS analysis plan — Phase A must precede rewriting

### Phase A1. Descriptor-dependence taxonomy

Create a formal three-level dependence classification:

**Level 1 — Primitive inputs**
- HOMO
- LUMO
- Dipole

**Level 2 — Algebraically identical directional family at A0**
- Gap = LUMO − HOMO
- Hardness eta = gap / 2
- Softness S = 1 / eta

Under the frozen favourable-direction rules (lower gap, lower eta, higher S), these three descriptors produce identical raw A0 direction calls. Tie status under A1/A5/A10 must be examined separately because unit-specific margins can alter indeterminate classifications.

**Level 3 — Shared-information but functionally non-identical derivatives**
- Electronegativity chi = −(HOMO + LUMO) / 2
- Electrophilicity omega = chi² / (2 eta)
- deltaN = (PhiFe − chi) / (2 eta), with PhiFe = 4.82 eV in the frozen registry

These reuse HOMO/LUMO and eta information but do not necessarily generate identical pair directions. They must be labelled “shared-information,” not “identical.”

### Phase A2. Call-identity analysis

Generate a 9 × 9 call-identity matrix using the **810 eligible calls only**:

- Start from `descriptor_direction_audit_matrix_all_pairs_v03.csv`.
- Filter to eligible Tier-1/Tier-2 pairs; do not include the 3 Tier-3 pairs that make the historical source file 864 rows.
- Primary matrix: A0 raw direction-call identity across all 90 eligible pair-state units.
- Secondary SI matrices: neutral-only 45 units and protonated-lowest-only 45 units.
- Cell value: proportion of pair-state units on which two descriptors nominate the same compound.
- Visually distinguish:
  - solid outline: mathematically/directionally identical block (gap/eta/S at A0);
  - dashed/shared-information annotation: chi/omega/deltaN and frontier inputs;
  - independent-formula branch: dipole.

Do not use a simple correlation heatmap as the sole evidence. Correlation is data-range dependent and weaker than deterministic formula lineage.

### Phase A3. Quantify the aggregation consequence

Construct a same-weighting comparison:

- Equal-series raw-nine A0: 0.625321239607.
- Equal-series family-balanced A0: 0.5867913832.
- Equal-series primitive A0: 0.569387755102.
- Equal-series primitive A10: 0.564058956916.

Primary contrast:

- Equal-series raw-nine minus equal-series primitive = approximately +0.05593.

This is the quantified novelty. The pooled raw-nine value 0.5654 must not be used for this specific contrast because it changes both descriptor weighting and series weighting.

### Phase A4. Calibrate the 0.569 score against an explicit null

Do not infer “chance” merely because a descriptive sensitivity interval includes 0.5.

Create and freeze a **within-series compound-label permutation reference** before execution:

- Preserve the seven series, compound structures, descriptor values, eligible pair graph, score definitions and equal-series weighting.
- Within each series, permute the source IE labels among compounds.
- Recompute pair winners and the equal-series primitive score.
- Run at least 100,000 reproducible permutations with a fixed seed, or exact enumeration where computationally practical.
- Report null mean, 2.5th–97.5th percentiles and an upper-tail randomization p-value using the +1 correction.
- Repeat for A0 and A10 primitive scores; family-balanced may be secondary.
- Name the result “within-series label-shuffle reference,” not universal chance accuracy.

Decision language must follow the result:

- If observed is not extreme: “The audited primitive score did not exceed the within-series label-shuffle reference in this seven-series corpus.”
- If observed is extreme: report the exact randomization result without calling it field-wide predictive accuracy.

This is a low-cost statistical calibration, not a new quantum-chemical calculation and not external validation.

### Phase A5. Proposed minimum reporting checklist and corpus coverage

Create a prospective checklist with two sections:

**Experimental evidence**
- metal/substrate;
- electrolyte and acid concentration;
- temperature;
- inhibitor concentration;
- exposure/OCP stabilization;
- selected endpoint and source location;
- replicate count;
- dispersion/uncertainty for the selected endpoint;
- source anomaly disclosure;
- whether pair direction is formally resolved.

**Computational descriptor claim**
- molecular state;
- solvent model;
- conformer/protomer policy;
- primitive versus derived descriptor status;
- raw pair margin;
- declared tie rule;
- cluster/generalization unit;
- interpretation level: pair, series or corpus;
- distinction between molecular heuristic and actual surface calculation.

Apply only the **auditable experimental subset** to the seven source series using the existing condition/provenance registry. Do not claim that none of the original papers meets the full computational checklist unless every paper’s computational methods are re-audited.

Produce:
- a checklist definition table;
- a seven-series coverage matrix;
- coverage counts for each auditable item;
- a concise finding such as “condition and endpoint traceability were high, whereas selected-endpoint uncertainty suitable for formal pair assessment was available in only one series.”

---

## 6. Figure plan

### Figure 1 — retain

Current chemical-context figure remains, including the corrected Prajila order:

HATD < MATD < DMATD.

### Figure 2 — update lightly

Retain the condition-matched audit workflow but add three explicit checkpoints:

1. descriptor information lineage;
2. within-series label-shuffle reference;
3. proposed minimum reporting checklist.

Do not overfill the artwork.

### Figure 3 — completely redesign as the central novelty figure

Proposed title:

**Algebraic information reuse and its effect on apparent descriptor concordance**

Panels:

- **A. Formula lineage/dependence map**: primitive, identical-direction and shared-information layers.
- **B. Call-identity matrix**: 9 × 9, 90 eligible pair-state units, with identical versus shared-information annotation.
- **C. Aggregation consequence**: equal-series raw-nine, family-balanced, primitive A0 and primitive A10 scores; explicitly show raw-nine − primitive = +0.0559.

Optional Panel D only if readable:
- all seven neutral series-level primitive scores.

Otherwise preserve series heterogeneity in Figure 4.

### Figure 4 — redesign around robustness and heterogeneity

Panels:

- **A. Seven series-level primitive scores, A0 to A10**.
- **B. Overall primitive and family-balanced scores across A0/A1/A5/A10**.
- **C. Upper-minus-lower response-separation contrast across tie policies**, clearly exploratory and unstable.

### Figure 5 — retain with minimal caption polishing

MC02/Dutta bounded comparison remains. No Fe layer. r2SCAN scope remains narrow.

### Figure S1a/S1b — retain

Structure atlases are already final and landscape/vector.

### New Figure S2 — reporting coverage matrix

Seven literature series × auditable experimental checklist items.

### New Figure S3 — state-specific call identity

Neutral and protonated-lowest call-identity matrices, if the main Figure 3 uses the combined 90-unit matrix.

---

## 7. Manuscript reconstruction plan

### Candidate title direction

Preferred working title:

**Algebraic redundancy in electronic-descriptor interpretations of corrosion-inhibitor rankings: a condition-matched audit**

Alternative, more reader-facing:

**Why multiple electronic descriptors can agree without adding independent evidence: a condition-matched audit of corrosion-inhibitor rankings**

Final title is chosen only after the new Figure 3 and label-shuffle result are known.

### Abstract

Rewrite from method inventory to five-part result narrative:

1. problem: separately reported derived descriptors can repeatedly weight the same frontier-orbital information;
2. gap: the quantitative consequence for apparent corrosion-inhibitor ranking concordance has not been resolved under series clustering, experimental provenance and numerical ties;
3. approach: seven condition-matched series, 27 compounds, 45 eligible pairs, equal-series audit;
4. results: exact score decomposition, heterogeneity, tie robustness, label-shuffle calibration and uncertainty coverage;
5. practical contribution: evidence-qualified checklist and local interpretation framework.

Avoid “validated,” “predictive accuracy” and field-wide generalization.

### Introduction

Add a precise novelty paragraph:

- Formula dependence is known.
- The unquantified problem is the effect of repeated information on apparent multi-descriptor agreement.
- The study quantifies this effect under equal series weighting and separates identical-direction dependence from shared-information dependence.
- The study links computational interpretation to source-level experimental uncertainty.

The literature discussion must be verified against primary sources before finalization.

### Methods — new/updated subsections

- Descriptor information-lineage classification.
- Call-identity calculation.
- Equal-weighting score decomposition.
- Within-series label-shuffle reference protocol.
- Proposed minimum reporting checklist and auditable corpus coverage.
- One concise transparency sentence on excluded Fe calculations.

### Results — recommended order

3.1. Experimental evidence is traceable but uncertainty is sparse.  
3.2. Electronic descriptors contain identical and shared-information dependence.  
3.3. Repeated descriptor weighting changes apparent concordance by a quantifiable amount.  
3.4. Primitive concordance relative to the within-series label-shuffle reference.  
3.5. Series heterogeneity and numerical-margin robustness.  
3.6. MC02, Dutta and Prajila show scaffold-dependent local patterns.  
3.7. Proposed reporting checklist and observed corpus coverage.

### Discussion — recommended order

4.1. Known algebra versus newly quantified consequence.  
4.2. What the primitive score and null calibration do—and do not—mean.  
4.3. Local chemical interpretation across MC02, Dutta and Prajila.  
4.4. Implications for reporting electronic descriptors in corrosion studies.  
4.5. Limitations in one compact section.

Delete the standalone repetitive “What the study does not establish” subsection. Keep one concentrated limitations section.

### Conclusions

Lead with the positive contribution:

- repeated descriptor information can alter apparent concordance;
- low-redundancy, series-clustered summaries give a more defensible interpretation;
- experimental uncertainty and numerical margins determine evidential strength;
- the checklist provides a practical reporting route.

---

## 8. Chemical interpretation to restore

### MC02 L3/L6

- L3 p-OH is experimentally higher by 13.951 percentage points but selected-endpoint uncertainty is unreported.
- Donor/transfer heuristics favour L3.
- Acceptor/electrophilicity, gap/softness and dipole/orientation favour L6.
- All 18 neutral/protonated calls remain determinate at A10.
- Selected r2SCAN-3c preserves HOMO→L3 and LUMO/gap→L6.

Interpret as a local donor-versus-acceptor heuristic split, not a universal substituent rule or surface mechanism.

### Dutta 4NPBI/PBI

- Formally resolved evidence-tier-A pair.
- Family pattern is opposite to MC02.
- Demonstrates that no descriptor family or nitro substitution carries a universal direction.

### Prajila HATD/MATD/DMATD

- Source-reported order is HATD < MATD < DMATD.
- Retain as a positive local progression comparator.

Do not restore unsupported chloride bridging, film packing, surface coverage, explicit hydration or adsorption geometry as findings.

---

## 9. Current authoritative files and hashes

### Submission candidate v4.2

- `current_submission/Gunes_CLR_Manuscript_v4_2.docx`  
  SHA-256: `75c5d9505d3d280766d0a3465d1d77463d5bb19e173340d54bd42b65ead4f66d`
- `current_submission/Gunes_CLR_Supplementary_Information_v4_2.docx`  
  SHA-256: `7e7ede7bc6736c94c2dacbaea1aafa3b5a6a59dc012818602030e217ea11aab3`
- `current_submission/CLR_Submission_Candidate_v4_2_PACKAGE.zip`  
  SHA-256: `6a43b043c2182f351a9903ec2aab7da7c3077a5e3cad2d782a0ad39b07410d15`

### Figure authority

- `current_figures/CLR_Q1_FINAL_FIGURES_v1_1_fix1.zip`  
  SHA-256: `dc7634f87a3afeeff4a8a3271fd14514e758b77b7cc849fc43e2da514bb3f621`

### Repository authority

- `current_repository/CLR_CANONICAL_REPOSITORY_v2.0.0-rc2.zip`  
  SHA-256: `72fddd645f96a2dc183dd68d148d73edea4c2d5dd8cef91edc38f87818d04b89`
- `current_repository/CLR_CANONICAL_REPOSITORY_v2.0.0-rc2.zip.sha256`

### Audit records

- `audits/CLR_v2.0.0-rc2_RELEASE_AUDIT_REPORT.md`
- `audits/CLR_v2.0.0-rc2_FINAL_INDEPENDENT_EXTRACT_AUDIT.txt`
- `audits/CLR_v4_2_FIGURE_CROSSWALK_AUDIT.md`
- `audits/FINAL_RENDER_QA_REPORT.md`
- `audits/FIGURE_FREEZE_NOTE_v1_1_fix1.md`

---

## 10. Analysis input files included in this starter bundle

### `analysis_inputs/source_inputs/`

- `descriptor_direction_audit_matrix_all_pairs_v03.csv` — historical 864-row call matrix; filter to 810 eligible Tier-1/Tier-2 calls.
- `descriptor_direction_rules_v03.csv` — frozen favourable-direction rules.
- `xtb_neutral_descriptor_registry_v03_fix02.csv` — raw neutral descriptor values for 27 compounds.
- `neutral_vs_lowest_protonated_descriptor_comparison_v03.csv` — neutral/protonated comparison registry.

### `analysis_inputs/canonical/`

- `canonical_pair_state_registry_v2.csv` — authoritative 90 pair-state registry.

### `analysis_inputs/descriptor/`

- `01_DESCRIPTOR_FORMULA_VALIDATION.csv`
- `02_DESCRIPTOR_FORMULA_VALIDATION_SUMMARY.csv`
- `03_DESCRIPTOR_CALL_CONCORDANCE.csv`
- `04_DESCRIPTOR_FAMILY_MAP.csv`
- `07_PAIR_STATE_DESCRIPTOR_FAMILY_SCORES.csv`
- `08_SERIES_LEVEL_SCORE_SUMMARY.csv`
- `09_EQUAL_SERIES_CLUSTER_BOOTSTRAP_SCORE_SUMMARY.csv`

### `analysis_inputs/tie_margin/`

- `01_GATE6_THRESHOLD_SPECIFICATION.csv`
- `02_DESCRIPTOR_MARGIN_REGISTRY.csv`
- `03_PAIR_STATE_TIE_ADJUSTED_SCORES.csv`
- `04_TIE_PREVALENCE_BY_DESCRIPTOR_STATE.csv`
- `05_SERIES_LEVEL_TIE_SENSITIVITY.csv`
- `06_HEADLINE_TIE_SENSITIVITY_SUMMARY.csv`
- `07_SERIES_RESAMPLING_INTERVALS.csv`
- `08_LEAVE_ONE_SERIES_OUT_TIE_SENSITIVITY.csv`
- `10_TIE_RULE_COMPARISON.csv`
- `11_MC02_DESCRIPTOR_MARGIN_AUDIT.csv`
- `12_OVERALL_SCORE_ROBUSTNESS.csv`

### `analysis_inputs/experimental/`

- `01_SERIES_CONDITION_AUDIT.csv`
- `02_COMPOUND_ENDPOINT_PROVENANCE.csv`
- `07_PAIR_UNCERTAINTY_EVIDENCE_TIERS.csv`
- `08_MINIMUM_EFFECT_THRESHOLD_COUNTS.csv`

### Existing figure inputs/scripts

- `analysis_inputs/figures/source_data/figure3_series.csv`
- `analysis_inputs/figures/source_data/figure3_summary.csv`
- `analysis_inputs/figures/source_data/figure4_sensitivity.csv`
- `analysis_inputs/scripts/analysis/reproduce_core_results.py`

---

## 11. Planned v4.3-CS output structure

Create a new directory; do not overwrite v4.2 or rc2:

`CLR_V4_3_CS_STRENGTHENING/`

### Analysis outputs

- `analysis/01_DESCRIPTOR_DEPENDENCE_CLASSIFICATION.csv`
- `analysis/02_CALL_IDENTITY_MATRIX_A0_ALL_STATES.csv`
- `analysis/03_CALL_IDENTITY_MATRIX_A0_BY_STATE.csv`
- `analysis/04_EQUAL_SERIES_SCORE_DECOMPOSITION.csv`
- `analysis/05_WITHIN_SERIES_LABEL_SHUFFLE_PROTOCOL.md`
- `analysis/06_WITHIN_SERIES_LABEL_SHUFFLE_RESULTS.csv`
- `analysis/07_REPORTING_CHECKLIST_DEFINITION.csv`
- `analysis/08_CORPUS_CHECKLIST_COVERAGE.csv`
- `analysis/09_V4_3_CLAIM_MATRIX.md`
- `analysis/10_V4_3_NUMERIC_CROSSWALK.csv`

### Scripts

- `scripts/build_descriptor_dependency_outputs.py`
- `scripts/run_within_series_label_shuffle_reference.py`
- `scripts/audit_reporting_checklist.py`
- `scripts/generate_v4_3_figures.py`
- `scripts/validate_v4_3_outputs.py`

### Figures

- `figures/Figure3_algebraic_redundancy_FINAL.svg/.pdf/.png`
- `figures/Figure4_series_margin_robustness_FINAL.svg/.pdf/.png`
- `figures/FigureS2_reporting_coverage_FINAL.svg/.pdf/.png`
- `figures/FigureS3_call_identity_by_state_FINAL.svg/.pdf/.png`

### Manuscript package

- `Gunes_CLR_Manuscript_v4_3_CS.docx`
- `Gunes_CLR_Supplementary_Information_v4_3_CS.docx`
- `FINAL_CAPTIONS_v4_3_CS.md`
- `HIGHLIGHTS_Corrosion_Science_v4_3.txt`
- `COVER_LETTER_Corrosion_Science_v4_3.docx`
- `GRAPHICAL_ABSTRACT_Corrosion_Science_v4_3.svg/.pdf/.png`

### Audits

- `V4_3_CS_NUMERIC_CROSSWALK_AUDIT.md`
- `V4_3_CS_CLAIM_GUARDRAIL_AUDIT.md`
- `V4_3_CS_RENDER_QA_REPORT.md`
- `V4_3_CS_PRE_SUBMISSION_ATTACK_TEST.md`
- `V4_3_CS_INDEPENDENT_REPRODUCTION_AUDIT.txt`

### Package

- `CLR_Submission_Candidate_v4_3_CS_PACKAGE.zip`
- `CLR_Submission_Candidate_v4_3_CS_PACKAGE.zip.sha256`

After v4.3-CS is frozen, create—not before:

- `CLR_CANONICAL_REPOSITORY_v2.0.0-rc3.zip`
- `CLR_CANONICAL_REPOSITORY_v2.0.0-rc3.zip.sha256`

Do not publish GitHub/Zenodo final release until v4.3-CS and rc3 both pass.

---

## 12. Required order of work in the new chat

1. Read this handoff as the authoritative context.
2. Inspect the included v4.2 manuscript/SI and rc2 audit.
3. Reproduce the current 7/27/45/90/810 counts and headline values.
4. Freeze the new label-shuffle protocol before running it.
5. Build Phase A dependency/call-identity/score-decomposition outputs.
6. Run the label-shuffle reference.
7. Build and audit the checklist coverage matrix.
8. Design Figure 3 first and obtain author approval.
9. Redesign Figure 4 and create Figure S2/S3.
10. Rewrite manuscript and SI around the verified figures/results.
11. Run numerical crosswalk, claim audit and render QA.
12. Perform a Corrosion Science editor/reviewer attack test.
13. Only after PASS, build repository rc3.

---

## 13. First message to use in the new chat

> Use `CLR_V4_3_CS_MASTER_HANDOFF_2026-08-01.md` as the authoritative project record. The current manuscript is v4.2 and the current repository is v2.0.0-rc2. Do not overwrite either. Begin with Phase A only: reproduce the current counts and scores, freeze the within-series compound-label permutation protocol, generate the descriptor-dependence classification, the 90-unit call-identity matrix, the equal-series score decomposition, and the auditable checklist-coverage matrix. Do not rewrite the manuscript until these analyses and the new Figure 3 pass independent audit. Preserve every scientific guardrail in the handoff.

