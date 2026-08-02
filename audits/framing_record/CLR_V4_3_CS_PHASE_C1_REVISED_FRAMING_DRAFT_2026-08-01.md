# CLR v4.3-CS - Phase C1 Revised Framing Draft

**Primary title:** Multiple electronic descriptors can agree without adding evidence: a condition-matched audit of corrosion-inhibitor rankings

**Decision:** Claude review incorporated; framing revised before full manuscript restoration.

## Abstract

Electronic descriptors are widely used to rationalize corrosion-inhibitor performance, and agreement among several descriptors is often presented as convergent support. Yet many reported quantities reuse the same frontier-orbital information, so multi-descriptor agreement need not add evidential weight. We audited seven condition-matched primary-study micro-series comprising 27 compounds, 45 eligible within-series pairs, 90 pair-state units and 810 descriptor calls. Descriptor lineage was separated into primitive inputs, an exact directional-identity block and shared-information derivatives. Under identical equal-series weighting, the neutral raw-nine concordance score decreased from 0.625 to 0.569 when the summary was restricted to the low-redundancy HOMO/LUMO/dipole set, a difference of +0.056 attributable to repeated descriptor weighting. The residual primitive score did not exceed the frozen exact within-series label-shuffle reference at the 0.05 level (upper-tail p = 0.081), and the same conclusion was retained under the conservative tie-margin audit. Series-level results were heterogeneous, while source conditions and selected endpoints were traceable in all seven series but endpoint uncertainty suitable for formal pair assessment was available in only one. Thus, apparently convergent electronic-descriptor directions can arise from information reuse without adding independent support. Corrosion-inhibitor studies should distinguish primitive from derived quantities, treat the experimental series as the generalization unit, declare numerical-tie rules and report endpoint uncertainty before assigning mechanistic meaning to descriptor agreement.

**Keywords:** corrosion inhibitors; electronic descriptors; information reuse; condition-matched audit; label-shuffle reference; experimental provenance; series clustering

## Introduction

Molecular electronic descriptors remain a common explanatory language in computational studies of organic corrosion inhibitors. HOMO and LUMO energies, the HOMO-LUMO gap, dipole moment, hardness, softness, electronegativity, electrophilicity and charge-transfer proxies are routinely interpreted through fixed directional heuristics. Such quantities can support local hypotheses, but their relationship to inhibition performance depends on molecular state, electrolyte composition, competitive adsorption, surface structure, coverage and measurement protocol [1-7]. The relevant question is therefore not whether an isolated descriptor is universally reliable, but what evidential weight should be assigned when several descriptors appear to support the same within-series ordering.

That apparent agreement may be structurally overstated. The HOMO-LUMO gap determines hardness and, through inversion, softness; electronegativity, electrophilicity and the commonly used ΔN proxy are further functions of the same frontier-orbital energies. Gap, hardness and softness can therefore reproduce the same-compound nomination for a pair, while other derived quantities reuse substantial portions of the same information. Reporting these outputs as separate confirmations can make one electronic contrast appear to have been replicated. Formula dependence itself is well known. What has not been quantified is how much repeated information shifts the headline concordance under a common weighting scheme, and whether the residual primitive signal survives a corpus-specific null reference.

A second dependence structure arises from the experimental design. Compounds are commonly compared in small literature series, and complete within-series pair graphs reuse the same compounds across overlapping comparisons. These pairs are useful for mapping local patterns but are not independent inferential observations. Inhibition efficiencies from different studies also cannot be pooled without regard to endpoint, concentration, exposure time, blank definition or uncertainty. A source-reported ordering can define a condition-matched audit target even when the underlying pair difference is not formally uncertainty-resolved. A defensible analysis must therefore align descriptor information lineage, series clustering and experimental provenance.

The unresolved methodological problem is consequently more specific than whether derived descriptors are correlated. It is whether repeated electronic information changes the apparent agreement attributed to a descriptor panel, whether any remaining low-redundancy signal is distinguishable from an explicit within-series null, and how those conclusions vary among experimental series and numerical-tie policies. Addressing this problem requires three separations: exact directional identity versus broader shared-information dependence; call- and pair-level counts versus series-level generalization; and source-reported orderings versus uncertainty-resolved experimental evidence.

