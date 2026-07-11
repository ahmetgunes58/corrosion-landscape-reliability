from pathlib import Path
import sys, datetime as dt
import numpy as np, pandas as pd, matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))
from figures.style.clr_figure_style import SOURCE_DIR, OUT_FINAL, COLORS, FONT_FAMILY, append_manifest, write_checksum_lines, rel, ensure_dirs, sha256_file

SCRIPT = PROJECT_ROOT / "figures/scripts/make_fig3_cliff_control.py"
SUMMARY = SOURCE_DIR / "reliability_contrast/cliff_noncliff_reliability_summary_by_scope_state_v03.csv"
CI = SOURCE_DIR / "reliability_contrast/cliff_noncliff_pair_level_difference_CI_v03c.csv"
MATRIX = SOURCE_DIR / "descriptor_audit/descriptor_direction_audit_matrix_all_pairs_v03.csv"
STEM = "Figure3_cliff_control_final_v13"

DESC_ORDER = ["E_HOMO_eV","E_LUMO_eV","homo_lumo_gap_eV","dipole_D","hardness_eta_eV","softness_S_eV_inv","electronegativity_chi_eV","electrophilicity_omega_eV","deltaN_PhiFe4p82"]
DESC_LABELS = {"E_HOMO_eV":"HOMO","E_LUMO_eV":"LUMO","homo_lumo_gap_eV":"Gap","dipole_D":"Dipole","hardness_eta_eV":"η","softness_S_eV_inv":"S","electronegativity_chi_eV":"χ","electrophilicity_omega_eV":"ω","deltaN_PhiFe4p82":"ΔN"}
STATE_LABELS = {"neutral":"Neutral", "protonated_lowest":"Protonated"}
GROUP_LABELS = {"primary_fp_cliff":"Cliff","eligible_noncliff_control":"Control"}

def save_outputs(fig, stem):
    ensure_dirs()
    outputs = []
    for ext in ["pdf", "svg"]:
        p = OUT_FINAL / ext / f"{stem}.{ext}"
        fig.savefig(p, bbox_inches="tight", transparent=False)
        outputs.append(p)
    p = OUT_FINAL / "png" / f"{stem}_600dpi.png"
    fig.savefig(p, dpi=600, bbox_inches="tight", transparent=False)
    outputs.append(p)
    from PIL import Image
    t = OUT_FINAL / "tiff" / f"{stem}_600dpi.tiff"
    Image.open(p).save(t, dpi=(600,600))
    outputs.append(t)
    return outputs

def draw_heatmap(ax, heat):
    cmap = LinearSegmentedColormap.from_list("clr_rel", [COLORS["inverted"], "#F2F2F2", COLORS["ok"]])
    norm = TwoSlopeNorm(vmin=0.0, vcenter=0.5, vmax=1.0)
    mat = heat.to_numpy(dtype=float)
    im = ax.imshow(mat, cmap=cmap, norm=norm, aspect="auto")
    ax.set_xticks(np.arange(heat.shape[1]))
    ax.set_xticklabels(heat.columns, rotation=35, ha="right", fontsize=10.0)
    ax.set_yticks(np.arange(heat.shape[0]))
    ax.set_yticklabels([DESC_LABELS.get(x,x) for x in heat.index], fontsize=12.3)
    ax.tick_params(length=0)
    ax.set_title("Descriptor-wise OK-rate", loc="left", fontsize=13, fontweight="bold", pad=10)
    for i in range(heat.shape[0]):
        for j in range(heat.shape[1]):
            v = mat[i,j]
            tc = "white" if (v < 0.25 or v > 0.78) else COLORS["dark_text"]
            ax.text(j, i, f"{v:.2f}", ha="center", va="center", fontsize=9.0, color=tc)
    ax.set_xticks(np.arange(-.5, heat.shape[1], 1), minor=True)
    ax.set_yticks(np.arange(-.5, heat.shape[0], 1), minor=True)
    ax.grid(which="minor", color="white", linestyle="-", linewidth=1.45)
    for sp in ax.spines.values():
        sp.set_visible(False)
    return im

