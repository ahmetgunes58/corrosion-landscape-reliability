# CLR Master Evidence Table v03c

This update integrates the r2SCAN-3c DFT sentinel with the v03/v03b master evidence table.

## Key validation
- DFT targets: 8/8 parsed PASS.
- DFT sentinel pairs: 5/5 scored PASS.
- MC02 L3/L6 present and PASS.
- MC02 DFT direction: gap WRONG, HOMO OK, LUMO WRONG.

## Interpretation guardrails
1. Do not claim that descriptors generally fail in activity cliffs.
2. Do claim local, pair-specific, descriptor-class-dependent reliability mapping.
3. The r2SCAN-3c sentinel is a directional sanity check on selected xTB geometries, not a full DFT benchmark layer.
4. The load-bearing result is the L3/L6 p-NO2 local counterexample: xTB neutral/protonated + Fe4 + Fe110-like + DFT gap/LUMO all preserve the failure direction, while HOMO succeeds.

## Current Q1 framing
Case-study diagnostic framework for local reliability, suitable for Journal of Molecular Liquids-style submission after final figure/manuscript planning.
