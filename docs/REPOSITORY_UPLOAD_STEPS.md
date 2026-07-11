# Repository upload steps

## 1. Create the GitHub repository

Create a public repository named:

`corrosion-landscape-reliability`

Do not initialize it with a README, licence or `.gitignore`, because those files already exist in this folder.

## 2. Upload this folder

Upload the **contents** of the repository folder, not the outer folder itself. Confirm that `README.md`, `source_data/`, `figures/`, `scripts/` and `docs/` are visible at the repository root.

Preferred authenticated GitHub CLI workflow from the repository root:

```bat
gh auth status
python scripts\validation\validate_release.py
python scripts\validation\verify_checksums.py
python scripts\validation\check_upload_readiness.py
git init
git add .
git commit -m "Initial public release candidate: v1.0.0-rc3"
git branch -M main
gh repo create corrosion-landscape-reliability --public --source=. --remote=origin --push
```

The `gh repo create` command creates the public remote under the authenticated GitHub account and pushes the existing local commit. Do not create a final release tag until the GitHub URL and reserved Zenodo DOI have been inserted and the final metadata commit has passed validation.

## 3. Validate after upload

```bash
python scripts/validation/validate_release.py
```

The raw TIFF files are intentionally excluded from Git tracking. The complete TIFF bundle is available under `figures/submission_tiff/`.

## 4. Reserve Zenodo DOI

Create a Zenodo draft for the versioned release, upload the repository release ZIP, reserve a DOI and keep the draft unpublished until the DOI has been inserted into the manuscript, SI, README, `.zenodo.json`, `CITATION.cff` and release metadata.

## 5. Final release tag

After identifier insertion and final checksum regeneration, create the GitHub release tag:

`v1.0.0`
