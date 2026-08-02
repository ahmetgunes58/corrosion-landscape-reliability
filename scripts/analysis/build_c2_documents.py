from pathlib import Path
from copy import deepcopy
import json, re
import pandas as pd
from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.style import WD_STYLE_TYPE

ROOT=Path('/mnt/data/CLR_V4_3_CS_PHASE_C2_2026-08-01')
SRC_DOC=Path('/mnt/data/CLR_Q1_FIGURE_POLISH/starter/current_submission/Gunes_CLR_Manuscript_v4_2.docx')
SRC_SI=Path('/mnt/data/CLR_Q1_FIGURE_POLISH/starter/current_submission/Gunes_CLR_Supplementary_Information_v4_2.docx')
FIGROOT=Path('/mnt/data/CLR_V4_3_CS_Q1_FIGURE_POLISH_2026-08-01/figures/png')
PHASEA=Path('/mnt/data/CLR_Q1_FIGURE_POLISH/CLR_V4_3_CS_PHASE_A_FINALIZED_2026-08-01/analysis')
PHASEB=Path('/mnt/data/CLR_Q1_FIGURE_POLISH/CLR_V4_3_CS_PHASE_B_2026-08-01/analysis')
FIGS4=ROOT/'figures/FigureS4_exact_label_shuffle_reference_FINAL.png'

TITLE='Multiple electronic descriptors can agree without adding evidence: a condition-matched audit of corrosion-inhibitor rankings'
AUTHOR='Ahmet GÜNEŞ'
AFFIL='National Defence University, Turkish Naval Academy, Department of Basic Sciences, 34942 Tuzla, Istanbul, Türkiye'
CORR='Corresponding author: Ahmet GÜNEŞ; E-mail: ahmet.gunes3@msu.edu.tr'
ORCID='ORCID: https://orcid.org/0000-0003-0966-4025'

ABSTRACT=(
"Electronic descriptors are widely used to rationalize corrosion-inhibitor performance, and agreement among several descriptors is often presented as convergent support. Yet many reported quantities reuse the same frontier-orbital information, so multi-descriptor agreement need not add evidential weight. We audited seven condition-matched primary-study micro-series comprising 27 compounds, 45 eligible within-series pairs, 90 pair-state units and 810 descriptor calls. Descriptor lineage was separated into primitive inputs, an exact directional-identity block and shared-information derivatives. Under identical equal-series weighting, the neutral raw-nine concordance score decreased from 0.625 to 0.569 when the summary was restricted to the low-redundancy HOMO/LUMO/dipole set, a difference of +0.056 attributable to repeated descriptor weighting. The residual primitive score did not exceed the frozen exact within-series label-shuffle reference at the 0.05 level (upper-tail p = 0.081), and the same conclusion was retained under the conservative tie-margin audit. Series-level results were heterogeneous, while source conditions and selected endpoints were traceable in all seven series but endpoint uncertainty suitable for formal pair assessment was available in only one. Thus, apparently convergent electronic-descriptor directions can arise from information reuse without adding independent support. Corrosion-inhibitor studies should distinguish primitive from derived quantities, treat the experimental series as the generalization unit, declare numerical-tie rules and report endpoint uncertainty before assigning mechanistic meaning to descriptor agreement."
)
KEYWORDS='corrosion inhibitors; electronic descriptors; information reuse; condition-matched audit; label-shuffle reference; experimental provenance; series clustering'

INTRO=[
"Molecular electronic descriptors remain a common explanatory language in computational studies of organic corrosion inhibitors. HOMO and LUMO energies, the HOMO-LUMO gap, dipole moment, hardness, softness, electronegativity, electrophilicity and charge-transfer proxies are routinely interpreted through fixed directional heuristics. Such quantities can support local hypotheses, but their relationship to inhibition performance depends on molecular state, electrolyte composition, competitive adsorption, surface structure, coverage and measurement protocol [1-7]. The relevant question is therefore not whether an isolated descriptor is universally reliable, but what evidential weight should be assigned when several descriptors appear to support the same within-series ordering.",
"That apparent agreement may be structurally overstated. The HOMO-LUMO gap determines hardness and, through inversion, softness; electronegativity, electrophilicity and the commonly used ΔN proxy are further functions of the same frontier-orbital energies. Gap, hardness and softness can therefore reproduce the same-compound nomination for a pair, while other derived quantities reuse substantial portions of the same information. Reporting these outputs as separate confirmations can make one electronic contrast appear to have been replicated. Formula dependence itself is well known. What has not been quantified is how much repeated information shifts the headline concordance under a common weighting scheme, and whether the residual primitive signal survives a corpus-specific null reference.",
"A second dependence structure arises from the experimental design. Compounds are commonly compared in small literature series, and complete within-series pair graphs reuse the same compounds across overlapping comparisons. These pairs are useful for mapping local patterns but are not independent inferential observations. Inhibition efficiencies from different studies also cannot be pooled without regard to endpoint, concentration, exposure time, blank definition or uncertainty. A source-reported ordering can define a condition-matched audit target even when the underlying pair difference is not formally uncertainty-resolved. A defensible analysis must therefore align descriptor information lineage, series clustering and experimental provenance.",
"The unresolved methodological problem is consequently more specific than whether derived descriptors are correlated. It is whether repeated electronic information changes the apparent agreement attributed to a descriptor panel, whether any remaining low-redundancy signal is distinguishable from an explicit within-series null, and how those conclusions vary among experimental series and numerical-tie policies. Addressing this problem requires three separations: exact directional identity versus broader shared-information dependence; call- and pair-level counts versus series-level generalization; and source-reported orderings versus uncertainty-resolved experimental evidence.",
"Here, seven condition-matched primary-study micro-series containing 27 compounds and 45 eligible within-series pairs were reconstructed [13-19]. Neutral GFN2-xTB descriptors provide the primary molecular layer, while one lowest-energy protonated structure per compound is retained only as an exploratory Supporting Information sensitivity. We classify descriptor information lineage, quantify same-compound nomination identity across 90 pair-state units, decompose equal-series raw-nine, family-balanced and primitive scores, and calibrate the primitive result against a protocol-frozen exact within-series label-shuffle reference. We further examine between-series heterogeneity, pre-specified numerical-margin handling and endpoint-level reporting coverage. The aim is not to estimate field-wide predictive accuracy or validate a surface mechanism, but to determine when multi-descriptor agreement adds evidence and when it mainly repeats information already present in the underlying frontier-orbital quantities."
]

