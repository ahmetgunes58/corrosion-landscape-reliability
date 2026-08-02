# r2SCAN-3c Gate 5 definitive forensic audit

## Gate decision

**PASS WITH STRICT LIMITATION**

The raw ORCA layer is computationally intact and may be retained only as a
**selected neutral fixed-xTB-geometry molecular method-sensitivity sentinel**.

It must not be described as independent validation, a full DFT benchmark,
a protonation/conformer robustness test, or surface/mechanistic evidence.

## Archive integrity

- Uploaded ZIP SHA-256: `14c0f2205d543fdf0f17512b261ad5524ed751edc946a96b18dbeea7d96d33e4`
- Supplied checksum: `14c0f2205d543fdf0f17512b261ad5524ed751edc946a96b18dbeea7d96d33e4`
- Checksum verification: **PASS**
- Planned compounds recovered: **8/8**
- ORCA input/output pairs recovered: **8/8**
- `.gbw` and `.property.txt` artifacts recovered: **8/8**
- Missing `.engrad` and `.hess` files are expected because the jobs were single points.

## Computational protocol

All eight jobs used:

- ORCA **6.1.1**
- `r2SCAN-3c TightSCF CPCM(Water)`
- charge/multiplicity **0/1**
- four MPI processes
- `%maxcore 3000`
- SCF maximum 300 iterations
- one fixed neutral GFN2-xTB/ALPB(water) optimized geometry per compound

Every input geometry is exactly identical to its archived xTB source geometry
(maximum coordinate residual **0.0 Å**).

## Execution and parsing

- Normal ORCA termination: **8/8**
- SCF convergence: **8/8**, in 12–
  17 cycles
- Final-energy reproduction: **8/8**
- HOMO/LUMO/gap reproduction: **8/8**
- ORCA startup small-gap notices occurred for **DUT_4NPBI** and **L6**;
  both calculations nevertheless converged normally.
- No wavefunction-stability analysis was run. This is acceptable for the
  bounded neutral-singlet sentinel but prevents a stronger benchmark claim.

## Selected-pair results

Across the five selected pairs, the raw descriptive direction counts are:

- HOMO: **4/5**
- LUMO: **1/5**
- gap: **2/5**
- all calls: **7/15**

These values are not inferential accuracy estimates. The panel is selected,
the metrics are not independent, and the five pairs do not constitute a
representative sample.

GFN2-xTB and r2SCAN-3c give the same pair direction for
**13/15** selected metric calls:

- HOMO: **5/5**
- LUMO: **4/5**
- gap: **4/5**

## MC02: L3 versus L6

At the selected neutral geometries:

- HOMO favors L3 by **0.4021 eV**
  and matches the source-reported IE direction.
- LUMO favors L6 by **1.5908 eV**
  and opposes the source-reported IE direction.
- gap favors L6 by **1.1887 eV**
  and opposes the source-reported IE direction.

All three signs agree with the corresponding neutral xTB directional calls.
This supports only the following bounded statement:

> At the selected neutral xTB geometries, the MC02 donor/transfer versus
> acceptor/gap directional split persisted after changing the electronic-
> structure method from GFN2-xTB to r2SCAN-3c.

It does not establish experimental significance, adsorption behavior,
mechanism, or robustness to protonation and conformational selection.

## Selection chronology

The eight-compound target file and scripts were timestamped before the ORCA
calculations and already identified the L3/L6 MC02 use. Therefore there is no
evidence that the r2SCAN compound panel was chosen after inspecting the ORCA
orbital results.

However, MC02 itself had already been selected from the upstream experimental
and xTB reliability analysis. The final pair-plan file was also completed after
the ORCA outputs. The layer is consequently a **selected follow-up sensitivity
calculation**, not preregistered external validation.

## Numerical caution

The PRA_MATD/PRA_DMATD r2SCAN LUMO difference is approximately **0.0005 eV**.
Its direction is opposite to xTB and is numerically negligible at the reported
precision. It should be treated as a near-tie, not substantive evidence.

## Manuscript disposition

### Retain

- the raw execution-integrity statement;
- the fact that MC02 HOMO/LUMO/gap signs persist at the selected neutral geometries;
- the label “selected molecular r2SCAN-3c single-point sentinel”;
- the full raw audit in the SI/repository.

### Remove or prohibit

- “independent validation” or “DFT confirmation”;
- “full DFT benchmark”;
- protonation/protomer/conformer robustness attributed to r2SCAN-3c;
- adsorption, surface or Fe-coordination implications;
- use of 7/15 as an accuracy estimate;
- r2SCAN support for an MC02 mechanism.

## Gate 5 closure

**Gate 5 is CLOSED: PASS WITH STRICT LIMITATION.**

The scientific scope may now be frozen and manuscript v4 reconstruction may begin.
