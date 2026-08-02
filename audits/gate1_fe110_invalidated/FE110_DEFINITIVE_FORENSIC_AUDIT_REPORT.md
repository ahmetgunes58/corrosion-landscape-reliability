# Definitive forensic audit of the finite Fe(110)-like sentinel

## Scope and integrity

- Source archive: `14_FE110_SENTINEL.rar`
- SHA-256: `43a3e8e00ff8ba8703370aebb10018af5dd016d6fef028e1599adcb0c72b2164`
- Archive entries: 415
- Final robust run report: 20/21 jobs PASS-like, including the bare Fe40 cluster; the failed job is `FE110_DUT_2NPBI_hetero_anchor`.
- Reported interaction energies were independently recalculated from the archived total energies and reproduce the CSV values. The problem is not a transcription error or a simple eV/kJ mol-1 label swap.

## Protocol identified from the archived outputs

The final calculations are single-point GFN2-xTB jobs, typically:

`xtb input.xyz --gfn 2 --iterations 1000 --etemp 5000 --acc 2.0`

No geometry optimization, solvent model, surface constraints, or periodic boundary condition is present. The Fe40 cluster and all successful complexes were treated with zero unpaired electrons. The nonconvergent DUT_2NPBI hetero-anchor job was additionally attempted at 10,000 K electronic temperature.

## Fatal findings

### 1. Hetero-anchor geometry construction creates atom overlaps

Eight of ten hetero-anchor inputs have a minimum Fe-molecule distance below 1.5 Å. Five place part of the inhibitor below the top Fe plane. Examples:

- DUT_2NPBI: 0.188 Å; 15 contacts below 1.5 Å; 38 below 2.0 Å; SCC fails.
- L2: 0.967 Å; 7 contacts below 1.5 Å; 27 below 2.0 Å.
- L3: 0.772 Å; 8 contacts below 1.5 Å; 24 below 2.0 Å.
- L7: 0.892 Å; 9 contacts below 1.5 Å; 17 below 2.0 Å.
- PRA_MATD: 0.711 Å; 6 contacts below 1.5 Å; 12 below 2.0 Å.

Six of the eight reported “best” hetero-anchor structures contain a sub-1.5 Å overlap.

### 2. The archived jobs are not stationary adsorption structures

The bare Fe40 cluster has a gradient norm of 1.139 Eh/a0. Centroid complexes are approximately 1.23-1.47 Eh/a0, while overlapped hetero-anchor structures reach 3.33-20.09 Eh/a0. These are arbitrary high-gradient single-point geometries, not optimized or even locally stationary adsorption structures.

### 3. Catastrophic charge-transfer artefact

The archived xTB atomic charges assign neutral inhibitors charges of approximately -4.18 to -6.77 e even in non-overlapping centroid configurations. Overlapped hetero-anchor configurations reach -10.57 to -14.68 e. This is not physically credible inhibitor-to-iron adsorption charge transfer and directly explains the extreme negative interaction energies.

### 4. Orientation selection is dominated by the artefact

For individual compounds, hetero-minus-centroid interaction-energy shifts range from +61.64 to -143.46 eV. Four of the six sentinel-pair direction calls change when centroid-only and hetero-anchor-only results are compared (MC04, MC05, MC07 and MC12). The reported 4/6 correct rate becomes 2/6 under centroid-only scoring.

### 5. MC02 is not supported by this layer

For the reported selected orientations:

- L3: min Fe-molecule distance 0.772 Å; 8 contacts below 1.5 Å; molecular charge -13.695 e; gradient 7.608 Eh/a0; Eint -117.482 eV.
- L6: min distance 1.466 Å; 1 contact below 1.5 Å; molecular charge -9.617 e; gradient 1.934 Eh/a0; Eint -118.004 eV.

The reported L3/L6 difference is only 0.522 eV, whereas changing orientation shifts L3 by 79.02 eV and L6 by 69.67 eV. Therefore the MC02 direction is not a meaningful surface-model result.

## Gate decision

**GATE 1: FAIL — REMOVE THE Fe(110)-LIKE SENTINEL FROM THE MANUSCRIPT AND SUPPORTING INFORMATION.**

The layer cannot be repaired by relabelling units or rerunning the same inputs. Retaining it would require a new protocol: non-overlapping standardized geometries, identical reference calculations for cluster/molecule/complex, realistic spin treatment, constrained relaxation or optimization, charge-transfer and geometry QC, and preferably a periodic surface method. That is a separate computational study.

The Fe4 layer is not adjudicated by this audit and must be evaluated separately.
