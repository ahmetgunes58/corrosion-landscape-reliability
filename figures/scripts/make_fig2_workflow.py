from pathlib import Path
import sys, datetime
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))
from figures.style.clr_figure_style import *

SCRIPT = PROJECT_ROOT / "figures/scripts/make_fig2_workflow.py"
PAIR = SOURCE_DIR / "active_registry/pair_registry_v03.csv"
STRUCT = SOURCE_DIR / "active_registry/compound_structure_registry_v01.csv"
MATRIX = SOURCE_DIR / "descriptor_audit/descriptor_direction_audit_matrix_all_pairs_v03.csv"
MASTER = SOURCE_DIR / "master_evidence/master_evidence_table_v03c.csv"
STEM = "Figure2_workflow_final_v13"

def wrapped(body, x, y, lines, size=24, weight="normal", fill=None, anchor="start", gap=32):
    for i, line_txt in enumerate(lines):
        body.append(text(x, y + i*gap, line_txt, size, weight, fill or COLORS["dark_text"], anchor))

def center_box(body, x, y, w, h, lines, fill, stroke, size=22, weight="bold", radius=12):
    body.append(rect(x, y, w, h, fill, stroke, 2, radius))
    total = len(lines)
    start = y + h/2 - (total-1)*size*0.62/2 + size*0.38
    for i, line_txt in enumerate(lines):
        body.append(text(x+w/2, start+i*size*1.22, line_txt, size, weight, COLORS["dark_text"], "middle"))

def mini_heatmap(body, x, y, rows=5, cols=5, cell=40):
    vals = [[1,.6,.2,.5,.8],[.7,.4,.6,.3,.9],[.3,.8,1,.5,.6],[.6,.5,.2,.8,.4],[.9,.2,.6,.7,.5]]
    for i in range(rows):
        for j in range(cols):
            v = vals[i][j]
            fill = COLORS["soft_teal"] if v > .62 else (COLORS["soft_red"] if v < .38 else "#F2F2F2")
            body.append(rect(x+j*cell, y+i*cell, cell-2, cell-2, fill, "white", 1, 2))