METHODS={
'2.1 Study design and corpus boundaries':[
"The corpus was purposively curated as a methodological case-study set rather than assembled as a systematic review or representative field survey. The historical exploratory search did not preserve a reconstructable screening denominator or complete exclusion log, and no such quantities are inferred retrospectively. Inclusion required a primary experimental paper, a condition-matched micro-series on steel in hydrochloric acid, a numerical inhibition endpoint and uniquely identifiable molecular structures. Raw inhibition efficiencies are compared only within their source series and are not pooled across studies.",
"The frozen analysis population contains seven literature series, 27 compounds and 45 Tier-1/Tier-2 within-series pairs. Each pair was evaluated in the neutral and protonated-lowest molecular layers, giving 90 pair-state units and 810 descriptor calls. The literature series is the generalization unit throughout; pair and descriptor-call counts describe the audit resolution but do not increase the number of independent experimental series."
],
'2.2 Experimental target, provenance and uncertainty classes':[
"For each source, one endpoint and condition were fixed from the source tables and checked against the archived compound registry. All 27 selected values matched the source-reported values. The pair target is the compound with the higher source-reported inhibition efficiency under the selected within-source condition. This establishes a direction for the audit but does not imply that every source-reported pair difference is statistically resolved.",
"Class A denotes a pair direction that was formally assessed and approximately 95% resolved from reported selected-endpoint uncertainty; class B was formally assessed but unresolved; class C was numerically concordant across two source-reported methods but lacked selected-endpoint uncertainty; and class D relied on one selected endpoint without reported uncertainty. Classes C and D record provenance rather than formal uncertainty. Cross-method concordance is retained as descriptive sensitivity evidence and is not treated as independent replicate information."
],
'2.3 Pair construction and structural context':[
"Pairs were generated only within a source series. Tier 1 denotes a curated single local transformation or positional-isomer comparison within a common scaffold, whereas Tier 2 denotes a broader congeneric analogue comparison. Tier-3 parent-to-derivative comparisons were excluded from the principal audit. Canonical SMILES and curated transformation classes are retained in the registry. Morgan and MACCS similarities are descriptive structural context only because the historical release did not preserve all fingerprint-generation settings; no primary inclusion rule or inferential claim depends on these similarities [8-12]."
],
'2.4 Molecular states and heuristic direction rules':[
"The molecular workflow used GFN2-xTB with ALPB(water) [20,21]. Neutral structures form the primary analysis. One lowest-energy protonated structure per compound is retained only as an exploratory sensitivity layer because the calculation does not represent pH-dependent populations, multiple protonation states, counterions, ionic strength or conformer/protomer ensembles. Nine commonly asserted directional heuristics were audited: higher HOMO, lower LUMO, lower gap, higher dipole, lower hardness, higher softness, lower electronegativity, higher electrophilicity and higher ΔN. These signs are treated as literature heuristics to be audited, not as universal mechanistic laws [1-7,22-24]."
],
'2.5 Descriptor information-lineage classification':[
"Descriptor lineage was classified before score construction. HOMO, LUMO and dipole were designated primitive inputs in the frozen analysis architecture. Gap, hardness and softness formed an exact directional-identity chain because gap = LUMO - HOMO, η = gap/2 and S = 1/η; with the audited favourable directions, all three must nominate the same compound whenever the pair values are unequal. Electronegativity, electrophilicity and ΔN were classified as shared-information derivatives because they reuse frontier-orbital and gap information but need not yield identical pair nominations. This classification distinguishes exact directional duplication from broader functional dependence without treating either class as chemically meaningless."
],
'2.6 Call identity and dependence-aware scores':[
"For a pair p, molecular state s and descriptor d, c(p,s,d) equals 1 when the descriptor heuristic nominates the compound with the higher source-reported inhibition efficiency, and 0 otherwise. Same-compound nomination identity, shortened below to call identity, is the fraction of pair-state units on which two descriptors select the same member of an experimental pair as directionally favoured. Call identity was calculated for the combined 90-unit registry and separately for the 45 neutral and 45 protonated-lowest units.",
"The primary low-redundancy score is P(p,s) = [c(HOMO) + c(LUMO) + c(dipole)]/3. A secondary family-balanced score groups donor/transfer = mean(HOMO, electronegativity, ΔN), acceptor/electrophilicity = mean(LUMO, electrophilicity), gap/softness = one representative gap call and dipole/orientation = dipole, then averages the four families. The family score is an interpretive localization tool; equal family weights do not make the families statistically independent. The nine-descriptor mean is retained only as a legacy comparator for the aggregation analysis."
],
'2.7 Equal-series weighting and score decomposition':[
"Pair-state scores were first averaged within each literature series and the seven series were then weighted equally. The aggregation consequence was quantified under this common series weighting by comparing the neutral raw-nine, family-balanced and primitive A0 scores. Holding series weights fixed isolates the effect of retaining repeated descriptor information from the separate effect of unequal series size. Whole-series resampling with 20,000 replicates and leave-one-series-out analysis were retained as descriptive sensitivity procedures; the resulting percentile ranges are termed series-resampling sensitivity intervals rather than population confidence intervals."
],
'2.8 Frozen within-series label-shuffle reference':[
"The null protocol was written and cryptographically frozen before execution. Within each literature series, the compound-level experimental labels were permuted while the compound set, pair graph, descriptor nominations and equal-series aggregation rule were held fixed. Pair winners and the neutral primitive score were recomputed for every permitted within-series assignment. Exact per-series enumeration followed by exact convolution yielded 8,360,755,200 joint label assignments for both the A0 and A10 analyses. The upper-tail probability used the finite-enumeration plus-one form, p = (Nscore≥observed + 1)/(Nassignments + 1). This reference asks whether the observed primitive score is extreme relative to label orderings permitted by the same seven-series structure; it is not a universal chance-accuracy model."
],
'2.9 Numerical margins, heterogeneity and exploratory response separation':[
"A pre-specified unit-aware margin grid tested whether arbitrarily small descriptor differences drove binary calls. A1 used reporting-scale margins (0.01 eV for HOMO, LUMO, electronegativity and hardness; 0.02 eV for gap; 0.01 eV^-1 for softness; 0.10 eV for electrophilicity; 0.01 for ΔN; and 0.10 D for dipole). A5 and A10 multiplied these margins by five and ten. Calls at or below a margin were assigned neutral 0.5 credit in the primary sensitivity analysis. Determinate-call-only scoring was retained as a bias diagnostic because selective exclusion can increase apparent concordance.",
"Series-level A0-A10 trajectories were displayed for all seven series. An exploratory upper-minus-lower response-separation contrast was calculated within the five multi-pair series that supported a rank split and repeated across the tie profiles. Because the split, threshold and contributing-series set are limited, this contrast is used only to demonstrate instability rather than to define a confirmatory activity-cliff result."
],
'2.10 Proposed minimum reporting checklist and corpus coverage':[
"A proposed minimum reporting checklist was constructed from the audit failure modes. Ten items address experimental evidence: substrate, electrolyte and acid concentration, temperature, inhibitor concentration, exposure or OCP stabilization, selected endpoint and source location, replicate count, selected-endpoint dispersion, source-anomaly disclosure and formal pair-direction assessment. Nine computational-interpretation items address molecular state, solvent model, conformer/protomer policy, primitive-versus-derived status, raw pair margins, declared tie rule, cluster/generalization unit, interpretation level and separation of molecular heuristics from surface calculations.",
"The frozen corpus coverage analysis was applied only to the ten auditable experimental items. The computational items are proposed reporting requirements for future descriptor claims and were not retrospectively scored against the original papers without a dedicated re-audit. Coverage states were PASS, PARTIAL, ABSENT and NOT ASSESSABLE; they summarize endpoint-level reconstructability and are not a global quality ranking of studies."
],
'2.11 Selected r2SCAN-3c check and excluded computational layers':[
"Eight selected neutral compounds were evaluated by fixed-geometry r2SCAN-3c/CPCM(water) single-point calculations in ORCA 6.1.1 [25,26]. The coordinates reproduce the archived neutral xTB geometries exactly. This selected calculation tests the method sensitivity of molecular frontier-orbital signs only and is not an independent validation, geometry benchmark or surface calculation. Previously explored Fe(110)-interaction outputs were excluded from the inferential analysis after failing the project’s validation and reproducibility gates; no adsorption-energy or surface-mechanism claim is made from that layer. The corresponding audit trail remains in the repository."
]
}

