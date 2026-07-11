from pathlib import Path
import sys, datetime as dt
import numpy as np, pandas as pd, matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))
from figures.style.clr_figure_style import SOURCE_DIR, OUT_FINAL, COLORS, FONT_FAMILY, append_manifest, write_checksum_lines, rel, ensure_dirs, sha256_file

SCRIPT = PROJECT_ROOT / "figures/scripts/make_fig4_series_landscape.py"
BY_SERIES = SOURCE_DIR / "descriptor_audit/descriptor_direction_audit_by_series_v03.csv"
PAIR = SOURCE_DIR / "active_registry/pair_registry_v03.csv"
MATRIX = SOURCE_DIR / "descriptor_audit/descriptor_direction_audit_matrix_main_cliffs_v03.csv"
MASTER = SOURCE_DIR / "master_evidence/master_evidence_table_v03c.csv"
STEM = "Figure4_series_landscape_final_v13"

DESC_ORDER = ["E_HOMO_eV","E_LUMO_eV","homo_lumo_gap_eV","dipole_D","hardness_eta_eV","softness_S_eV_inv","electronegativity_chi_eV","electrophilicity_omega_eV","deltaN_PhiFe4p82"]
DESC_LABELS = {"E_HOMO_eV":"HOMO","E_LUMO_eV":"LUMO","homo_lumo_gap_eV":"Gap","dipole_D":"Dipole","hardness_eta_eV":"η","softness_S_eV_inv":"S","electronegativity_chi_eV":"χ","electrophilicity_omega_eV":"ω","deltaN_PhiFe4p82":"ΔN"}
SERIES_ORDER=["S_UPAD","S_DUTTA","S_OKEY","S_GOPI","S_PRAJILA"]
SERIES_LONG={"S_UPAD":"Upadhyay","S_DUTTA":"Dutta","S_OKEY":"Okey","S_GOPI":"Gopi","S_PRAJILA":"Prajila"}

def save_outputs(fig, stem):
    ensure_dirs(); outs=[]
    for ext in ["pdf","svg"]:
        p=OUT_FINAL/ext/f"{stem}.{ext}"; fig.savefig(p,bbox_inches="tight",transparent=False); outs.append(p)
    p=OUT_FINAL/"png"/f"{stem}_600dpi.png"; fig.savefig(p,dpi=600,bbox_inches="tight",transparent=False); outs.append(p)
    from PIL import Image
    t=OUT_FINAL/"tiff"/f"{stem}_600dpi.tiff"; Image.open(p).save(t,dpi=(600,600)); outs.append(t)
    return outs

def heat_for_state(df,state,pair_counts):
    d=df[(df.descriptor_state==state)&df.series_id.isin(SERIES_ORDER)&df.descriptor.isin(DESC_ORDER)].copy()
    p=d.pivot(index="descriptor",columns="series_id",values="OK_rate").reindex(DESC_ORDER)[SERIES_ORDER]
    p.columns=[f"{SERIES_LONG[c]}\n(n={pair_counts[c]})" for c in p.columns]
    return p

def draw_heatmap(ax,data,title,show_y=True):
    cmap=LinearSegmentedColormap.from_list("clr_rel", [COLORS["inverted"], "#F2F2F2", COLORS["ok"]])
    norm=TwoSlopeNorm(vmin=0.0,vcenter=0.5,vmax=1.0)
    mat=data.to_numpy(dtype=float); im=ax.imshow(mat,cmap=cmap,norm=norm,aspect="auto")
    ax.set_xticks(np.arange(data.shape[1])); ax.set_xticklabels(data.columns, rotation=35, ha="right", fontsize=10.8)
    ax.set_yticks(np.arange(data.shape[0]))
    if show_y: ax.set_yticklabels([DESC_LABELS.get(x,x) for x in data.index], fontsize=11.7)
    else: ax.set_yticklabels([])
    ax.tick_params(length=0)
    ax.set_title(title, loc="left", fontsize=12.9, fontweight="bold", pad=10)
    for i in range(data.shape[0]):
        for j in range(data.shape[1]):
            v=mat[i,j]; tc="white" if (v<0.22 or v>0.78) else COLORS["dark_text"]
            ax.text(j,i,f"{v:.2f}",ha="center",va="center",fontsize=9.3,color=tc)
    ax.set_xticks(np.arange(-.5,data.shape[1],1), minor=True); ax.set_yticks(np.arange(-.5,data.shape[0],1), minor=True)
    ax.grid(which="minor", color="white", linestyle="-", linewidth=1.4)
    ax.axhline(2.5,color="#222222",linewidth=.9); ax.axhline(7.5,color="#222222",linewidth=.9)
    for sp in ax.spines.values(): sp.set_visible(False)
    return im

