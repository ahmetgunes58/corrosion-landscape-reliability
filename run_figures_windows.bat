@echo off
setlocal
python figures\scripts\make_all_figures.py
if errorlevel 1 exit /b 1
python figures\scripts\package_submission_tiffs.py
if errorlevel 1 exit /b 1
python scripts\validation\validate_release.py
if errorlevel 1 exit /b 1
python scripts\validation\rebuild_release_manifests.py
if errorlevel 1 exit /b 1
python scripts\validation\verify_checksums.py
if errorlevel 1 exit /b 1
python scripts\validation\check_upload_readiness.py
if errorlevel 1 exit /b 1
echo Figure generation, TIFF packaging, validation and release-integrity checks completed successfully.
endlocal