def main():
    plt.rcParams.update({"font.family": FONT_FAMILY, "axes.labelcolor": COLORS["dark_text"], "xtick.color": COLORS["dark_text"], "ytick.color": COLORS["dark_text"], "text.color": COLORS["dark_text"], "axes.edgecolor": COLORS["panel_border"], "figure.facecolor": "white", "savefig.facecolor": "white"})
    summary, ci, matrix = pd.read_csv(SUMMARY), pd.read_csv(CI), pd.read_csv(MATRIX)

    scope = "primary_fp_cliff_vs_eligible_noncliff"
    s = summary[summary.scope.eq(scope)].copy()
    c = ci[ci.scope.eq(scope)].copy()

    m = matrix[matrix.descriptor.isin(DESC_ORDER)].copy()
    m["contrast_group"] = None
    m.loc[m.fp_primary_cliff.astype(bool), "contrast_group"] = "primary_fp_cliff"
    control_mask = (~m.fp_primary_cliff.astype(bool)) & (m.cliff_eligible.astype(bool))
    m.loc[control_mask, "contrast_group"] = "eligible_noncliff_control"
    m = m[m.contrast_group.isin(["primary_fp_cliff", "eligible_noncliff_control"])]
    hm = m.groupby(["descriptor","descriptor_state","contrast_group"], as_index=False)["direction_OK_vs_IE"].mean()
    hm["col"] = hm.descriptor_state.map(STATE_LABELS) + "\n" + hm.contrast_group.map(GROUP_LABELS)
    col_order = ["Neutral\nCliff","Neutral\nControl","Protonated\nCliff","Protonated\nControl"]
    heat = hm.pivot(index="descriptor", columns="col", values="direction_OK_vs_IE").reindex(DESC_ORDER)[col_order]

    fig = plt.figure(figsize=(17.3,6.9), constrained_layout=False)
    gs = fig.add_gridspec(1,3,width_ratios=[1.00,1.76,1.22], wspace=0.34)
    axA, axB, axC = fig.add_subplot(gs[0,0]), fig.add_subplot(gs[0,1]), fig.add_subplot(gs[0,2])

    states=["neutral","protonated_lowest"]; x=np.arange(len(states)); width=.34
    cliff_vals=[]; control_vals=[]; pvals=[]; ncl=[]; nco=[]
    for st in states:
        row_cl=s[(s.group=="primary_fp_cliff")&(s.descriptor_state==st)].iloc[0]
        row_co=s[(s.group=="eligible_noncliff_control")&(s.descriptor_state==st)].iloc[0]
        cliff_vals.append(row_cl.OK_rate); control_vals.append(row_co.OK_rate); pvals.append(row_cl.fisher_p_two_sided_vs_control); ncl.append(int(row_cl.unique_pair_count)); nco.append(int(row_co.unique_pair_count))
    axA.bar(x-width/2, cliff_vals, width, label="Primary FP cliff", color=COLORS["soft_teal"], edgecolor=COLORS["ok"], linewidth=1.8)
    axA.bar(x+width/2, control_vals, width, label="Eligible control", color="#EFEFEF", edgecolor="#777777", linewidth=1.3)
    axA.axhline(.5,color="#777777",linestyle=(0,(3,3)),linewidth=1.0)
    axA.text(1.06,.506,"0.50",fontsize=8.2,color="#666666",va="bottom")
    for xi,v in zip(x-width/2, cliff_vals): axA.text(xi,v+.016,f"{v:.3f}",ha="center",va="bottom",fontsize=8.5,fontweight="bold")
    for xi,v in zip(x+width/2, control_vals): axA.text(xi,v+.016,f"{v:.3f}",ha="center",va="bottom",fontsize=8.2)
    for i,pv in enumerate(pvals): axA.text(x[i],.342,f"Fisher p={pv:.3f}\ncliff n={ncl[i]}, control n={nco[i]}",ha="center",va="top",fontsize=7.8,color="#555555")
    axA.set_xticks(x)
    axA.set_xticklabels(["Neutral", "Protonated"], fontsize=10) #
    ticklabels = axA.get_xticklabels()
    ticklabels[0].set_ha('center')
    ticklabels[1].set_ha('left')
    axA.set_ylim(.30,.75); axA.set_ylabel("Direction-call OK-rate",fontsize=10)
    axA.set_title("Aggregate contrast",loc="left",fontsize=12.5,fontweight="bold",pad=10)
    axA.legend(loc="upper center",bbox_to_anchor=(.49,1.01),frameon=False,fontsize=7.8,handlelength=1.2,ncol=2,columnspacing=.9)
    axA.grid(axis="y",color=COLORS["light_grid"],linewidth=.8); axA.spines[["top","right"]].set_visible(False); axA.text(-.20,1.07,"A",transform=axA.transAxes,fontsize=16,fontweight="bold")

    im = draw_heatmap(axB, heat); axB.text(-.16,1.07,"B",transform=axB.transAxes,fontsize=16,fontweight="bold")
    axB.axhline(2.5,color="#222222",linewidth=.9); axB.axhline(7.5,color="#222222",linewidth=.9)
    cb = fig.colorbar(im, ax=axB, fraction=.046, pad=.02); cb.set_label("OK-rate",fontsize=9.2); cb.set_ticks([0,.5,1]); cb.ax.tick_params(labelsize=8.3)

    c = c.set_index("descriptor_state").loc[["neutral","protonated_lowest","all_state"]].reset_index()
    y = np.arange(len(c))[::-1]; labels=["Neutral","Protonated","All-state pooled"]
    diffs=c["difference_target_minus_control"].to_numpy(); lows=c["bootstrap95_low_diff"].to_numpy(); highs=c["bootstrap95_high_diff"].to_numpy()
    axC.axvline(0,color="#777777",linestyle=(0,(3,3)),linewidth=1.0)
    axC.errorbar(diffs,y,xerr=[diffs-lows,highs-diffs],fmt="o",color=COLORS["ok"],ecolor="#777777",elinewidth=2,capsize=4,markersize=6.7,zorder=3)
    for yi,d,lo,hi in zip(y,diffs,lows,highs): axC.text(hi+.015,yi,f"{d:+.3f}\n[{lo:+.3f}, {hi:+.3f}]",fontsize=7.8,va="center",color="#444444")
    axC.set_yticks(y); axC.set_yticklabels(labels,fontsize=9.6); axC.tick_params(axis="y",length=0)
    axC.set_xlim(-.14,.285); axC.set_ylim(-.12,2.12)
    axC.set_xlabel("Mean OK-rate difference\ncliff − control",fontsize=10,labelpad=12)
    axC.set_title("Pair-level bootstrap intervals",loc="left",fontsize=12.5,fontweight="bold",pad=10)
    axC.grid(axis="x",color=COLORS["light_grid"],linewidth=.8); axC.spines[["top","right","left"]].set_visible(False); axC.text(-.17,1.07,"C",transform=axC.transAxes,fontsize=16,fontweight="bold")
    axC.text(.42,.12,"All intervals cross zero",transform=axC.transAxes,fontsize=10.7,fontweight="bold",color=COLORS["dark_text"],ha="center",va="center",bbox=dict(boxstyle="round,pad=0.32", facecolor=COLORS["soft_amber"], edgecolor="#B99B2E", linewidth=1.0))

    fig.text(.090,.005,"Claim guardrail: cliff status is not interpreted as a global descriptor-failure mechanism; local failures remain possible.",fontsize=9.2,color="#444444")

    outs = save_outputs(fig, STEM); plt.close(fig)
    write_checksum_lines(outs)
    append_manifest({
        "figure_id":"Figure 3",
        "figure_title":"Cliff status does not support global descriptor-failure enrichment",
        "location":"Main text",
        "source_data_files":"; ".join([rel(SUMMARY),rel(CI),rel(MATRIX)]),
        "derived_inputs":"descriptor-wise OK-rate heatmap and pair-level bootstrap forest plot",
        "script":rel(SCRIPT),
        "output_files":"; ".join(rel(o) for o in outs),
        "sha256":"; ".join(sha256_file(o) for o in outs),
        "generation_datetime":dt.datetime.now().isoformat(timespec="seconds"),
        "qc_status":"FINAL_QC_PASS_V13",
        "claim_guardrail":"no global cliff-failure enrichment; local failures remain possible"
    })

if __name__ == "__main__":
    main()