RESULTS={
'3.1 Electronic descriptors contain exact and shared-information dependence':[
"The descriptor architecture separated three primitive quantities (HOMO, LUMO and dipole), an exact directional-identity chain (gap, hardness and softness) and three shared-information derivatives (electronegativity, electrophilicity and ΔN). Gap, hardness and softness made the same compound nomination in all 90 eligible pair-state units. The exact identity persisted within both the neutral and protonated-lowest layers. Broader dependence was also substantial: HOMO and electronegativity agreed on 83 of 90 nominations (0.922), while LUMO and electrophilicity agreed on 74 of 90 (0.822). Thus, a nine-descriptor panel contains both mathematically repeated votes and less-than-identical outputs that still reuse the same frontier-orbital information (Figure 3A-B; Figure S3; Tables S24-S25)."
],
'3.2 Repeated descriptor weighting changes apparent concordance':[
"Under identical equal-series weighting, the neutral raw-nine score was 0.6253, the family-balanced score was 0.5868 and the low-redundancy primitive score was 0.5694. The raw-nine-minus-primitive contrast was +0.0559 (Figure 3C; Table 3). Because the seven series retained the same weights in both summaries, this contrast isolates the aggregation consequence of repeatedly counting dependent descriptor information. The result is a measurable increase in apparent concordance under redundant weighting rather than evidence that nine independent electronic indicators converged on the experimental ordering.",
"The conventional pooled raw-nine call rate was 0.5654, but it was not used for this contrast because it changes both descriptor multiplicity and series weighting. Separating these two decisions is important: equal-series weighting raised the raw-nine score relative to the pooled call-weighted value, whereas reducing descriptor redundancy lowered the equal-series score. The audit therefore identifies two distinct sources of headline movement—series-size imbalance and electronic-information reuse—rather than attributing the change to a single correction."
],
'3.3 Experimental evidence is traceable but uncertainty is sparse':[
"All seven literature series passed the condition- and endpoint-traceability audit, and all 27 selected compound values matched the frozen source registry. The 45 eligible pair directions comprised nine class-A, one class-B, 13 class-C and 22 class-D comparisons (Table 1). Three source anomalies were retained as explicit audit flags rather than silently harmonized: the Gopi concentration-unit inconsistency, one Prajila corrosion-rate cell that is inconsistent with the resistance and inhibition-efficiency values, and one Odewole efficiency not exactly reproducible from rounded corrosion rates.",
"Traceability did not imply uniform inferential strength. Replicate counts for the selected endpoint were explicit in only two of seven series, and selected-endpoint dispersion suitable for formal pair-direction assessment was available only for the Dutta series. The experimental orderings therefore provide reconstructable within-source audit targets, but most pair directions remain source-reported rather than uncertainty-resolved. This evidence ceiling is carried into the local chemical interpretation and checklist results (Figure S2; Tables S2-S5)."
],
'3.4 Primitive concordance relative to the frozen label-shuffle reference':[
"The observed neutral primitive A0 score was 0.5694. Its series-resampling sensitivity interval was 0.4705-0.6610, which includes the descriptive 0.5 line shown in Figure 3C. Under the frozen exact within-series label-shuffle analysis, the null mean was 0.5000, the exact central 95% reference range was 0.4057-0.5943 and the upper-tail probability was p = 0.0813. The observed primitive score therefore did not exceed the frozen within-series label-shuffle reference at the 0.05 level (Figure S4; Table S26).",
"The conservative A10 tie-margin analysis gave an observed score of 0.5641, an exact reference range of 0.4217-0.5783 and an upper-tail probability of p = 0.0638. The two profiles therefore support the same bounded interpretation: after obvious descriptor duplication is removed, the residual primitive ordering is not extreme relative to the label assignments permitted by this seven-series corpus."
],
'3.5 Series heterogeneity and numerical-margin robustness':[
"Neutral primitive A0 scores ranged from 0.3333 in the indazole series to 0.7778 in the Prajila series, while the largest Upadhyay series was 0.5079 (Figure 4A). The aggregate therefore summarizes a heterogeneous landscape rather than a common series-level effect. Across the A1, A5 and A10 profiles, 59, 154 and 274 of 810 calls were treated as indeterminate. The equal-series primitive scores were 0.5586, 0.5685 and 0.5641, compared with 0.5694 at A0; the family-balanced values were 0.5811, 0.5769 and 0.5592, compared with 0.5868 at A0 (Figure 4B). The overall summaries were consequently not driven by arbitrarily small descriptor differences.",
"The exploratory upper-minus-lower response-separation contrast behaved differently. The primitive contrast changed from -0.0178 at A0 to +0.0344, +0.0956 and +0.0367 across A1, A5 and A10, and several descriptive ranges crossed zero. Only five series contributed because the two single-pair series did not support an upper/lower split. The response-separation contrast is therefore an instability diagnostic rather than a headline result (Figure 4C)."
],
'3.6 Bounded local patterns remain scaffold- and provenance-dependent':[
"MC02 compares L3 (p-OH) and L6 (p-NO2) within the Upadhyay series. L3 has the higher source-reported inhibition efficiency by 13.951 percentage points, but the selected endpoint lacks reported uncertainty and the pair remains class D. In the neutral layer, donor/transfer heuristics followed the L3 ordering, whereas acceptor/electrophilicity, gap/softness and dipole/orientation favoured L6. The primitive score was 0.333 and the family-balanced score was 0.250. All nine neutral calls and all nine protonated-lowest calls remained determinate under A10, showing that the family split is not a low-margin artifact.",
"The formally resolved Dutta comparator DUT_4NPBI/DUT_PBI showed the opposite family organization: donor/transfer was discordant, whereas acceptor/electrophilicity, gap/softness and dipole/orientation were concordant; its primitive and family-balanced scores were 0.667 and 0.750. The Prajila series provided a further within-series contrast through the source ordering HATD < MATD < DMATD. Together, these examples show that descriptor-family behaviour is local to scaffold and experimental provenance rather than governed by a universal substituent direction (Figures 1 and 5; Table 4).",
"Selected neutral r2SCAN-3c single points preserved the MC02 sign split: HOMO favoured L3, whereas LUMO and gap favoured L6. This result narrows concern about a method-specific xTB sign reversal at the selected fixed geometries, while leaving conformer, protomer, surface and adsorption questions outside the calculation."
],
'3.7 Proposed minimum reporting checklist and observed coverage':[
"The audit was translated into a proposed minimum reporting checklist linking experimental conditions, selected-endpoint provenance, replicate information, molecular-state definitions, descriptor lineage, numerical margins, tie rules and the series-level generalization unit (Table 5). In the seven-series corpus, substrate, electrolyte/acid concentration, temperature, inhibitor concentration, endpoint traceability and source-anomaly disclosure were complete in all series. Exposure or OCP stabilization was complete in six series and partial in one.",
"Replicate and uncertainty reporting were the limiting elements. Replicate count for the selected endpoint was explicit in two of seven series, selected-endpoint dispersion suitable for formal pair assessment in one of seven, and formal pair-direction assessment was possible only for that same series. The matrix in Figure S2 therefore identifies where mechanistic interpretation loses evidential support without converting the checklist into a study-ranking score."
]
}