Here, seven condition-matched primary-study micro-series containing 27 compounds and 45 eligible within-series pairs were reconstructed [13-19]. Neutral GFN2-xTB descriptors provide the primary molecular layer, while one lowest-energy protonated structure per compound is retained only as an exploratory Supporting Information sensitivity. We classify descriptor information lineage, quantify same-compound nomination identity across 90 pair-state units, decompose equal-series raw-nine, family-balanced and primitive scores, and calibrate the primitive result against a protocol-frozen exact within-series label-shuffle reference. We further examine between-series heterogeneity, pre-specified numerical-margin handling and endpoint-level reporting coverage. The aim is not to estimate field-wide predictive accuracy or validate a surface mechanism, but to determine when multi-descriptor agreement adds evidence and when it mainly repeats information already present in the underlying frontier-orbital quantities.

## Results architecture

### 3.1 Electronic descriptors contain exact and shared-information dependence

**Narrative function:** Open Results with the most concrete and visually immediate finding.

The descriptor architecture separated three primitive quantities (HOMO, LUMO and dipole), an exact directional-identity chain (gap, hardness and softness), and shared-information derivatives (electronegativity, electrophilicity and ΔN). Here, same-compound nomination identity means that two descriptors select the same member of an experimental pair as the directionally favoured compound. Gap, hardness and softness made the same nomination in all 90 eligible pair-state units. Other frontier-derived quantities were not always directionally identical, but still reused the same HOMO/LUMO and gap information. A nine-descriptor agreement count therefore cannot be interpreted as nine independent pieces of electronic evidence.

**Exact evidence:** 90 pair-state units; gap/hardness/softness identity fraction = 1.000 in both states; canonical 90-unit concordance table.

**Figure/table anchors:** Figure 3A-B; Figure S3; Tables S6-S7.

**Drafting boundary:** Use exact directional identity and shared-information dependence. Define call identity in plain language at first use.

### 3.2 Repeated descriptor weighting changes apparent concordance by a quantifiable amount

**Narrative function:** Present the central novelty immediately after the dependence architecture.

Under identical equal-series weighting, the neutral raw-nine score was 0.6253, the family-balanced score was 0.5868 and the low-redundancy primitive score was 0.5694. The raw-nine-minus-primitive contrast was therefore +0.0559. Because series weights were held constant, this difference isolates the aggregation consequence of retaining repeated descriptor information rather than mixing descriptor multiplicity with series-size correction. The result is an increase in apparent concordance under redundant weighting; it does not imply that every derived descriptor is chemically uninformative.

**Exact evidence:** Raw-nine A0 = 0.625321; family-balanced A0 = 0.586791; primitive A0 = 0.569388; raw-nine - primitive = 0.055933.

**Figure/table anchors:** Figure 3C; revised Table 3; numerical crosswalk.

**Drafting boundary:** Do not use the pooled 0.5654 raw-nine value for this same-weighting contrast.

### 3.3 Experimental evidence is traceable but uncertainty is sparse

**Narrative function:** Establish the evidential ceiling after the central result has been shown.

All seven literature series passed the condition- and endpoint-traceability audit, and the 27 selected compound values matched the frozen source registry. The 45 eligible pair directions comprised nine class-A, one class-B, 13 class-C and 22 class-D comparisons. This traceability did not imply uniform inferential strength: replicate counts for the selected endpoint were explicit in only two of seven series, and uncertainty suitable for formal pair-direction assessment was available in only one. The experimental orderings are valid condition-matched audit targets, but most cannot be treated as statistically resolved pair differences.

**Exact evidence:** 7/7 condition and endpoint traceability; 27/27 selected values; A/B/C/D = 9/1/13/22; replicate count 2/7; selected-endpoint uncertainty and formal pair assessment 1/7.

**Figure/table anchors:** Table 1; Figure S2; Tables S2-S5.

**Drafting boundary:** Do not convert traceability into a study-quality ranking or uncertainty resolution.

### 3.4 Primitive concordance relative to the frozen within-series label-shuffle reference

**Narrative function:** Calibrate the low-redundancy result without treating 0.5 as a universal chance accuracy.

The neutral primitive score was 0.5694. Its seven-series resampling sensitivity range included the descriptive 0.5 reference. Under the protocol-frozen exact within-series label-shuffle analysis, the null mean was 0.5000 and the upper-tail p value was 0.0813. The conservative tie-margin result gave the same qualitative conclusion. Thus, after obvious descriptor redundancy was removed, the observed primitive concordance did not exceed the corpus-specific label-shuffle reference at the 0.05 level. This result should not be described as no signal, non-significance in a universal sense, or equivalence to chance.

**Exact evidence:** A0: observed 0.569388, null mean 0.5000, null q0.025-q0.975 = 0.405669-0.594331, p = 0.081345. A10: observed 0.564059, null range 0.421655-0.578345, p = 0.063765.

**Figure/table anchors:** Figure 3C; SI null-distribution table/figure; frozen protocol and hash record.

