from pathlib import Path
import hashlib
import zipfile

PROJECT_ROOT = Path(__file__).resolve().parents[2]
OUTPUT_ROOT = PROJECT_ROOT / "figures" / "output_final" / "tiff"
TARGET = PROJECT_ROOT / "figures" / "submission_tiff" / "CLR_JML_submission_figures_v13_tiff.zip"
STEMS = [
    "Graphical_Abstract_final_v13",
    "Figure1_chemical_context_final_v13",
    "Figure2_workflow_final_v13",
    "Figure3_cliff_control_final_v13",
    "Figure4_series_landscape_final_v13",
    "Figure5_mc02_convergent_node_final_v13",
    "FigureS1_structure_atlas_final_v13",
]


def main() -> None:
    files = [OUTPUT_ROOT / f"{stem}_600dpi.tiff" for stem in STEMS]
    missing = [str(path.relative_to(PROJECT_ROOT)) for path in files if not path.is_file()]
    if missing:
        raise FileNotFoundError(
            "Generate the raw TIFF files first with make_all_figures.py. Missing:\n"
            + "\n".join(missing)
        )

    TARGET.parent.mkdir(parents=True, exist_ok=True)
    checksums = [f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.name}" for path in files]
    print("Packaging the TIFF submission bundle; this may take several minutes.", flush=True)
    with zipfile.ZipFile(TARGET, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=1) as archive:
        for path in files:
            print(f"Adding {path.name}...", flush=True)
            archive.write(path, arcname=path.name)
        archive.writestr("SHA256_TIFF_FILES.txt", "\n".join(checksums) + "\n")
    print(f"Created: {TARGET.relative_to(PROJECT_ROOT)}", flush=True)


if __name__ == "__main__":
    main()