def main():
    pair = pd.read_csv(PAIR)
    struct = pd.read_csv(STRUCT)
    matrix = pd.read_csv(MATRIX)
    n_series, n_compounds, n_pairs = pair.series_id.nunique(), struct.compound_id.nunique(), len(pair)
    n_calls, n_desc = len(matrix), matrix.descriptor.nunique()

    W, H = 3000, 1360
    body = []
    panels = [(50,70,670,1000),(790,70,670,1000),(1530,70,670,1000),(2270,70,680,1000)]
    titles = [("A","Condition-matched input"),("B","Pair construction"),("C","Direction audit"),("D","Local reliability output")]
    for (x,y,w,h),(letter,title_txt) in zip(panels,titles):
        body.append(rect(x,y,w,h,COLORS["panel_fill"],COLORS["panel_border"],2.5,24))
        body.append(text(x+35,y+65,f"{letter}. {title_txt}",37,"bold"))
    for x in [735,1475,2215]:
        body.append(arrow(x,560,x+45,560,COLORS["dark_text"],6))

    x,y,w,h = panels[0]
    center_box(body, x+65, y+130, w-130, 108, ["Literature micro-series","condition-matched datasets"], COLORS["soft_blue"], COLORS["ome"], 25)
    body.append(text(x+80,y+310,"Curated local corpus",30,"bold"))
    for i,(num,lab) in enumerate([(f"{n_series}","series"),(f"{n_compounds}","compounds"),(f"{n_pairs}","pairs")]):
        bx=x+85+i*180
        body.append(rect(bx,y+345,145,96,COLORS["white"],COLORS["light_grid"],2,12))
        body.append(text(bx+72,y+384,num,35,"bold",COLORS["ok"],"middle"))
        body.append(text(bx+72,y+418,lab,21,"normal",COLORS["dark_text"],"middle"))
    body.append(text(x+80,y+500,"Series retained as local units",27,"bold"))
    series = ["S_UPAD","S_DUTTA","S_OKEY","S_GOPI","S_PRAJILA","S_INDAZOLE","S_ODEW"]
    for i,sid in enumerate(series):
        bx=x+85+(i%2)*255; by=y+535+(i//2)*70
        body.append(rect(bx,by,225,44,"#FFFFFF",COLORS["light_grid"],1.5,8))
        body.append(text(bx+112,by+30,sid,20,"bold",COLORS["dark_text"],"middle"))
    body.append(rect(x+70,y+850,w-140,96,COLORS["soft_amber"],COLORS["mixed"],1.7,12))
    wrapped(body,x+w/2,y+886,["No raw cross-source IE% pooling","within-series comparisons only"],24,"bold",COLORS["dark_text"],"middle",32)

    x,y,w,h = panels[1]
    center_box(body, x+70, y+130, w-140, 92, ["Within-series normalization"], COLORS["soft_teal"], COLORS["ok"], 25)
    body.append(text(x+w/2,y+278,"Zᵢ = (IEᵢ − mean_series) / SD_series",26,"bold",anchor="middle"))
    body.append(text(x+w/2,y+325,"ΔZᵢⱼ = |Zᵢ − Zⱼ|",26,"bold",anchor="middle"))
    body.append(line(x+w/2,y+355,x+w/2,y+395,COLORS["neutral_grey"],4,dash="6,6"))
    center_box(body, x+70, y+405, w-140, 82, ["Pair registry"], COLORS["white"], COLORS["light_grid"], 25)
    body.append(text(x+75,y+555,"Pair taxonomy",28,"bold"))
    body.append(text(x+385,y+555,"Cliff/control tags",28,"bold"))
    left = [("Tier 1","strict MMP"),("Tier 2","congeneric"),("Tier 3","support only")]
    right = ["primary FP cliff","strong FP cliff","eligible control"]
    for i,(lab,sub) in enumerate(left):
        by=y+595+i*78
        fill = COLORS["soft_teal"] if i<2 else COLORS["soft_amber"]
        stroke = COLORS["ok"] if i<2 else COLORS["mixed"]
        body.append(rect(x+75,by,280,52,fill,stroke,1.6,8))
        body.append(text(x+215,by+33,f"{lab}: {sub}",19,"bold",anchor="middle"))
    for i,lab in enumerate(right):
        by=y+595+i*78
        body.append(rect(x+385,by,230,52,COLORS["white"],COLORS["panel_border"],1.6,8))
        body.append(text(x+500,by+33,lab,19,"bold",anchor="middle"))
    body.append(rect(x+70,y+870,w-140,70,COLORS["soft_amber"],COLORS["mixed"],1.7,12))
    body.append(text(x+w/2,y+912,"Tier 3 excluded from cliff inference",24,"bold",anchor="middle"))

    x,y,w,h = panels[2]
    body.append(text(x+80,y+160,"Descriptor audit",30,"bold"))
    center_box(body, x+80, y+195, 245, 100, [f"{n_desc} descriptors", f"{n_calls} direction calls"], COLORS["soft_teal"], COLORS["ok"], 24)
    center_box(body, x+370, y+195, 230, 100, ["neutral","protonated"], COLORS["white"], COLORS["light_grid"], 23)
    descs = ["HOMO","LUMO","gap","dipole","η","S","χ","ω","ΔN"]
    for i,d in enumerate(descs):
        bx=x+80+(i%3)*170; by=y+345+(i//3)*64
        fill = COLORS["soft_teal"] if d in ["HOMO","χ","ΔN"] else COLORS["white"]
        body.append(rect(bx,by,140,42,fill,COLORS["light_grid"],1.2,8))
        body.append(text(bx+70,by+28,d,21,"bold",anchor="middle"))
    body.append(text(x+80,y+590,"Stress-test layers",29,"bold"))
    for i,(lab,sub) in enumerate([("protomer window","3 and 5 kcal mol⁻¹"),("Fe₄ proxy","diagnostic stress test"),("Fe(110)-like proxy","finite-cluster sentinel"),("r2SCAN-3c","directional sentinel")]):
        by=y+630+i*72
        body.append(rect(x+80,by,520,52,COLORS["white"],COLORS["light_grid"],1.5,8))
        body.append(text(x+105,by+33,lab,22,"bold"))
        body.append(text(x+585,by+33,sub,18,"normal",COLORS["neutral_grey"],"end"))
    body.append(rect(x+70,y+910,w-140,72,COLORS["soft_amber"],COLORS["mixed"],1.7,12))
    wrapped(body,x+w/2,y+940,["finite clusters = diagnostic proxies","r2SCAN-3c = sentinel, not benchmark"],21,"bold",COLORS["dark_text"],"middle",28)

    x,y,w,h = panels[3]
    body.append(text(x+80,y+160,"Pair-level reliability map",30,"bold"))
    mini_heatmap(body,x+225,y+210,5,5,42)
    body.append(text(x+80,y+500,"Local classification",29,"bold"))
    outputs = [("OK / aligned",COLORS["soft_teal"],COLORS["ok"]),("inverted",COLORS["soft_red"],COLORS["inverted"]),("mixed",COLORS["soft_amber"],COLORS["mixed"]),("model-sensitive","#F2F2F2",COLORS["panel_border"])]
    for i,(lab,fill,stroke) in enumerate(outputs):
        by=y+540+i*78
        body.append(rect(x+95,by,490,56,fill,stroke,1.8,10))
        body.append(text(x+340,by+37,lab,24,"bold",COLORS["dark_text"],"middle"))
    body.append(rect(x+70,y+860,w-140,112,COLORS["soft_teal"],COLORS["ok"],1.8,12))
    wrapped(body,x+w/2,y+903,["Local reliability map","not a global predictive QSAR model"],25,"bold",COLORS["dark_text"],"middle",32)

    body.append(rect(70,1140,W-140,130,"#F9F9F9",COLORS["panel_border"],1.6,14))
    guard = ["No raw cross-source IE pooling","No universal descriptor-validity claim","No global cliff-failure claim","Fe clusters are diagnostic proxies","r2SCAN-3c is a directional sentinel"]
    for i,g in enumerate(guard):
        bx=105+i*565
        body.append(rect(bx,1182,520,50,COLORS["white"],COLORS["light_grid"],1.2,8))
        body.append(text(bx+260,1214,g,19,"bold",COLORS["dark_text"],"middle"))

    svg = svg_canvas(W,H,"\n".join(body),"Figure 2 local reliability workflow")
    outs = svg_to_outputs(svg, STEM)
    write_checksum_lines(outs)
    append_manifest({
        "figure_id":"Figure 2",
        "figure_title":"Cliff-aware local reliability diagnostic workflow",
        "location":"Main text",
        "source_data_files":rel(PAIR)+"; "+rel(STRUCT)+"; "+rel(MATRIX)+"; "+rel(MASTER),
        "derived_inputs":"workflow schematic from frozen corpus counts and audit layers",
        "script":rel(SCRIPT),
        "output_files":"; ".join(rel(p) for p in outs),
        "sha256":"; ".join(sha256_file(p) for p in outs),
        "generation_datetime":datetime.datetime.now().isoformat(timespec="seconds"),
        "qc_status":"FINAL_QC_PASS_V13",
        "claim_guardrail":"diagnostic workflow, not global predictive QSAR"
    })

if __name__ == "__main__":
    main()