**Drafting boundary:** Use within-series label-shuffle reference; avoid not significant, no signal, universal chance, predictive accuracy or equivalence.

### 3.5 Series heterogeneity and numerical-margin robustness

**Narrative function:** Show why the seven-series landscape matters more than the aggregate alone.

Neutral primitive scores ranged from 0.333 to 0.778 across the seven literature series; the largest Upadhyay series was 0.508, close to the descriptive 0.5 reference. The A1, A5 and A10 profiles treated 59, 154 and 274 of 810 calls as indeterminate. Despite this, the equal-series primitive and family-balanced summaries changed only modestly. The aggregate was therefore not driven by arbitrarily small descriptor margins. By contrast, the exploratory upper-minus-lower response-separation contrast changed sign, magnitude and series-sign structure across tie policies, with only five series contributing. It remains a secondary instability result rather than a headline claim.

**Exact evidence:** Series A0 range 0.333333-0.777778; UPAD 0.507937. Primitive A1/A5/A10 = 0.558617/0.568481/0.564059; family = 0.581080/0.576885/0.559155; tie counts 59/154/274.

**Figure/table anchors:** Figure 4A-C; Tables S10-S14 and S21.

**Drafting boundary:** Series-resampling bars are descriptive sensitivity ranges, not calibrated population confidence intervals.

### 3.6 Bounded local patterns remain scaffold- and provenance-dependent

**Narrative function:** Retain chemically interpretable examples after the general result.

The bounded MC02 comparison and the formally resolved Dutta comparator illustrate why local descriptor patterns require both chemical and experimental context. MC02 remained determinate under the conservative margin audit but had class-D experimental provenance; donor/transfer heuristics followed the source ordering, whereas the acceptor/electrophilicity, gap/softness and dipole/orientation families did not. The class-A Dutta pair showed a contrasting family pattern. Selected neutral r2SCAN-3c single points preserved the MC02 HOMO-versus-LUMO/gap sign split, supporting only a narrow molecular method-sensitivity statement.

**Exact evidence:** MC02 primitive 0.333, family-balanced 0.250, all neutral calls determinate at A10; Dutta comparator primitive 0.667, family-balanced 0.750.

**Figure/table anchors:** Figures 1 and 5; Table 4; Tables S17-S19 and S22.

**Drafting boundary:** No universal substituent rule, independent validation, adsorption claim or Fe-layer claim.

### 3.7 Proposed minimum reporting checklist and observed corpus coverage

**Narrative function:** End Results with the practical contribution that follows from the audit.

The corpus audit was translated into a proposed minimum reporting checklist linking experimental conditions, selected-endpoint provenance, replicate information, molecular-state definitions, descriptor lineage, numerical margins, tie rules and the series-level generalization unit. Basic condition and endpoint traceability was complete across the seven series, but replicate and uncertainty reporting were the limiting elements. The checklist is an endpoint-specific transparency framework, not a global quality score. Its purpose is to make the evidential status of a descriptor direction reconstructable before mechanistic interpretation is assigned.

**Exact evidence:** EXP01-04, EXP06 and EXP09: 7/7 pass; EXP05: 6 pass + 1 partial; EXP07: 2/7; EXP08: 1/7; EXP10: 1/7 pass and 6 not assessable.

**Figure/table anchors:** Figure S2; proposed checklist table; machine-readable coverage matrix.

**Drafting boundary:** Use proposed minimum reporting checklist, not standard; do not rank entire studies.

## Phase C2 mandatory drafting constraints

1. Results must open with the exact gap/hardness/softness same-compound nomination finding, followed by the same-weighting score decomposition.
2. Experimental uncertainty is presented third as the evidential ceiling, not as the opening result.
3. The Discussion opening sentence must synthesize both central results: redundant weighting raises apparent agreement, while the residual primitive score does not exceed the frozen within-series label-shuffle reference.
4. Results paragraphs end with findings. Defensive qualifications are consolidated in Methods and Limitations rather than repeated after every result.
5. The Methods must contain one transparent Fe(110) sentence: **“Previously explored Fe(110)-interaction outputs were excluded from the inferential analysis after failing the project’s validation and reproducibility gates; no adsorption-energy or surface-mechanism claim is made from that layer.”**
6. For p = 0.081 and p = 0.064, use “did not exceed the frozen within-series label-shuffle reference at the 0.05 level.” Do not use “not significant,” “no signal” or “equivalent to chance.”
7. Define “call identity” once as same-compound nomination identity, then use the shorter technical term.

## Phase C2 approval status

**Framing decision after revision:** PROCEED_TO_FULL_REWRITE, subject to author review of this revised C1 document.