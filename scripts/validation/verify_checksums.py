#!/usr/bin/env python
from pathlib import Path
import csv, hashlib, sys
root=Path(sys.argv[1] if len(sys.argv)>1 else '.').resolve()
manifest=root/'SHA256SUMS.tsv'
rows=list(csv.DictReader(manifest.open(encoding='utf-8'),delimiter='\t'))
failed=[]
listed={r['path'] for r in rows}
for r in rows:
 p=root/r['path']
 if not p.is_file(): failed.append(f'MISSING {r["path"]}'); continue
 h=hashlib.sha256(p.read_bytes()).hexdigest()
 if h!=r['sha256']: failed.append(f'HASH {r["path"]}')
all_files={str(p.relative_to(root)).replace('\\','/') for p in root.rglob('*') if p.is_file()}
allowed_unlisted={'SHA256SUMS.tsv','MANIFEST.tsv'}
extra=sorted(all_files-listed-allowed_unlisted)
missing=sorted(listed-all_files)
if extra: failed.append('UNLISTED '+','.join(extra))
if missing: failed.append('LISTED_MISSING '+','.join(missing))
if failed:
 print('CHECKSUM=FAIL'); print('\n'.join(failed)); raise SystemExit(1)
print(f'CHECKSUM=PASS files={len(rows)} coverage=complete_excluding_control_manifests')