DISCUSSION={
'4.1 Repeated information can increase apparent agreement without strengthening the residual signal':[
"Multi-descriptor agreement increased when dependent quantities were repeatedly weighted, while the residual primitive score did not exceed the frozen within-series label-shuffle reference at the 0.05 level. These findings resolve two questions that are often conflated in corrosion-inhibitor interpretation. First, a larger descriptor panel can raise the headline agreement even when much of the panel is algebraically generated from the same frontier-orbital inputs. Second, removing the most obvious duplication does not, in this corpus, reveal a primitive ordering that is clearly extreme under the preserved seven-series structure.",
"The contribution is not the observation that gap, hardness and softness are algebraically related; that identity is elementary. The new result is the quantified consequence under a common aggregation scheme. The +0.0559 raw-nine-minus-primitive contrast shows how much the headline changed when repeated information was retained while series weights were held fixed. The exact label-shuffle reference then tests whether the remaining low-redundancy signal survives the same compound membership, pair graph and series clustering. Together, the two analyses distinguish apparent corroboration from added evidence."
],
'4.2 Descriptor dependence should be handled as information architecture, not only correlation':[
"Correlation coefficients alone do not fully express the problem. Gap, hardness and softness are directionally identical under the audited signs, so their repeated use constitutes exact vote duplication rather than merely high correlation. Electronegativity, electrophilicity and ΔN occupy a different category: they can nominate a different compound, but their values and directions still reuse frontier-orbital and gap information. A defensible analysis therefore benefits from an explicit information-lineage map that separates primitive inputs, exact-identity transformations and shared-information functions before any summary score is constructed.",
"This distinction also prevents an overcorrection. Derived descriptors may remain chemically useful for interpretation, especially when they localize donor, acceptor or gap-related contrasts. The family-balanced score was retained for that purpose. What is not justified is to treat each derived quantity as an independent replication of the same experimental ordering or to use the number of descriptor calls as an effective sample size."
],
'4.3 The seven-series structure governs generalization':[
"The series-level spread from 0.333 to 0.778 is as important as the aggregate. Complete pair graphs provide detailed local maps, but the same compounds recur across multiple pairs and each pair is evaluated by related functions. The inferential resolution is therefore seven literature series, not 45 independent pairs or 810 independent calls. Equal-series weighting prevents the 21-pair Upadhyay series from dominating the headline, while whole-series resampling and leave-one-series-out analysis expose the sensitivity created by the small cluster count.",
"The label-shuffle reference respects this structure by permuting compound labels only within each source series. Its p values of 0.081 and 0.064 sit close to, but above, the conventional 0.05 threshold. They should not be translated into a universal absence of signal or equivalence to random classification. Their value is narrower: the observed primitive scores were not unusually high relative to the orderings allowed by this particular seven-series design."
],
'4.4 Experimental uncertainty limits the evidential weight of descriptor agreement':[
"The computational audit cannot recover uncertainty that was not reported for the selected experimental endpoint. All conditions and values were traceable, yet only one series supported a formal pair-direction assessment. Decimal precision, a large source-reported separation or agreement between two experimental methods does not replace replicate dispersion and covariance. This is particularly important when inhibition efficiency is derived from a shared blank measurement, because pairwise uncertainties are not independent.",
"The proposed checklist turns this limitation into an actionable reporting framework. At minimum, a descriptor claim should identify the metal and electrolyte, selected concentration and temperature, exposure or stabilization condition, endpoint location, replicate count and uncertainty; define molecular state and solvent treatment; distinguish primitive from derived quantities; report raw pair margins and tie rules; state the cluster/generalization unit; and separate molecular heuristics from explicit surface calculations. Such reporting would allow future audits to test a pair direction rather than reconstructing it from incomplete evidence."
],
'4.5 Local chemical interpretation remains useful when bounded':[
"The MC02 and Dutta comparisons demonstrate that the audit does not eliminate chemical interpretation. Instead, it narrows the level at which interpretation is defensible. MC02 shows a donor-versus-acceptor/gap split that remains determinate under conservative margins, but its class-D experimental provenance prevents the source ordering from being treated as formally resolved. The Dutta comparator carries stronger experimental evidence and shows the opposite family pattern. The combined result argues against universal substituent rules while preserving local, scaffold-specific hypotheses.",
"The r2SCAN-3c calculation has the same bounded role. Preservation of the MC02 HOMO-versus-LUMO/gap sign split at fixed neutral geometries supports a molecular method-sensitivity statement. It does not validate adsorption, surface coverage or corrosion mechanism. Keeping this distinction explicit is especially important because finite metal-cluster interaction energies can appear mechanistically persuasive even when geometry, charge, spin and reproducibility checks are not satisfied."
],
'4.6 Implications for corrosion-inhibitor modelling':[
"For corrosion science, the practical implication is that convergence among reported molecular descriptors should be interpreted through provenance and dependence before it is assigned mechanistic weight. A compact panel of low-redundancy quantities, accompanied by derived descriptors used transparently for localization, is more informative than an unqualified vote count. Series-level displays and frozen tie rules should accompany the aggregate, and a corpus-specific null should be preferred to informal comparisons with 0.5 whenever the pair graph and cluster structure are preserved.",
"This workflow is compatible with both critical re-analysis and prospective study design. In a prospective application, the experimental endpoint, pair construction, molecular-state policy, primitive descriptor set, numerical margins, series weighting and null protocol can be frozen before descriptor results are inspected. Replicate uncertainty and a hold-out series would then permit stronger inference than is possible in the present retrospective corpus."
]
}

