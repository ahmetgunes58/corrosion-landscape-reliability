# Source extraction and decision notes

The audit used the source-reported endpoint tables and methods sections of the seven cited publications. Copyrighted source PDFs are not redistributed.

Endpoint selection represented the value already frozen in the v1.0.1 pair registry. The audit did not change endpoints to improve concordance.

Formal uncertainty classification rules:

- `RESOLVED_95`: the propagated approximate 95% interval for the Dutta pair difference excluded zero.
- `UNRESOLVED_95`: the propagated interval included zero.
- `NOT_ASSESSABLE`: the source did not report SD, SE, CI or replicate-level data for the selected endpoint.

The Dutta calculation uses the reported Rp mean ± SD, n=3, the common blank Rp uncertainty and first-order delta-method propagation. The t critical value is based on df=2 and is intentionally conservative.

Minimum-ΔIE filters are not uncertainty estimates. They are claim-sensitivity analyses showing whether conclusions depend on pairs separated by very small source-reported response differences.
