# GitHub upload readiness — v1.0.0-rc3

Status: **PASS after independent archive audit and workflow hardening**

- Repository root is version-neutral: `corrosion-landscape-reliability`.
- No release-candidate file exceeds GitHub's 100 MiB hard per-file limit; the largest tracked file is the compressed TIFF bundle.
- Raw TIFF files are excluded through `.gitignore`; the complete TIFF set is tracked as one compressed bundle.
- No credentials, access tokens, private keys, machine-specific absolute paths, cache files or copyrighted literature PDFs are present in the release set.
- `.gitattributes` enforces checksum-stable LF text normalization across Windows, macOS and Linux clones.
- `CITATION.cff`, `.zenodo.json` and release YAML parse successfully; GitHub URL and Zenodo DOI remain intentionally pending.
- All figure scripts use release-relative paths and write to `figures/output_final/{svg,pdf,png,tiff}`.
- The v13 figure rebuild completes successfully.
- Scientific validation returns `OVERALL=PASS`.
- Release SHA-256 coverage verification returns `CHECKSUM=PASS`.
- `run_figures_windows.bat` now performs the complete rebuild/package/validation/manifest/checksum sequence without a Python-cache false failure.

Scope note: the repository reproduces the reporting, validation and figure layers from frozen source tables. It validates but does not rerun the underlying xTB, Fe-cluster or ORCA calculations.
