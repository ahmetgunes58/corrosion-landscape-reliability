
from pathlib import Path
import json, hashlib, csv, datetime, base64, html

PROJECT_ROOT = Path(__file__).resolve().parents[2]
SOURCE_DIR = PROJECT_ROOT / "source_data"
FIGURE_DIR = PROJECT_ROOT / "figures"
OUT_FINAL = FIGURE_DIR / "output_final"
PROVENANCE_DIR = FIGURE_DIR / "provenance"
STYLE_DIR = FIGURE_DIR / "style"
FONT_FAMILY = "DejaVu Sans"
DPI_FINAL = 600
FIGURE_RELEASE = "v13"
COLORS = json.loads((STYLE_DIR / "color_palette_v01.json").read_text(encoding="utf-8"))

def ensure_dirs():
    for folder in ["svg", "pdf", "png", "tiff"]:
        (OUT_FINAL / folder).mkdir(parents=True, exist_ok=True)
    PROVENANCE_DIR.mkdir(parents=True, exist_ok=True)

def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()

def rel(path: Path) -> str:
    try:
        return str(path.relative_to(PROJECT_ROOT)).replace("\\", "/")
    except Exception:
        return str(path)

def append_manifest(row):
    ensure_dirs()
    path = PROVENANCE_DIR / "figure_generation_manifest_v13.csv"
    fields = ["figure_id", "figure_title", "location", "source_data_files", "derived_inputs",
              "script", "output_files", "sha256", "generation_datetime", "qc_status", "claim_guardrail"]
    exists = path.exists()
    with path.open("a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        if not exists:
            w.writeheader()
        w.writerow({k: row.get(k, "") for k in fields})

def write_checksum_lines(outputs):
    ensure_dirs()
    with (PROVENANCE_DIR / "figure_sha256_checksums_v13.txt").open("a", encoding="utf-8") as f:
        for out in outputs:
            f.write(sha256_file(out) + "  " + rel(out) + "\n")

def svg_to_outputs(svg_text, stem):
    import cairosvg
    from PIL import Image
    ensure_dirs()
    svg = OUT_FINAL / "svg" / f"{stem}.svg"
    pdf = OUT_FINAL / "pdf" / f"{stem}.pdf"
    png = OUT_FINAL / "png" / f"{stem}_600dpi.png"
    tif = OUT_FINAL / "tiff" / f"{stem}_600dpi.tiff"
    svg.write_text(svg_text, encoding="utf-8")
    cairosvg.svg2pdf(bytestring=svg_text.encode("utf-8"), write_to=str(pdf))
    cairosvg.svg2png(bytestring=svg_text.encode("utf-8"), write_to=str(png), dpi=DPI_FINAL)
    im = Image.open(png)
    im.save(tif, dpi=(DPI_FINAL, DPI_FINAL))
    return [svg, pdf, png, tif]

def esc(s):
    return html.escape(str(s))

def text(x, y, s, size=28, weight="normal", fill=None, anchor="start"):
    return f'<text x="{x}" y="{y}" font-family="{FONT_FAMILY}" font-size="{size}" font-weight="{weight}" fill="{fill or COLORS["dark_text"]}" text-anchor="{anchor}">{esc(s)}</text>'

def rect(x, y, w, h, fill=None, stroke=None, sw=2, rx=10):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill or COLORS["white"]}" stroke="{stroke or COLORS["panel_border"]}" stroke-width="{sw}"/>'

def line(x1, y1, x2, y2, stroke=None, sw=3, dash=""):
    dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke or COLORS["dark_text"]}" stroke-width="{sw}"{dash_attr}/>'

def arrow_marker():
    return f'<defs><marker id="arrow" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto" markerUnits="strokeWidth"><path d="M0,0 L0,6 L9,3 z" fill="{COLORS["dark_text"]}" /></marker></defs>'

def arrow(x1, y1, x2, y2, stroke=None, sw=3):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke or COLORS["dark_text"]}" stroke-width="{sw}" marker-end="url(#arrow)"/>'

def badge(x, y, label, fill, stroke=None, size=22, pad=10):
    w = max(90, len(str(label)) * size * 0.55 + pad * 2)
    h = size + pad * 1.8
    return rect(x, y, w, h, fill, stroke or fill, 1.5, 8) + text(x+w/2, y+h*0.67, label, size, "bold", COLORS["dark_text"], "middle")

def svg_image_embed(svg_text, x, y, w, h):
    b64 = base64.b64encode(svg_text.encode("utf-8")).decode("ascii")
    return f'<image x="{x}" y="{y}" width="{w}" height="{h}" href="data:image/svg+xml;base64,{b64}" preserveAspectRatio="xMidYMid meet"/>'

def svg_canvas(width, height, body, title="CLR figure"):
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{esc(title)}">\n{arrow_marker()}\n<rect width="100%" height="100%" fill="white"/>\n{body}\n</svg>'