LIMITATIONS=(
"The corpus contains seven literature series and was purposively curated; it does not estimate field prevalence or universal descriptor accuracy. Only one selected endpoint supplied replicate dispersion suitable for formal pair-direction assessment. Endpoint, scaffold and experimental-condition diversity remain substantial after within-source condition matching. The heuristic directions themselves are disputed and system-dependent; the audit tests their stated signs rather than validating their mechanistic premises. The neutral molecular layer omits explicit electrolyte and surface physics, while the protonated-lowest sensitivity uses one structure per compound without population weighting. The r2SCAN-3c panel contains eight selected neutral fixed-xTB geometries and is not an external validation set. Series-resampling ranges based on seven clusters are descriptive, and the within-series label-shuffle reference is corpus-specific. The reporting checklist was applied only to the auditable experimental subset; the computational items were not retrospectively scored against the source papers. Prospective validation requires a pre-specified hold-out corpus, replicate endpoint uncertainty, frozen molecular-state and tie policies, and explicit separation between molecular and interface calculations."
)
CONCLUSIONS=(
"Agreement among multiple electronic descriptors does not necessarily represent multiple pieces of evidence. In this seven-series audit, exact and shared-information dependence was widespread: gap, hardness and softness made identical nominations in all 90 pair-state units, and retaining the full nine-descriptor panel increased the equal-series headline by 0.0559 relative to the low-redundancy primitive set. Once obvious redundancy was removed, the primitive score did not exceed the frozen within-series label-shuffle reference at the 0.05 level, and series-level values remained strongly heterogeneous. The practical contribution is a reproducible framework for corrosion-inhibitor interpretation: map descriptor lineage, weight experimental series rather than calls, declare numerical margins, calibrate against the preserved series structure, report endpoint uncertainty and reserve mechanistic claims for calculations that explicitly model the relevant interface."
)

FIG_CAPTIONS={
1:'Figure 1. Chemical context for the condition-matched audit and bounded diagnostic comparisons. The Upadhyay anchor neighbourhood places MC02 within its local scaffold context. The Dutta comparator is the only formally resolved pair in the selected endpoint audit. The Prajila progression is shown as a within-series descriptor-concordance comparator and is not pooled as cross-study effect-size evidence.',
2:'Figure 2. Condition-matched reliability-audit workflow with explicit lineage, null-reference and reporting checkpoints. The four-stage workflow separates corpus construction, the experimental target, the descriptor audit and reliability outputs. Three explicit checkpoints are added for v4.3-CS: descriptor information lineage, the frozen within-series label-shuffle reference and the proposed minimum reporting checklist. The workflow describes a local concordance audit, not a global predictive QSAR, prevalence estimate or surface-mechanism study.',
3:'Figure 3. Algebraic information reuse and its effect on apparent descriptor concordance. (A) The descriptor architecture separates primitive inputs, the exact A0 directional-identity chain formed by gap, hardness and softness, and shared-information derivatives. (B) The matrix reports same-compound nomination across the 90 canonical eligible pair-state units and is rendered from the concordance table rebuilt from the frozen canonical registry. (C) Under identical equal-series weighting, the neutral raw-nine score is 0.6253, the family-balanced score is 0.5868 and the primitive score is 0.5694; the raw-nine minus primitive contrast is +0.0559. Primitive A0 and A10 series-resampling sensitivity ranges include 0.5. A0 denotes the neutral no-tie baseline and A10 the conservative tie-margin audit. These ranges are descriptive sensitivity intervals, not calibrated population confidence intervals; corpus-specific null calibration is supplied by the frozen within-series label-shuffle reference.',
4:'Figure 4. Robustness to tie handling and heterogeneity across the seven-series corpus. (A) Seven series-level primitive scores are shown across A0, A1, A5 and A10 under the frozen neutral-credit rule. (B) Equal-series primitive and family-balanced scores are shown with seven-series resampling sensitivity ranges. (C) Upper-minus-lower response-separation contrasts are exploratory: only five series contribute and multiple ranges cross zero. A0 is the no-tie baseline; A1, A5 and A10 are increasingly conservative absolute tie-margin profiles. The displayed ranges are descriptive rather than population confidence intervals.',
5:'Figure 5. Bounded MC02 comparison and selected r2SCAN-3c sensitivity check. The family-level concordance pattern is shown for the bounded MC02 comparison and the formally resolved Dutta pair. Experimental provenance remains explicit and response magnitudes are not pooled across studies. The r2SCAN-3c calculation is retained only as a narrow selected-pair fixed-geometry sensitivity check; no Fe interaction-energy or surface-mechanism layer is restored.'
}

# ---------- helpers ----------
def set_cell_shading(cell, fill):
    tcPr=cell._tc.get_or_add_tcPr(); shd=tcPr.find(qn('w:shd'))
    if shd is None: shd=OxmlElement('w:shd'); tcPr.append(shd)
    shd.set(qn('w:fill'),fill)

def set_repeat_table_header(row):
    trPr=row._tr.get_or_add_trPr(); tblHeader=OxmlElement('w:tblHeader'); tblHeader.set(qn('w:val'),'true'); trPr.append(tblHeader)

def add_page_number(paragraph):
    paragraph.alignment=WD_ALIGN_PARAGRAPH.CENTER
    run=paragraph.add_run()
    fldChar1=OxmlElement('w:fldChar'); fldChar1.set(qn('w:fldCharType'),'begin')
    instrText=OxmlElement('w:instrText'); instrText.set(qn('xml:space'),'preserve'); instrText.text='PAGE'
    fldChar2=OxmlElement('w:fldChar'); fldChar2.set(qn('w:fldCharType'),'end')
    run._r.extend([fldChar1,instrText,fldChar2])

def style_doc(doc):
    sec=doc.sections[0]
    sec.top_margin=Cm(2.2); sec.bottom_margin=Cm(2.2); sec.left_margin=Cm(2.3); sec.right_margin=Cm(2.3)
    styles=doc.styles
    normal=styles['Normal']; normal.font.name='Times New Roman'; normal.font.size=Pt(10.5)
    normal.paragraph_format.space_after=Pt(5); normal.paragraph_format.line_spacing=1.15
    for name,size,color in [('Title',16,'1F2937'),('Heading 1',13,'1F2937'),('Heading 2',11.5,'355C7D'),('Heading 3',10.5,'2A9D8F')]:
        st=styles[name]; st.font.name='Arial'; st.font.size=Pt(size); st.font.bold=True; st.font.color.rgb=RGBColor.from_string(color)
        st.paragraph_format.space_before=Pt(10); st.paragraph_format.space_after=Pt(4); st.paragraph_format.keep_with_next=True
    if 'Caption' in styles:
        st=styles['Caption']; st.font.name='Arial'; st.font.size=Pt(8.5); st.font.italic=False; st.font.color.rgb=RGBColor.from_string('374151')
        st.paragraph_format.space_before=Pt(3); st.paragraph_format.space_after=Pt(8); st.paragraph_format.keep_with_next=False
    for s in doc.sections:
        # Remove inherited running headers/footers from the v4.2 template.
        for para in s.header.paragraphs:
            para._element.clear_content()
        for para in s.footer.paragraphs:
            para._element.clear_content()
        add_page_number(s.footer.paragraphs[0])
        sectPr=s._sectPr
        pg=sectPr.find(qn('w:pgNumType'))
        if pg is None:
            pg=OxmlElement('w:pgNumType'); sectPr.append(pg)
        pg.set(qn('w:start'),'1')

