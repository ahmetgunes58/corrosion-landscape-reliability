# Release notes — v1.0.0 release candidate 3

- Frozen 7-series, 27-compound, 48-pair registry and 864-call descriptor-direction audit retained unchanged.
- Holm adjustment across the six pre-specified aggregate Fisher tests retained.
- Replaced the v11 figure layer with the user-corrected, standardized **v13** scripted layer.
- Enlarged structures and corrected clipping/overlap in the Graphical Abstract, Figure 1, Figure 5 and Figure S1.
- Figure S1 is reflowed for A4 portrait use; the ODEW pair is rotated 45° clockwise and locally enlarged.
- All seven canonical scripts now write to `figures/output_final/{svg,pdf,png,tiff}` and use consistent `final_v13` filenames.
- `make_all_figures.py` performs deterministic cleanup, regeneration and expected-output validation.
- Added v13 figure manifest, checksums, Table S22 provenance, captions, numbering map, contact sheet and integrated QC.
- Raw TIFFs are distributed as a compressed submission bundle to avoid GitHub per-file limits.
- GitHub URL and version-specific Zenodo DOI remain pending until repository creation and DOI reservation.

## Operational hardening in rc3

- Added a GitHub-detectable root `LICENSE` while retaining the explicit code/data dual-license files.
- Corrected the post-regeneration validation workflow so ignored Python cache files do not cause a false failure.
- Added deterministic release-manifest regeneration, checksum coverage verification and upload-readiness checks.
- Updated the Windows one-command workflow to rebuild figures, package TIFFs, validate, regenerate manifests and verify the upload set.
- No scientific tables, direction calls, statistics or claim guardrails were changed.
- Added a machine-readable permutation-null endpoint summary and an explicit scope note; no endpoint values changed.
- Added `.gitattributes` with checksum-stable LF normalization and explicit binary patterns for cross-platform clones.
