# Definitive forensic audit of the Fe4 calculation layer

## Gate decision

**FAIL / INVALIDATED AS ADSORPTION OR LOCAL-COORDINATION EVIDENCE / REMOVE FROM THE MANUSCRIPT**

The Fe4 files do not show the catastrophic atom-overlap failure found in the finite Fe(110)-like layer.
Nevertheless, the layer is not a physically interpretable adsorption or Fe-coordination model.

## Integrity and protocol

- Uploaded bundle SHA-256: `36e2851b80d867972053bbc5245fbf6af9c4e23d21a53c06f29c7b26554adae7`
- Archive entries: 298
- Complex outputs audited: 40/40
- xTB version: 6.7.1
- Method: GFN2-xTB/ALPB(water), single-point only
- Complex charges: 0 for neutral and +1 for protonated inputs
- All 40 complex calculations used zero unpaired electrons
- Fe4 geometry: a fixed four-atom square with Fe–Fe = 2.48 Å
- Molecular placement: the raw molecular coordinates were translated, not rotated or relaxed
- Vertical rule: the lowest molecular atom was placed at z = 2.15 Å

Interaction-energy arithmetic reproduces the archived tables. The failure is therefore conceptual and
geometric, not a unit-conversion or transcription error.

## Findings

### 1. No severe atom overlap

The shortest Fe–molecule distance across the 40 inputs is
2.185 Å. No input contains a contact below 2.0 Å.
Therefore Fe4 is not invalid for the same reason as the previous Fe(110)-like layer.

### 2. The “hetero-anchor” construction does not create a heteroatom–Fe contact

The generator aligns the chosen heteroatom only in x-y. The entire molecule is shifted in z using
its globally lowest atom. Consequently, the nominal anchor atoms are
2.932–5.713 Å
from the nearest Fe atom, with a median of 4.654 Å.

All 40 xTB topology files contain zero Fe–molecule topology bonds. The layer is therefore not a
heteroatom-coordination test in operational terms.

### 3. Raw molecular rotations are arbitrary and non-standardized

The input generator performs translations only. It inherits the Cartesian orientation of each preceding
isolated-molecule optimization, whose absolute rotation has no physical meaning. Heavy-atom PCA shows
surface-plane normal angles ranging from 2.9° to
71.0°.

Thus some molecules enter approximately surface-parallel and others strongly tilted or nearly
perpendicular. Neutral and protonated forms of the same compound may also enter with different raw
rotations. The two tested “orientations” are only lateral translations and do not test rotational or
adsorption-site robustness.

### 4. These are high-gradient, nonstationary single points

Gradient norms range from 0.127 to
0.209 Eh/a0. No geometry optimization, constrained relaxation,
height scan or stationary-point verification was performed.

The values therefore represent contact energies at arbitrary, non-equilibrium geometries, not adsorption
energies or binding energies.

### 5. The Fe4 electronic state was not audited

Every complex reports zero unpaired electrons. The run script also calls the bare Fe4 reference without
an explicit spin or UHF setting. No Fe4 spin-state scan or consistent complex spin treatment is present.

HOMO–LUMO gaps are only 0.0009–
0.0328 eV, confirming a near-degenerate electronic problem for which
a single closed-shell solution is not an adequate physical validation.

### 6. Strong fragment charge transfer dominates the energy scale

The four Fe atoms carry a summed positive xTB charge of
+1.185 to +1.624 e.
Neutral molecular fragments consequently carry approximately
-1.553 to -1.187 e.

Across the 20 selected compound-state results, Eint is strongly associated with Fe4 charge separation
(Spearman rho = -0.866)
and gradient norm
(rho = -0.824).
This does not prove that all charge transfer is artificial, but it shows that the reported ranking is
tightly coupled to an unaudited closed-shell, nonstationary fragment-polarization response.

### 7. Two-translation sensitivity is limited but not a physical robustness test

The absolute centroid/hetero-anchor energy spread is
0.002–
0.336 eV, median
0.078 eV.

Direction success:

- reported best of two translations: 6/7 in each state
- centroid only: 6/7 in each state
- hetero-anchor only: 6/7 neutral and 5/7 protonated

This corrects the preliminary audit note that mistakenly stated 3/7. The correct archived rate is 6/7
per state. That correction does not rescue physical validity, because the tested alternatives do not
sample molecular rotation, height, surface site, relaxation or spin.

### 8. MC02

MC02 remains inverted under centroid-only, hetero-anchor-only and best-of-two translation policies in
both molecular states. However, this is not independent surface validation. The result is obtained from
the same arbitrary fixed-geometry, closed-shell contact-energy construction and cannot support a
mechanistic Fe-coordination or adsorption claim.

## Required manuscript action

1. Remove all Fe4 interaction energies, direction rates and “adsorption-aware” validation language.
2. Remove Fe4 from the abstract, workflow claims, results, Figure 5, conclusion and SI evidence maps.
3. Do not describe MC02 as supported by an Fe-cluster surface or coordination calculation.
4. Preserve the files in the reproducibility archive with an explicit invalidation note.
5. Retain the molecular descriptor-family audit, experimental evidence tiers and selected r2SCAN-3c
   molecular sentinel, subject to their own calibrated claims.

## Recalculation decision

A defensible replacement would require standardized molecular rotations, multiple adsorption sites and
heights, constrained relaxation or optimization, explicit Fe4/complex spin-state exploration, identical
reference states and charge-transfer QC. Preferably, it would use a periodic surface.

That is a separate computational study and is not required to rescue the current methodological paper.