def new_doc_from_template():
    src=Document(SRC_DOC); doc=Document(SRC_DOC)
    body=doc._element.body
    for child in list(body):
        if child.tag != qn('w:sectPr'): body.remove(child)
    style_doc(doc)
    return doc

def add_center(doc,text,bold=False,size=10):
    p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    r=p.add_run(text); r.bold=bold; r.font.name='Times New Roman'; r.font.size=Pt(size)
    return p

def add_body(doc,text):
    p=doc.add_paragraph(text,style='Normal'); p.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY
    return p

def add_caption(doc,text):
    p=doc.add_paragraph(text,style='Caption'); p.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY
    return p

def add_figure(doc,path,caption,width=6.55):
    p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(str(path),width=Inches(width))
    add_caption(doc,caption)

def add_table(doc, headers, rows, widths=None, font_size=8.2):
    table=doc.add_table(rows=1,cols=len(headers)); table.style='Table Grid'; table.alignment=WD_TABLE_ALIGNMENT.CENTER
    table.autofit=True
    hdr=table.rows[0]; set_repeat_table_header(hdr)
    for i,h in enumerate(headers):
        cell=hdr.cells[i]; cell.text=str(h); set_cell_shading(cell,'DCE6F1'); cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
        for r in cell.paragraphs[0].runs: r.bold=True; r.font.name='Arial'; r.font.size=Pt(font_size)
    for row in rows:
        cells=table.add_row().cells
        for i,val in enumerate(row):
            cells[i].text=str(val)
            cells[i].vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
            for p in cells[i].paragraphs:
                p.paragraph_format.space_after=Pt(0)
                for r in p.runs: r.font.name='Times New Roman'; r.font.size=Pt(font_size)
    return table

def add_note(doc,text):
    p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY
    r=p.add_run('Note. '); r.bold=True
    p.add_run(text)
    for rr in p.runs: rr.font.name='Times New Roman'; rr.font.size=Pt(8.5)
    p.paragraph_format.space_after=Pt(7)

def page_break(doc):
    doc.add_page_break()

