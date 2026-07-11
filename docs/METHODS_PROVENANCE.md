# Methods and provenance

The repository exposes the frozen curated source tables and derived audit outputs used in the manuscript, together with the Holm multiplicity-control script, figure-generation scripts, figure source tables, manifests, quality-control records and checksums.

The release validation script checks all manuscript-facing counts, direction-call rates, MC02 descriptor outcomes, finite-cluster proxy outcomes, r2SCAN-3c sentinel values, permutation-null endpoints, the machine-readable permutation summary and final figure assets.

The validation and figure scripts do not rerun the underlying GFN2-xTB, Fe-cluster or ORCA calculations. Third-party executables and copyrighted source PDFs are not redistributed. Computational settings and method citations are documented in the manuscript and Supplementary Information.


Permutation-null release note: `source_data/permutation_null/permutation_null_summary_v03.csv` transcribes the locked endpoint values. The full 20,000-row distribution and original calculation scratch environment are not redistributed.
