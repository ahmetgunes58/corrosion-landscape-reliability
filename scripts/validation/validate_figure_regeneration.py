#!/usr/bin/env python
from pathlib import Path
import shutil, subprocess, sys, tempfile
from PIL import Image, ImageChops
root=Path(sys.argv[1] if len(sys.argv)>1 else '.').resolve()
figroot=root/'figures'
names=['Figure1_chemical_context_FINAL','Figure2_audit_workflow_FINAL','Figure3_naive_vs_audited_FINAL','Figure4_tie_margin_sensitivity_FINAL','Figure5_bounded_MC02_FINAL','FigureS1a_structure_atlas_FINAL','FigureS1b_structure_atlas_FINAL']
with tempfile.TemporaryDirectory(prefix='clr_figregen_') as td:
 tmp=Path(td)/'figures'; shutil.copytree(figroot,tmp)
 for ext in ['png','pdf','svg']:
  for p in (tmp/ext).glob('*'): p.unlink()
 cp=subprocess.run([sys.executable,str(tmp/'scripts/generate_all_final_figures.py')],cwd=tmp,text=True,capture_output=True)
 if cp.returncode!=0:
  print(cp.stdout); print(cp.stderr); raise SystemExit('FIGURE_REGENERATION=FAIL script')
 failures=[]
 for name in names:
  for ext in ['png','pdf','svg']:
   p=tmp/ext/f'{name}.{ext}'
   if not p.is_file() or p.stat().st_size<1000: failures.append(f'missing {ext}/{name}.{ext}')
  a=Image.open(figroot/'png'/f'{name}.png').convert('RGBA')
  b=Image.open(tmp/'png'/f'{name}.png').convert('RGBA')
  if a.size!=b.size or ImageChops.difference(a,b).getbbox() is not None:
   failures.append(f'png pixel mismatch {name}')
 if failures:
  print('FIGURE_REGENERATION=FAIL'); print('\n'.join(failures)); raise SystemExit(1)
print('FIGURE_REGENERATION=PASS figures=7 formats=3 png_pixel_match=7')
