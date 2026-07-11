# Figure-script standardization — v13

The user-corrected visual layouts were promoted to canonical repository scripts as follows:

| Corrected working script | Canonical repository script | Canonical output stem |
|---|---|---|
| `make_graphical_abstract_mol150_v13.py` | `figures/scripts/make_graphical_abstract.py` | `Graphical_Abstract_final_v13` |
| `make_fig1_chemical_context_mol160_v12.py` | `figures/scripts/make_fig1_chemical_context.py` | `Figure1_chemical_context_final_v13` |
| `make_fig2_workflow.py` | `figures/scripts/make_fig2_workflow.py` | `Figure2_workflow_final_v13` |
| `make_fig3_cliff_control.py` | `figures/scripts/make_fig3_cliff_control.py` | `Figure3_cliff_control_final_v13` |
| `make_fig4_series_landscape.py` | `figures/scripts/make_fig4_series_landscape.py` | `Figure4_series_landscape_final_v13` |
| `make_fig5_mc02_node_mol165_v13.py` | `figures/scripts/make_fig5_mc02_node.py` | `Figure5_mc02_convergent_node_final_v13` |
| `make_figS1_structure_atlas_A4portrait_odew45_v13.py` | `figures/scripts/make_figS1_structure_atlas.py` | `FigureS1_structure_atlas_final_v13` |

All variant `output_working/...` targets and script-local manifest/checksum writers were removed. Every canonical script now uses the shared style layer and writes to:

```text
figures/output_final/svg/
figures/output_final/pdf/
figures/output_final/png/
figures/output_final/tiff/
```

`make_all_figures.py` cleans stale generated assets, runs all seven scripts, validates the 28 expected local outputs, rebuilds the compressed TIFF submission bundle, regenerates Table S22 provenance and updates the figure-set contact sheet.