def main():
    plt.rcParams.update({"font.family":FONT_FAMILY,"axes.labelcolor":COLORS["dark_text"],"xtick.color":COLORS["dark_text"],"ytick.color":COLORS["dark_text"],"text.color":COLORS["dark_text"],"axes.edgecolor":COLORS["panel_border"],"figure.facecolor":"white","savefig.facecolor":"white"})
    df=pd.read_csv(BY_SERIES); pair=pd.read_csv(PAIR)
    pair_counts=pair.groupby("series_id").size().to_dict()
    neutral=heat_for_state(df,"neutral",pair_counts); protonated=heat_for_state(df,"protonated_lowest",pair_counts)

    fig=plt.figure(figsize=(18.7,7.05), constrained_layout=False)
    gs=fig.add_gridspec(1,3,width_ratios=[1.52,1.52,1.02], wspace=.26)
    axA,axB,axC=fig.add_subplot(gs[0,0]),fig.add_subplot(gs[0,1]),fig.add_subplot(gs[0,2])
    im=draw_heatmap(axA,neutral,"Neutral state",True); axA.text(-.16,1.08,"A",transform=axA.transAxes,fontsize=16,fontweight="bold")
    draw_heatmap(axB,protonated,"Protonated state",False); axB.text(-.16,1.08,"B",transform=axB.transAxes,fontsize=16,fontweight="bold")
    cbar=fig.colorbar(im, ax=[axA,axB], fraction=.028, pad=.025); cbar.set_label("Direction-call OK-rate",fontsize=9.4); cbar.set_ticks([0,.5,1]); cbar.ax.tick_params(labelsize=8.5)

    axC.axis("off"); axC.text(0.0,1.03,"C",transform=axC.transAxes,fontsize=16,fontweight="bold")
    axC.text(.08,.98,"MC02 pair-level inset",fontsize=12.6,fontweight="bold",va="top")
    def tbox(y, txt, face, edge, size=10.2, bold=False):
        axC.text(.50,y,txt,fontsize=size,fontweight="bold" if bold else "normal",va="top",ha="center",multialignment="center",bbox=dict(boxstyle="round,pad=0.40",facecolor=face,edgecolor=edge,linewidth=1.2))
    tbox(.86,"Inside Upadhyay\nL3 / L6  p-OH / p-NO₂","#F9F9F9",COLORS["panel_border"],10.3)
    tbox(.67,"Neutral: 3/9 OK\nProtonated: 3/9 OK",COLORS["soft_teal"],COLORS["ok"],10.4)
    tbox(.48,"Correct → L3\nHOMO, χ, ΔN",COLORS["soft_teal"],COLORS["ok"],10.4)
    tbox(.29,"Inverted → L6\nGap, LUMO, dipole, η, S, ω",COLORS["soft_red"],COLORS["inverted"],10.2)
    tbox(.12,"Pair-level anchor;\nnot the Upadhyay series average",COLORS["soft_amber"],"#B99B2E",10.2,True)
    foot = ("Series roles: Upadhyay = anchor series; Dutta = cross-scaffold nitro control; "
            "Okey = support/control; Gopi = support context*; Prajila = descriptor-success control."
            "Single-pair support series are reported in the Supplementary Information.")
    fig.text(.084,.004,foot,fontsize=8.8,color="#444444",ha="left")

    outs=save_outputs(fig, STEM); plt.close(fig)
    write_checksum_lines(outs)
    append_manifest({
        "figure_id":"Figure 4",
        "figure_title":"Descriptor reliability is series- and descriptor-class-dependent",
        "location":"Main text",
        "source_data_files":"; ".join([rel(BY_SERIES),rel(PAIR),rel(MATRIX),rel(MASTER)]),
        "derived_inputs":"multi-pair series heatmaps; MC02 inset from descriptor split",
        "script":rel(SCRIPT),
        "output_files":"; ".join(rel(o) for o in outs),
        "sha256":"; ".join(sha256_file(o) for o in outs),
        "generation_datetime":dt.datetime.now().isoformat(timespec="seconds"),
        "qc_status":"FINAL_QC_PASS_V13",
        "claim_guardrail":"no global descriptor/scaffold ranking; MC02 is pair-level, not series average"
    })

if __name__ == "__main__":
    main()
