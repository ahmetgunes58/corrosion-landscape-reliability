#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Regenerate the complete CLR v1.1 figure set from bundled CSV files."""
from pathlib import Path
import subprocess
import sys
HERE=Path(__file__).resolve().parent
for name in ["generate_figure2_3_4.py", "generate_figure1_5_S1.py"]:
    subprocess.run([sys.executable, str(HERE/name)], check=True)
print("All CLR RC2 figures regenerated successfully.")
