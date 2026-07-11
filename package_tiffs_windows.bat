@echo off
setlocal
python figures\scripts\package_submission_tiffs.py
if errorlevel 1 exit /b 1
python scripts\validation\validate_release.py
if errorlevel 1 exit /b 1
python scripts\validation\rebuild_release_manifests.py
if errorlevel 1 exit /b 1
python scripts\validation\verify_checksums.py
if errorlevel 1 exit /b 1
echo TIFF submission bundle and release manifests updated successfully.
endlocal
