# Release notes — v1.0.1

Release date: 2026-07-11

## Correction

- Corrected the Fe4 `observed_higher_IE` labels by deriving the experimental winner from `IE_i` and `IE_j` rather than carrying a constant `i` label.
- Recomputed the Fe4 audit, interpreted table, aggregate summary and pair-stability summary.
- Corrected Fe4 result: 3/7 OK in both neutral and lowest-energy protonated states; wrong pairs MC02, MC04, MC05 and MC12.
- Updated the master-evidence table and summary to distinguish Fe4 from finite Fe(110)-like outcomes.
- Added deterministic correction scripts and regression validation based on raw IE and Fe4 interaction energies.
- Unchanged: Fe4 interaction energies and orientations, 864-call descriptor audit, cliff-control/Holm results, finite Fe(110)-like sentinel, r2SCAN-3c sentinel and MC02-specific figure content.

## Identifiers

- Version-specific Zenodo DOI: https://doi.org/10.5281/zenodo.21314253
- Previous immutable v1.0.0 DOI: https://doi.org/10.5281/zenodo.21309691
- Release tag: `v1.0.1`

---

# Release notes — v1.0.0

- Frozen 7-series, 27-compound, 48-pair registry and 864-call descriptor-direction audit retained unchanged.
- Holm adjustment across the six pre-specified aggregate Fisher tests retained.
- Standardized v13 scripted figure layer retained for the Graphical Abstract, Figures 1–5 and Figure S1.
- Enlarged structures and corrected clipping/overlap in the Graphical Abstract, Figure 1, Figure 5 and Figure S1.
- Figure S1 is reflowed for A4 portrait use; the ODEW pair is rotated 45° clockwise and locally enlarged.
- All seven canonical scripts write to `figures/output_final/{svg,pdf,png,tiff}` and use consistent `final_v13` filenames.
- `make_all_figures.py` performs deterministic cleanup, regeneration and expected-output validation.
- Included v13 figure manifest, checksums, Table S22 provenance, captions, numbering map, contact sheet and integrated QC.
- Raw TIFFs are distributed as a compressed submission bundle to avoid GitHub per-file limits.
- Public repository established at https://github.com/ahmetgunes58/corrosion-landscape-reliability.
- Version-specific Zenodo DOI reserved: https://doi.org/10.5281/zenodo.21309691.
- Final release metadata set to version 1.0.0 and planned tag `v1.0.0`.

## Operational hardening inherited from rc3

- Added a GitHub-detectable root `LICENSE` while retaining the explicit code/data dual-license files.
- Corrected the post-regeneration validation workflow so ignored Python cache files do not cause a false failure.
- Added deterministic release-manifest regeneration, checksum coverage verification and upload-readiness checks.
- Updated the Windows one-command workflow to rebuild figures, package TIFFs, validate, regenerate manifests and verify the upload set.
- Added a machine-readable permutation-null endpoint summary and an explicit scope note; no endpoint values changed.
- Added `.gitattributes` with checksum-stable LF normalization and explicit binary patterns for cross-platform clones.
- No scientific tables, direction calls, statistics or claim guardrails were changed during identifier insertion.
