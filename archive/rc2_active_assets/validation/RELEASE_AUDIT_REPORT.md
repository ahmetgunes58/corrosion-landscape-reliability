# CLR canonical repository 2.0.0-rc2 — release audit

## Decision

**PASS_RC2 — submission candidate v4.2 and frozen final artwork are integrated.**

This remains a release candidate because the version-specific Zenodo DOI has not
been assigned. No DOI was invented.

## Package identity

- Repository directory: `corrosion-landscape-reliability-v2.0.0-rc2`
- Prepared: 2026-07-30
- Scientific gates closed: 1-6
- Active Fe surface/cluster layers: none
- Manuscript/SI candidate: v4.2
- Figure authority: `CLR_Q1_FINAL_FIGURES_v1_1_fix1`
- Previous immutable version: Zenodo v1.0.1, DOI 10.5281/zenodo.21314253

## Audit results

- Release validation: **RELEASE_VALIDATION=PASS_RC2 checks=54 failed=0**
- Core reproduction: **CORE_REPRODUCTION=PASS series=7 pairs=45 pair_states=90 calls=810**
- Figure regeneration: **FIGURE_REGENERATION=PASS figures=7 formats=3 png_pixel_match=7**
- Manuscript/SI numeric crosswalk: **21/21 PASS**
- Figure/caption/source-data integration crosswalk: **31/31 PASS**
- DOCX render/layout QA: **15/15 PASS**
- Canonical counts: 7 series, 27 compounds, 45 eligible pairs, 90 pair-state rows, 810 calls
- Experimental evidence tiers: A/B/C/D = 9/1/13/22
- Gate 6 ties: A1/A5/A10 = 59/154/274
- r2SCAN raw text coverage: 8 inputs and 8 outputs
- Chemical structure registry: 27/27 valid, unique canonical SMILES records
- Invalidated Fe directories in active data: **absent**

## RC2 changes relative to RC1

- replaced the RC1 figure set with final colorblind-safer submission artwork;
- corrected Figure 1C to `HATD < MATD < DMATD`;
- replaced one dense structure atlas with landscape Figures S1a and S1b;
- added final v4.2 captions and a formal figure-freeze note;
- updated manuscript/SI hashes from v4.1 to v4.2;
- added 31/31 integration and 15/15 render-QA records;
- expanded release validation from five main figures to all seven figure assets;
- retained the RC1 scientific datasets and conclusions without recalculation.

## Scientific policy checks

The active canonical layer contains no Fe interaction energies, Fe direction rates,
adsorption/convergence support, call-level Fisher/Holm inference, or shared DeltaZ
cliff classification as a current scientific result. Fe110 and Fe4 materials remain
segregated under audit directories with explicit invalidation notices.

## Remaining release actions

1. Upload RC2 to a temporary GitHub branch/tag and rerun validation there.
2. Inspect the Zenodo metadata preview without publishing an RC DOI.
3. Promote to `v2.0.0`, obtain the exact version DOI and patch metadata/manuscript/SI.
4. Rebuild checksums and repeat the independent extract audit.
5. Publish only when the DOI-patched final package remains PASS.

## Non-blocking disclosure

The original historical screening denominator, some early fingerprint settings and
unreported primary-study uncertainty cannot be reconstructed. These limitations are
explicitly documented and are not concealed by the release.