# ---------- main manuscript ----------
def build_main():
    doc=new_doc_from_template()
    p=doc.add_paragraph(TITLE,style='Title'); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    add_center(doc,AUTHOR,bold=True,size=11)
    add_center(doc,AFFIL,size=9.5); add_center(doc,CORR,size=9.5); add_center(doc,ORCID,size=9.5)
    doc.add_paragraph()
    doc.add_heading('Abstract',level=1); add_body(doc,ABSTRACT)
    p=doc.add_paragraph(); r=p.add_run('Keywords: '); r.bold=True; p.add_run(KEYWORDS); p.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY
    doc.add_heading('1. Introduction',level=1)
    for para in INTRO: add_body(doc,para)
    add_figure(doc,FIGROOT/'Figure1_chemical_context_FINAL.png',FIG_CAPTIONS[1])

    doc.add_heading('2. Materials and methods',level=1)
    for heading,paras in METHODS.items():
        doc.add_heading(heading,level=2)
        for para in paras: add_body(doc,para)
        if heading=='2.1 Study design and corpus boundaries':
            add_caption(doc,'Table 1. Condition-matched series and experimental-provenance coverage.')
            rows=[
                ['UPAD','7 / 21','Mild steel; 1 N HCl','303 K; 0.01 M','EIS / Rct','0/0/0/21'],
                ['DUTTA','5 / 10','Mild steel; 1 M HCl','303 K; 1.00 mM','EIS / Rp','9/1/0/0'],
                ['OKEY','4 / 6','Mild steel; 1 M HCl','303 K; 1.00 mM','PDP / icorr','0/0/6/0'],
                ['GOPI','4 / 3','Mild steel; 1 M HCl','301 ± 2 K; 0.30 mM','PDP / icorr','0/0/3/0'],
                ['PRAJILA','3 / 3','Mild steel; 0.5 N HCl','303 K; 400 ppm','EIS / Rct','0/0/3/0'],
                ['ODEW','2 / 1','Mild steel; 0.1 M HCl','303 K; 0.0010 M','Gravimetry','0/0/0/1'],
                ['INDAZOLE','2 / 1','Q235 steel; 1 M HCl','298 K; 2.00 mM','PDP / icorr','0/0/1/0']]
            add_table(doc,['Series','Compounds / pairs','Metal and medium','Condition','Selected endpoint','A/B/C/D'],rows,font_size=7.6)
            add_note(doc,'A/B/C/D counts refer to the 45 eligible pair directions and describe experimental provenance and uncertainty; they are not score weights or a validated study-quality scale.')
    add_figure(doc,FIGROOT/'Figure2_audit_workflow_v43_Q1_FINAL.png',FIG_CAPTIONS[2])
    add_caption(doc,'Table 2. Dependence-aware analysis architecture and interpretive role.')
    rows=[
        ['Descriptor lineage','Primitive, exact-identity and shared-information layers','Prevents dependent outputs from being read as independent evidence'],
        ['Call identity','Same-compound nomination across pair-state units','Quantifies exact and partial directional reuse'],
        ['Primary score','HOMO, LUMO and dipole; equal series weighting','Low-redundancy headline'],
        ['Secondary score','Four interpretive families; equal series weighting','Chemical localization with overlap acknowledged'],
        ['Null reference','Exact within-series label shuffle','Corpus-specific calibration under preserved series structure'],
        ['Tie audit','A1/A5/A10; neutral 0.5 credit','Sensitivity to low numerical margins'],
        ['Checklist','10 experimental + 9 computational items','Reconstructable evidence and claim provenance'],
        ['r2SCAN-3c','Selected neutral fixed-geometry single points','Narrow molecular method sensitivity only']]
    add_table(doc,['Component','Operational rule','Interpretive role'],rows,font_size=8.0)

    doc.add_heading('3. Results',level=1)
    for heading,paras in RESULTS.items():
        doc.add_heading(heading,level=2)
        for para in paras: add_body(doc,para)
        if heading.startswith('3.2'):
            add_figure(doc,FIGROOT/'Figure3_algebraic_redundancy_Q1_FINAL.png',FIG_CAPTIONS[3])
            add_caption(doc,'Table 3. Equal-series score decomposition and exact label-shuffle calibration.')
            rows=[
                ['Raw-nine A0','0.6253','-','-','Repeated descriptor information retained'],
                ['Family-balanced A0','0.5868','0.4578-0.6887','-','Secondary interpretive summary'],
                ['Primitive A0','0.5694','0.4705-0.6610','0.0813','Low-redundancy primary result'],
                ['Primitive A10','0.5641','0.4802-0.6315','0.0638','Conservative tie-margin sensitivity']]
            add_table(doc,['Summary','Equal-series score','Series-resampling range','Label-shuffle p','Role'],rows,font_size=8.0)
            add_note(doc,'The raw-nine-minus-primitive A0 contrast is +0.0559 under identical series weighting. Series-resampling ranges are descriptive; label-shuffle probabilities are exact corpus-specific upper-tail values.')
        if heading.startswith('3.5'):
            add_figure(doc,FIGROOT/'Figure4_robustness_heterogeneity_Q1_FINAL.png',FIG_CAPTIONS[4])
        if heading.startswith('3.6'):
            add_figure(doc,FIGROOT/'Figure5_bounded_MC02_FINAL.png',FIG_CAPTIONS[5])
            add_caption(doc,'Table 4. Bounded worked examples and experimental provenance.')
            rows=[
                ['MC02: L3/L6','Class D; ΔIE = 13.951 pp','Donor concordant; acceptor, gap and dipole discordant','Primitive 0.333; family 0.250'],
                ['Dutta: 4NPBI/PBI','Class A; ΔIE = 8.000 pp','Donor discordant; acceptor, gap and dipole concordant','Primitive 0.667; family 0.750'],
                ['Prajila series','Class C; HATD < MATD < DMATD','Within-series contrasting progression','No cross-source effect-size pooling']]
            add_table(doc,['Comparison','Experimental evidence','Neutral family pattern','Approved role'],rows,font_size=8.0)
        if heading.startswith('3.7'):
            add_caption(doc,'Table 5. Proposed minimum information framework for corrosion-descriptor interpretations.')
            rows=[
                ['Experimental condition','Substrate; electrolyte/acid; temperature; inhibitor concentration; exposure/OCP','Defines the condition-matched target'],
                ['Endpoint evidence','Endpoint location; replicate count; dispersion; anomaly disclosure; formal pair assessment','Separates traceable ordering from resolved direction'],
                ['Molecular definition','Molecular state; solvent model; conformer/protomer policy','Defines the calculated chemical object'],
                ['Descriptor architecture','Primitive-versus-derived status; formula lineage; raw pair margins','Makes information reuse visible'],
                ['Decision rules','Favourable sign; numerical tie rule; indeterminate-call treatment','Prevents post hoc binary calls'],
                ['Generalization','Pair graph; series/cluster unit; series-level values','Avoids treating pairs and calls as independent'],
                ['Interpretation level','Molecular heuristic, local trend, surface calculation or mechanism','Aligns claim strength with model scope']]
            add_table(doc,['Reporting domain','Minimum information','Purpose'],rows,font_size=8.0)

    doc.add_heading('4. Discussion',level=1)
    for heading,paras in DISCUSSION.items():
        doc.add_heading(heading,level=2)
        for para in paras: add_body(doc,para)
    doc.add_heading('5. Limitations',level=1); add_body(doc,LIMITATIONS)
    doc.add_heading('6. Conclusions',level=1); add_body(doc,CONCLUSIONS)

    doc.add_heading('CRediT authorship contribution statement',level=1)
    add_body(doc,'Ahmet Güneş: Conceptualization, Methodology, Software, Validation, Formal analysis, Investigation, Data curation, Visualization, Writing - original draft, Writing - review and editing, Project administration.')
    doc.add_heading('Declaration of competing interest',level=1)
    add_body(doc,'The author declares that there are no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.')
    doc.add_heading('Funding',level=1); add_body(doc,'This research did not receive any specific grant from funding agencies in the public, commercial or not-for-profit sectors.')
    doc.add_heading('Data and code availability',level=1)
    add_body(doc,'The analysis is based on frozen series, compound, pair-state, descriptor-lineage, experimental-provenance, tie-margin, exact label-shuffle and checklist-coverage registries. The public archive available at the time of this draft is Zenodo v1.0.1 [27]. A submission-specific v2 archive containing the canonical registries, scripts, frozen protocol and complete figure provenance will be deposited before submission, and the final manuscript and dataset reference will be updated to the exact version DOI. Code is distributed under the MIT License; author-generated data, documentation and figure provenance are distributed under CC BY 4.0.')
    doc.add_heading('Declaration of generative AI and AI-assisted technologies in manuscript preparation',level=1)
    add_body(doc,'During preparation of this work, the author used OpenAI ChatGPT and Anthropic Claude for language editing, document organization and consistency checking. All numerical values, calculations, references, figures and scientific claims were independently reproduced, checked and approved by the author. No AI system generated primary scientific data or altered primary scientific images. The author takes full responsibility for the content of the article.')
    doc.add_heading('References',level=1)
    src=Document(SRC_DOC)
    ref_start=None
    for i,p in enumerate(src.paragraphs):
        if p.text.strip()=='References': ref_start=i+1; break
    for p in src.paragraphs[ref_start:]:
        if p.text.strip():
            q=doc.add_paragraph(p.text,style='Normal'); q.paragraph_format.first_line_indent=Cm(-0.6); q.paragraph_format.left_indent=Cm(0.6); q.paragraph_format.space_after=Pt(0); q.paragraph_format.line_spacing=1.0; [setattr(r.font,'size',Pt(9)) for r in q.runs]
    out=ROOT/'Gunes_CLR_Manuscript_v4_3_CS.docx'; doc.save(out)
    return out

# ---------- SI ----------
def copy_table(src_table, dest_doc):
    new_tbl=deepcopy(src_table._tbl); dest_doc._body._body.append(new_tbl)

