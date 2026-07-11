from pathlib import Path
import csv
import subprocess
import sys

from PIL import Image, ImageDraw

PROJECT_ROOT = Path(__file__).resolve().parents[2]
OUTPUT_ROOT = PROJECT_ROOT / "figures" / "output_final"
PROVENANCE_ROOT = PROJECT_ROOT / "figures" / "provenance"

SCRIPTS = [
    "make_graphical_abstract.py",
    "make_fig1_chemical_context.py",
    "make_fig2_workflow.py",
    "make_fig3_cliff_control.py",
    "make_fig4_series_landscape.py",
    "make_fig5_mc02_node.py",
    "make_figS1_structure_atlas.py",
]
EXPECTED_STEMS = [
    "Graphical_Abstract_final_v13",
    "Figure1_chemical_context_final_v13",
    "Figure2_workflow_final_v13",
    "Figure3_cliff_control_final_v13",
    "Figure4_series_landscape_final_v13",
    "Figure5_mc02_convergent_node_final_v13",
    "FigureS1_structure_atlas_final_v13",
]


def clean_generated_files() -> None:
    patterns = {
        "svg": "*.svg",
        "pdf": "*.pdf",
        "png": "*.png",
        "tiff": "*.tiff",
    }
    for folder, pattern in patterns.items():
        directory = OUTPUT_ROOT / folder
        directory.mkdir(parents=True, exist_ok=True)
        for path in directory.glob(pattern):
            path.unlink()

    PROVENANCE_ROOT.mkdir(parents=True, exist_ok=True)
    for name in [
        "figure_generation_manifest_v13.csv",
        "figure_sha256_checksums_v13.txt",
        "Table_S22_figure_generation_provenance_v13.csv",
        "CLR_figure_set_contact_sheet_v13.png",
    ]:
        path = PROVENANCE_ROOT / name
        if path.exists():
            path.unlink()


def validate_outputs() -> None:
    missing = []
    for stem in EXPECTED_STEMS:
        expected = [
            OUTPUT_ROOT / "svg" / f"{stem}.svg",
            OUTPUT_ROOT / "pdf" / f"{stem}.pdf",
            OUTPUT_ROOT / "png" / f"{stem}_600dpi.png",
            OUTPUT_ROOT / "tiff" / f"{stem}_600dpi.tiff",
        ]
        missing.extend(str(path.relative_to(PROJECT_ROOT)) for path in expected if not path.exists())
    if missing:
        raise RuntimeError("Missing expected figure outputs:\n" + "\n".join(missing))


def generate_table_s22() -> None:
    manifest = PROVENANCE_ROOT / "figure_generation_manifest_v13.csv"
    with manifest.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    fields = [
        "figure_id",
        "figure_title",
        "location",
        "source_data_files",
        "script",
        "output_files",
        "generation_datetime",
        "qc_status",
        "claim_guardrail",
    ]
    target = PROVENANCE_ROOT / "Table_S22_figure_generation_provenance_v13.csv"
    with target.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({key: row.get(key, "") for key in fields})


def generate_contact_sheet() -> None:
    filenames = [f"{stem}_600dpi.png" for stem in EXPECTED_STEMS]
    thumbnails = []
    for filename in filenames:
        image = Image.open(OUTPUT_ROOT / "png" / filename).convert("RGB")
        image.thumbnail((1100, 650))
        canvas = Image.new("RGB", (1150, 720), "white")
        canvas.paste(image, ((1150 - image.width) // 2, 45))
        ImageDraw.Draw(canvas).text((20, 15), filename, fill="black")
        thumbnails.append(canvas)

    columns = 2
    rows = (len(thumbnails) + columns - 1) // columns
    sheet = Image.new("RGB", (columns * 1150, rows * 720), (235, 235, 235))
    for index, image in enumerate(thumbnails):
        sheet.paste(image, ((index % columns) * 1150, (index // columns) * 720))
    sheet.save(PROVENANCE_ROOT / "CLR_figure_set_contact_sheet_v13.png")


def main() -> None:
    clean_generated_files()
    script_dir = PROJECT_ROOT / "figures" / "scripts"
    for script in SCRIPTS:
        print(f"Running {script}...", flush=True)
        result = subprocess.run([sys.executable, str(script_dir / script)], cwd=PROJECT_ROOT)
        if result.returncode != 0:
            raise RuntimeError(f"Failed: {script}")

    validate_outputs()
    generate_table_s22()
    generate_contact_sheet()
    print("All v13 figures generated successfully in figures/output_final/{svg,pdf,png,tiff}.")


if __name__ == "__main__":
    main()