def build_si():
    doc=Document(SRC_SI); style_doc(doc)
    # Update inherited v4.2 figure-provenance filenames to the audited v4.3-CS/Q1 assets.
    provenance_replacements={
        'Figure2_audit_workflow_FINAL':'Figure2_audit_workflow_v43_Q1_FINAL',
        'Figure3_naive_vs_audited_FINAL':'Figure3_algebraic_redundancy_Q1_FINAL',
        'Figure4_tie_margin_sensitivity_FINAL':'Figure4_robustness_heterogeneity_Q1_FINAL',
    }
    for tbl in doc.tables:
        for row in tbl.rows:
            for cell in row.cells:
                for old_name,new_name in provenance_replacements.items():
                    if old_name in cell.text:
                        for para in cell.paragraphs:
                            for run in para.runs:
                                if old_name in run.text:
                                    run.text=run.text.replace(old_name,new_name)
    # update top title and intro
    for p in doc.paragraphs:
        if p.style.name=='Title': p.text=TITLE; break
    intro='This Supporting Information documents the condition and endpoint provenance, compound values, pair classes, descriptor formulas, neutral primary and exploratory protonated score registries, series-level summaries, numerical-margin sensitivity, exact within-series label-shuffle reference, reporting-checklist coverage and selected r2SCAN-3c execution checks used in the present manuscript. Full machine-readable CSV files accompany the submission package. The corpus is purposively curated and does not support field-prevalence estimates.'
    for p in doc.paragraphs:
        if p.text.startswith('This Supporting Information documents'):
            p.text=intro; break
    # add rows to roadmap table
    t0=doc.tables[0]
    for row in [
        ['Descriptor lineage and call identity','Tables S24-S25; Figure S3','Frozen dependence classification and canonical 90-unit registry'],
        ['Exact label-shuffle reference','Table S26; Figure S4','Frozen protocol, exact enumeration and joint distributions'],
        ['Proposed reporting checklist','Tables S27-S28; Figure S2','Checklist definition and endpoint-level coverage matrix']]:
        cells=t0.add_row().cells
        for i,v in enumerate(row): cells[i].text=v
    doc.add_page_break()
    doc.add_heading('S15. Descriptor information lineage and call identity',level=1)
    add_body(doc,'The v4.3-CS analysis separates primitive inputs, an exact directional-identity chain and shared-information derivatives before summary scoring. Same-compound nomination identity is calculated from the frozen 90-unit canonical registry and is reported separately for the neutral and protonated-lowest layers.')
    cls=pd.read_csv(PHASEA/'01_DESCRIPTOR_DEPENDENCE_CLASSIFICATION.csv')
    add_caption(doc,'Table S24. Frozen descriptor information-lineage classification.')
    rows=[]
    for r in cls.itertuples(index=False):
        rows.append([r.label,r.dependence_level,r.dependence_class,r.formula_or_definition,r.A0_directional_relation])
    add_table(doc,['Descriptor','Level','Class','Formula/definition','Directional relation'],rows,font_size=7.2)
    mat=pd.read_csv(PHASEA/'02_CALL_IDENTITY_MATRIX_A0_ALL_STATES.csv')
    add_caption(doc,'Table S25. Combined 90-unit same-compound nomination identity matrix.')
    headers=list(mat.columns)
    add_table(doc,headers,[[f'{x:.3f}' if isinstance(x,(float,int)) and not isinstance(x,bool) else x for x in row] for row in mat.itertuples(index=False,name=None)],font_size=6.8)
    add_figure(doc,FIGROOT/'FigureS3_state_specific_call_identity_Q1_FINAL.png','Figure S3. State-specific call-identity matrices underlying the combined 90-unit matrix in Figure 3. Separate matrices are shown for the neutral and protonated-lowest descriptor states, each containing 45 eligible pair units. The exact gap/hardness/softness identity block is preserved in both states; the broader shared-information pattern varies by state.',width=6.5)

    doc.add_heading('S16. Exact within-series label-shuffle reference',level=1)
    add_body(doc,'The label-shuffle protocol was frozen before execution. Compound-level experimental labels were permuted only within each series, while descriptor nominations, compound membership, pair graphs and equal-series weighting remained fixed. Exact per-series enumeration and exact convolution generated 8,360,755,200 joint assignments for each profile.')
    shuffle=pd.read_csv(PHASEA/'06_WITHIN_SERIES_LABEL_SHUFFLE_RESULTS.csv')
    add_caption(doc,'Table S26. Exact within-series label-shuffle results.')
    rows=[]
    for r in shuffle.itertuples(index=False):
        rows.append([r.profile,f'{r.observed_equal_series_score:.6f}',f'{r.null_mean:.6f}',f'{r.null_q025:.6f}',f'{r.null_q975:.6f}',f'{r.upper_tail_p_plus1:.6f}',f'{int(r.n_joint_label_assignments):,}'])
    add_table(doc,['Profile','Observed','Null mean','2.5%','97.5%','Upper-tail p(+1)','Assignments'],rows,font_size=7.8)
    add_note(doc,'These are corpus-specific within-series reference distributions. They are not universal chance-accuracy distributions or equivalence tests.')
    add_figure(doc,FIGS4,'Figure S4. Exact within-series label-shuffle reference distributions. Separate exact distributions are shown for the neutral no-tie baseline (A0) and the conservative tie-margin audit (A10). Shaded bands denote the central 95% reference ranges, red lines the observed scores and dashed lines the null means.',width=6.5)

    doc.add_heading('S17. Proposed minimum reporting checklist and corpus coverage',level=1)
    add_body(doc,'The complete proposed minimum reporting checklist contains ten experimental-evidence items and nine computational-interpretation items. Only the experimental subset was applied to the seven source series because the computational items were not retrospectively audited against every original paper.')
    defs=pd.read_csv(PHASEA/'07_REPORTING_CHECKLIST_DEFINITION.csv')
    add_caption(doc,'Table S27. Proposed minimum reporting-checklist definitions.')
    rows=[]
    for r in defs.itertuples(index=False): rows.append([r.item_id,r.section,r.item_name.replace('_',' '),r.definition])
    add_table(doc,['ID','Section','Item','Definition'],rows,font_size=7.4)
    counts=pd.read_csv(PHASEA/'08_CORPUS_CHECKLIST_COVERAGE_COUNTS.csv')
    add_caption(doc,'Table S28. Experimental checklist coverage counts across the seven literature series.')
    rows=[]
    for r in counts.itertuples(index=False): rows.append([r.item_id,r.n_pass,r.n_partial,r.n_absent,r.n_not_assessable,f'{r.pass_fraction:.3f}'])
    add_table(doc,['Item','PASS','PARTIAL','ABSENT','NOT ASSESSABLE','PASS fraction'],rows,font_size=7.8)
    add_figure(doc,FIGROOT/'FigureS2_reporting_coverage_matrix_Q1_FINAL.png','Figure S2. Proposed minimum reporting-checklist coverage across the seven literature series. Rows represent source series and columns represent the ten endpoint-level experimental reporting items EXP01-EXP10. PASS, PARTIAL, ABSENT and NOT ASSESSABLE states derive from the frozen checklist audit. Coverage is endpoint-specific and does not constitute a global ranking of study quality.',width=6.5)

    doc.add_heading('S18. Additional provenance for the v4.3-CS reconstruction',level=1)
    add_body(doc,'The canonical 90-unit concordance table, exact label-shuffle distributions, checklist matrices, Q1-polished figure source data and audit logs accompany the submission package as machine-readable files. Figure 3B is rendered from the concordance table rebuilt directly from the frozen canonical registry rather than from the historical 96-unit exploratory table.')
    out=ROOT/'Gunes_CLR_Supplementary_Information_v4_3_CS.docx'; doc.save(out)
    return out

# ---------- highlights ----------
def build_highlights():
    doc=Document(); style_doc(doc)
    doc.add_heading('Highlights',level=1)
    bullets=[
        'Repeated descriptor weighting increased apparent concordance by 0.056.',
        'Gap, hardness and softness made identical calls in all 90 pair-state units.',
        'Primitive concordance did not exceed the frozen label-shuffle reference.',
        'Seven series showed strong heterogeneity despite stable tie handling.',
        'A minimum reporting checklist links descriptor claims to experimental evidence.'
    ]
    for b in bullets:
        p=doc.add_paragraph(style='List Bullet'); p.add_run(b)
    out=ROOT/'Gunes_CLR_Highlights_v4_3_CS.docx'; doc.save(out)
    (ROOT/'HIGHLIGHTS_CHARACTER_COUNTS.json').write_text(json.dumps({b:len(b) for b in bullets},indent=2),encoding='utf-8')
    return out

if __name__=='__main__':
    print(build_main())
    print(build_si())
    print(build_highlights())
