# Aurora Parallel Evidence and Execution-Readiness Audit

**Role:** forensic repository + data readiness auditor. **Type:** read-only forensic audit. No scientific experiments executed; no models trained; no P0/P1/P2/E1 run; no metrics calculated on real data; no large datasets downloaded; no thresholds, manuscripts, or Overleaf touched; no repositories deleted, moved, or merged; no new scientific hypotheses created.

**This audit does not depend on the outcome of the separate governance-closure track** (E1 / Phase A→D / governance amendment). It stands on its own evidence.

Companion outputs:
- `p4_v2/results/aurora_artifact_inventory.csv`
- `p4_v2/results/aurora_data_access_inventory.csv`
- `p4_v2/results/aurora_execution_blockers.csv`
- `p4_v2/results/aurora_pipeline_readiness.csv`
- `p4_v2/manifests/aurora_parallel_evidence_readiness_manifest.json`

Placed under this repository's `p4_v2/` structure (consistent with the prior `P3_AURORA_PRIOR_STATE_RECONCILIATION` deliverable) because this session has push access only to `EduIntellect/pm10-forecasting-validation`; the canonical Aurora repository (`fedeg-umh-es/aurora-pm-station-corrector`) was reached read-only and was not modified. No scientific data was copied between repositories to satisfy this output requirement — only findings, inventories, and file-path references.

---

## 0. Scientific identity

**PRODUCT FAMILY:** Aurora Air Pollution. Version is **not assumed to be 0.4** anywhere in this audit. **Not conflated** with Aurora 1.5, Aurora 1.5 Ensemble, `aurora15_meteo.yaml` (confirmed empty, 0-byte scaffold stub), or generic NWP meteorology.

**Recovered scientific question (as framed for this audit):**
> Do the gridded advantages of atmospheric foundation models survive when PM10 and PM2.5 forecasts are evaluated at European monitoring stations against persistence, local models, amplitude and event diagnostics?

**Current relation to P3: COMPLEMENTARY.** Not merged with the P3 meteorological-availability question in this audit or its outputs.

---

## 1. Hard execution boundary — respected

No training, no forecasting runs, no P0/P1/P2/E1 execution, no scientific metric computation, no large downloads, no threshold changes, no manuscript/Overleaf edits, no repository deletion/move/merge, no new hypotheses. All findings below come from reading existing, already-committed files and running small, local, non-scientific checks (`git log`, `grep`, `head`, CSV header inspection, JSON/CSV syntax validation).

---

## 2. Repository forensics

10 repositories were inspected (attempted); 5 were access-blocked.

| repo | access_status | relevance |
|---|---|---|
| `fedeg-umh-es/aurora-pm-station-corrector` | AVAILABLE_LOCAL (public, read-only, full unshallowed history) | Canonical Aurora governance + infrastructure repo — primary subject of this audit |
| `EduIntellect/pm10-forecasting-validation` | AVAILABLE_LOCAL (attached, push access — this session's repo) | Real single-series PM10 aggregate rolling-origin results; **no Aurora content anywhere in its history** |
| `EduIntellect/pm10-validation-audit` | AVAILABLE_LOCAL (public, read-only) | Unrelated PRISMA/Scopus systematic-review audit pipeline; no Aurora/CAMS content |
| `fedeg-umh-es/Hstar_PM10_PM25_Madrid_Valencia` | AVAILABLE_LOCAL (public, read-only) | Real multi-station Valencia EEA PM10 station-level event/coverage results; **no Aurora/CAMS content** — an independent local-model project |
| `fedeg-umh-es/P1_PM10_Meteorology_Hstar` | AVAILABLE_LOCAL (public, read-only) | Real row-level local-model predictions for Madrid and Ireland PM10 (persistence/SARIMA/XGBoost/LSTM); **no Aurora/CAMS content** — an independent local-model project |
| `fedeg-umh-es/e2-met-validation` | **ACCESS_BLOCKED** (internal visibility) | Unknown; plausible location of `E1` given naming, per the parallel governance task's findings |
| `fedeg-umh-es/pm10-research-audits` | **ACCESS_BLOCKED** (private visibility) | Unknown; plausible location of governance/audit tracking terms |
| `fedeg-umh-es/madrid-pm10-rank-reversal` | **ACCESS_BLOCKED** (internal visibility) | Unknown |
| `fedeg-umh-es/PM10-Horizons-Diagnostic` | **ACCESS_BLOCKED** (internal visibility) | Unknown |
| `fedeg-umh-es/pm10-predictability-bound` | **ACCESS_BLOCKED** (internal visibility) | Unknown |

Blocked repos were blocked by this session's cross-owner attach policy (already holding an `eduintellect`-owned repo) combined with their non-public visibility — not by any judgment about their relevance. No repository was altered.

Full branch/commit/config/script/data/results detail per repository is in `p4_v2/results/aurora_artifact_inventory.csv`.

---

## 3. Artifact classification

Every artifact inspected was classified using the mandated 12-category taxonomy (`REAL_DATA`, `REAL_PREDICTIONS`, `REAL_RESULTS`, `PROVENANCE`, `CONFIGURATION`, `EXECUTABLE_PIPELINE`, `TEST_FIXTURE`, `SYNTHETIC_DATA`, `SPECIFICATION_ONLY`, `PLANNING_ONLY`, `LEGACY`, `UNKNOWN`). Full table: `p4_v2/results/aurora_artifact_inventory.csv` (33 rows).

**Executable code was never treated as evidence of execution.** The clearest example: `src/aurora_infer/build_cams_batch.py` and `src/extract_point/interpolation.py` in `aurora-pm-station-corrector` are real, well-structured, implemented Python modules — but neither has ever been called against a real CAMS or Aurora file. They are classified `EXECUTABLE_PIPELINE`, not `REAL_RESULTS`.

Headline finding: **`data/raw/aurora/` in the canonical Aurora repo contains only a `.gitkeep` file. Zero Aurora data of any kind exists anywhere in the accessible corpus.**

---

## 4. Product identity audit

| Field | Value |
|---|---|
| `AURORA_PRODUCT` | Aurora Air Pollution |
| `AURORA_VERSION` | **NOT_FROZEN** |

Searched for model name, release, checkpoint, version, resolution, product metadata, download metadata, API metadata, archive identifiers — across all accessible repositories. Findings:
- No package (`microsoft/aurora`, `torch`) is installed anywhere (`results/local_validation/pip-freeze.txt` lists only `pandas`, `numpy`, `pyyaml`, `pytest`).
- Every real config field (`aurora_source`, `aurora.checkpoint`) is the literal string `TBD`.
- The only concrete checkpoint string anywhere is `"microsoft/aurora-0.25-pretrained"`, and it appears solely as a synthetic fixture value inside `tests/test_time_alignment.py` (line 70) — used to test that the pipeline correctly records *whatever* checkpoint string it's given, not as a registered product decision. **This audit does not infer a version from it, per instruction.**
- No resolution, no archive identifier, no download/API metadata was found anywhere.

---

## 5. Data access audit

Full table: `p4_v2/results/aurora_data_access_inventory.csv` (7 sources).

| Source | Access status |
|---|---|
| Aurora Air Pollution model | **DOCUMENTATION_ONLY** — no package, no checkpoint, no file |
| CAMS (CDS API) | **DOCUMENTATION_ONLY** — no `cdsapi` package, no verified credential, zero download calls found in any script (grep for `cdsapi`/`requests.get`/`urlopen`/`huggingface_hub` returned nothing) |
| GVA open-data portal | **DOCUMENTATION_ONLY** — `base_url` and `file_pattern` both `TBD` |
| EEA-derived Valencia station data | **AVAILABLE_LOCAL** — real, but in a sibling non-Aurora repo (`Hstar_PM10_PM25_Madrid_Valencia`); coordinates not committed |
| Madrid local PM10 series | **AVAILABLE_LOCAL** — real, but in a sibling non-Aurora repo (`P1_PM10_Meteorology_Hstar`) |
| Ireland multi-station PM10 series | **AVAILABLE_LOCAL** — real, but in a sibling non-Aurora repo (`P1_PM10_Meteorology_Hstar`); real station names, e.g. "Birr co offlay", "Dublin Airport" |
| Current repo PM10 series | **AVAILABLE_LOCAL** — real, single anonymous series, no station identity, no PM2.5 |

No large dataset was downloaded to produce this table — only small header/metadata inspection of already-committed files.

---

## 6. PM target audit

| Pollutant | AVAILABLE | UNITS | TEMPORAL_AGGREGATION | GRIDDED | HISTORICAL_FORECASTS |
|---|---|---|---|---|---|
| PM10 | **NO** | N/A — no real Aurora output exists | N/A | intended per spec, unverified | UNKNOWN |
| PM2.5 | **NO** | N/A — no real Aurora output exists | N/A | intended per spec, unverified | UNKNOWN |

The `build_cams_batch.py` variable mapping (`CAMS_TO_AURORA_SURFACE = {"pm10": "pm10", "pm2p5": "pm2p5", ...}`) confirms both pollutants are *specified* as intended Aurora outputs, and the module includes a real unit-mismatch heuristic (`unit_check_pm`) expecting kg m⁻³ input with a µg m⁻³ conversion warning — but this heuristic has never been run against a real array. **Documentation-level target compatibility must not be read as data-level target availability**, per instruction — both are reported `NO`, not inferred `YES` from the spec.

---

## 7. Forecast provenance audit

No real Aurora forecast artifact exists anywhere to check field-by-field, so this section evaluates the **spec's field definitions**, not real provenance — reported as such, not conflated with a pass.

| Field | Status |
|---|---|
| `run_id` | DERIVABLE (`provenance`/`config_hash` defined; never populated for a real run) |
| `model_version` | DERIVABLE (`aurora_checkpoint` field defined; always `TBD` in practice) |
| `initialization_time` | **PRESENT** (`cycle_time`) |
| `issue_time` | **PRESENT** (`available_time = cycle_time + dissemination_lag_hours`) |
| `valid_time` | PRESENT |
| `lead_time` | PRESENT (`lead_hours`) |
| `forecast_cycle` | PRESENT (`cycle_time` doubles as cycle identifier) |
| `retrieval_time` | **ABSENT** — only `cams_download_date` exists for CAMS; no equivalent Aurora-side retrieval/fetch timestamp field is defined |
| `latitude` / `longitude` | PRESENT (`aurora_grid_lat`/`aurora_grid_lon`) |

A specific, positive, independently-verified finding: **`initialization_time` (`cycle_time`) and `issue_time`/availability time (`available_time`) are explicitly and correctly distinguished** in this schema, with `available_time` derived from `cycle_time` plus an explicit dissemination lag. This audit does not equate the two, and confirms the source repo does not either.

**FORECAST_PROVENANCE = NOT_ASSESSABLE** — there is no real artifact to assess; only a spec to describe.

---

## 8. European station compatibility

Real station identities exist in three sibling repos:
- **Valencia** (`Hstar_PM10_PM25_Madrid_Valencia`): real station names (e.g. "Avda. Francia", "Bulevard Sud", "Moli del Sol", "Pista Silla") with per-station date-range and missing-data-percentage coverage.
- **Madrid** (`P1_PM10_Meteorology_Hstar`): a real, apparently single-station PM10 series with meteorology.
- **Ireland** (`P1_PM10_Meteorology_Hstar`): real multi-station predictions with station column populated (e.g. "Birr co offlay", "Dublin Airport", "Dundalk (Co. Louth)", "Pearse St. Dublin").

**No committed file with station latitude/longitude was found in any accessible repository.** `code/query_eea_stations_v2.py` in `Hstar_PM10_PM25_Madrid_Valencia` queries EEA station metadata (which typically includes coordinates) but its output was not found persisted as a coordinate table anywhere accessed in this audit. The Aurora repo's own station data is a single dummy placeholder (`TBD_001`, lat/lon `0.0`/`0.0`).

**STATION_MAPPING_FEASIBLE = PARTIAL** — station identity is real and available; deterministic nearest-grid-cell or bilinear assignment (both already implemented in `interpolation.py`) cannot run today for lack of a committed coordinate table, but recovering one is a straightforward, non-scientific data-recovery step (see blocker B09).

---

## 9. Temporal common-support feasibility

The keys needed (`station`, `origin`, `horizon`, `target_timestamp`) are each individually constructible from evidence found:
- `station`: available for Valencia/Madrid/Ireland (real names), placeholder-only for the Aurora repo itself.
- `origin`/`horizon`: the Aurora repo's `rolling_origin.py` and the sibling repos' prediction files both already use exactly this structure.
- `target_timestamp`: present as `valid_time`/`forecast_timestamp` in every real predictions table found.

**COMMON_SUPPORT_CONSTRUCTION = NOT_FEASIBLE** (today). **Blocking reason:** zero real Aurora or CAMS forecast rows exist anywhere in the accessible corpus to join against. The join logic itself is implemented and unit-tested; it has nothing real to operate on until the Aurora model and CAMS data-access blockers (§13, B01/B02) are resolved. Once real Aurora/CAMS rows and station coordinates (B09) exist, this would become at least PARTIAL.

---

## 10. Local comparator readiness

Full detail: `p4_v2/results/aurora_execution_blockers.csv` (B10/B11) and `p4_v2/manifests/aurora_parallel_evidence_readiness_manifest.json: local_comparator_readiness`.

| Model | Row-level predictions exist | Station | Origin | Horizon | Target timestamp | y_true | Common-support possible |
|---|---|---|---|---|---|---|---|
| Persistence | **Yes** (Madrid + Ireland, `P1_PM10_Meteorology_Hstar`) | Yes (Ireland); implicit single-station (Madrid) | Yes | Yes | Yes | Yes | PARTIAL — schema-compatible, different region from Aurora repo's own Comunitat Valenciana scope |
| SARIMA/ARIMA | Yes (same source) | same | Yes | Yes | Yes | Yes | PARTIAL, same caveat |
| XGBoost | Yes (same source) | same | Yes | Yes | Yes | Yes | PARTIAL, same caveat |
| LSTM | Likely (`code/models/lstm_model.py` exists); not independently re-verified against a predictions file | Unverified | Unverified | Unverified | Unverified | Unverified | UNKNOWN |
| SARIMA/XGBoost (current repo, `pm10-forecasting-validation`) | **No** — row-level `y_true`/`y_pred` computed in-memory but never persisted; only aggregate fold×horizon RMSE/skill is saved | No station identity at all in this repo | Yes (implicit) | Yes | No (aggregated away) | No (aggregated away) | NOT_FEASIBLE without rerunning and persisting row-level output |

**Nothing was regenerated.** This section is a pure inventory of what already exists.

---

## 11. Existing Aurora outputs

Searched for row-level predictions, station-level extraction, hindcast files, matched observations, metrics tables, event tables, amplitude tables, and figures-with-source-tables that are **Aurora-specific**.

**None exist.** The only Aurora-labelled outputs anywhere are:
- `results/runs/smoke_test_v0/persistence_predictions.csv` and `persistence_metrics.csv` — real files, but **synthetic data** (placeholder station `TBD_001`, coordinates `0.0`/`0.0`), classified `SYNTHETIC_DATA`, execution status "completed on dummy data," scientific reusability: **none** (pipeline-mechanics validation only).

No station-level Aurora extraction, no Aurora hindcast file, no Aurora-vs-observation matched table, no Aurora metrics/event/amplitude table, and no figure sourced from real Aurora output exists anywhere in the accessible corpus. **No metrics were recomputed to reach this conclusion** — it is a direct inventory result.

---

## 12. Execution pipeline readiness

Full table: `p4_v2/results/aurora_pipeline_readiness.csv`.

| Component | Status |
|---|---|
| Data ingestion (Aurora) | SPEC_ONLY |
| Data ingestion (CAMS) | MISSING |
| Data ingestion (station observations) | MISSING |
| Aurora extraction (grid-to-point) | IMPLEMENTED_NOT_REALDATA_TESTED |
| Station mapping | IMPLEMENTED_NOT_REALDATA_TESTED |
| Temporal alignment | **IMPLEMENTED_AND_TESTED** |
| Station eligibility | IMPLEMENTED_NOT_REALDATA_TESTED |
| Single-cycle extraction (P2) | SPEC_ONLY |
| Common support | MISSING |
| Persistence comparator | IMPLEMENTED_NOT_REALDATA_TESTED (Aurora repo); IMPLEMENTED_AND_TESTED (real, sibling repos) |
| Local-model comparator (SARIMA/XGBoost/LSTM) | MISSING (Aurora repo); IMPLEMENTED_AND_TESTED (real, sibling repos) |
| Metric generation | IMPLEMENTED_AND_TESTED (unit-tested; never run on real predictions) |
| Event diagnostics | SPEC_ONLY (Aurora repo); IMPLEMENTED_AND_TESTED (real, `Hstar_PM10_PM25_Madrid_Valencia`) |
| Amplitude diagnostics | PARTIAL |
| Manifest generation | IMPLEMENTED_AND_TESTED (mechanics only; never populated for a real run) |

The pipeline was not executed against real data anywhere in the production of this table.

---

## 13. Blocker table

Full table (12 entries): `p4_v2/results/aurora_execution_blockers.csv`.

| ID | Component | Severity | Status | Can resolve without science? |
|---|---|---|---|---|
| B01 | Aurora model access | **FATAL** | BLOCKED | YES |
| B02 | CAMS data access | **FATAL** | BLOCKED | YES |
| B03 | Real GVA station observations | MAJOR | BLOCKED | YES |
| B04 | P1 eligibility result (real data) | MAJOR | MISSING_BUT_RECOVERABLE | YES (once B03 resolved) |
| B05 | P2 extraction script (doesn't exist) | MAJOR | MISSING_BUT_RECOVERABLE | YES |
| B06 | Aurora checkpoint version identity | MAJOR | BLOCKED | YES |
| B07 | `estimator_family: TBD` for corrector models | MAJOR | BLOCKED | NO (governance decision) |
| B08 | Remote CI never ran (billing lock) | MINOR | MISSING_BUT_RECOVERABLE | YES |
| B09 | No committed station coordinates | MAJOR | MISSING_BUT_RECOVERABLE | YES |
| B10 | Current repo's row-level predictions never persisted | MINOR | MISSING_BUT_RECOVERABLE | YES |
| B11 | Real local-comparator predictions already exist elsewhere (positive finding) | MINOR | READY | N/A |
| B12 | Phase A external review not confirmed complete | MAJOR | BLOCKED | NO — tracked in the parallel governance-closure task |

**2 FATAL, 7 MAJOR, 3 MINOR.** A FATAL blocker means the future minimum Aurora experiment cannot be executed or interpreted validly until resolved: **B01 (no Aurora model/checkpoint access) and B02 (no CAMS data access)** are both FATAL, and neither is a governance question — both are purely technical/administrative (install a package, register a checkpoint, provision a credential, register a dataset name).

---

## 14. Minimum executable subset

Identified as a **candidate for a future run**, selected purely on data-completeness grounds — **not** on expected model performance, per instruction. **Not executable today** (blocked on B01/B02/B09).

| Field | Value |
|---|---|
| `candidate_region` | Comunitat Valenciana, Spain — matches the Aurora repo's own registered GVA scope, and real station coverage evidence already exists here (sibling repo) |
| `candidate_stations` | Stations with lowest `missing_pct` in `station_coverage_summary.csv` (e.g. "Pista Silla" ~3.3% missing, "Moli del Sol" ~8.4% missing) |
| `candidate_pollutant` | PM10 (best-evidenced coverage across all accessible sources; PM2.5 coverage not independently confirmed) |
| `candidate_period` | Provisionally anchored to the already-registered P2 single cycle, `2023-07-15T12:00:00Z`, pending confirmation that a real Aurora/CAMS archival cycle exists at that date |
| `candidate_origins` | Single cycle: `2023-07-15T12:00:00Z` (per registered P2 spec) |
| `candidate_horizons` | 12, 24, 36, 48 (per registered P2 spec) |
| Aurora data source | Unresolved — blocked (B01) |
| Local comparators available | None row-level for Valencia specifically yet; real row-level local-model predictions exist for a different region (Madrid, Ireland) as a methodology template |
| Estimated common-support feasibility | NOT_FEASIBLE today; PARTIAL once B01/B02/B09 resolved |

---

## 15. What is already done?

**READINESS = LOW.**

If governance were approved tomorrow, the code/methodology layer is comparatively mature — leakage-safe temporal splitting, metric primitives, spatial interpolation, and a persistence baseline are all implemented and (mostly) unit-tested, and real, reusable row-level local-comparator evidence already exists in sibling repos for a different region. But **two FATAL blockers — no Aurora model access, no CAMS data access — mean the actual experiment cannot begin at all**, independent of governance. No false precision (no percentage) is asserted; the qualitative rating is LOW because the blend of strong methodology-readiness and zero data-readiness on the two most fundamental inputs caps the overall number.

**ALREADY_DONE:**
- Leakage-safe rolling-origin split logic, implemented and unit-tested (55/55 local tests passing)
- Metric primitives (MAE/RMSE/bias/skill/variance-ratio/tail-bias/max-bias), implemented and unit-tested
- Grid-to-station spatial interpolation (bilinear + nearest-neighbour), implemented
- CAMS-to-Aurora batch spec and validator (variable mapping, unit-mismatch heuristic), implemented
- Station eligibility scoring logic, implemented and unit-tested on synthetic data
- Real, reusable row-level local-model predictions (persistence/SARIMA/XGBoost/LSTM) for Madrid and Ireland PM10, in a sibling repo
- Real station-level PM10 coverage and event-skill evidence for Valencia EEA stations, in a sibling repo

**MISSING:**
- Any real Aurora forecast data or model access
- Any real CAMS data or CDS API access
- Any real GVA station observation files
- Committed station coordinates for deterministic spatial assignment
- An implementing script for the P2 single-cycle extraction gate
- Any populated provenance manifest from a real experimental run

**BLOCKED:**
- P1 real-data eligibility result (blocked on B03)
- P2 execution (blocked on B01, B02, B05)
- Common-support table construction (blocked on B01, B02, B09)
- Phase B of the registered protocol (blocked on unresolved Phase A external review — tracked in the parallel governance-closure task, not resolved here)

---

## 16. No scientific interpretation

None offered. This audit makes no claim about whether Aurora is better or worse than any comparator, whether it has station-level skill, whether it preserves amplitude, whether it misses events, or whether it exhibits "ghost skill." All such claims require execution, which did not occur.

---

## 17. Required outputs

- `p4_v2/docs/AURORA_PARALLEL_EVIDENCE_READINESS_AUDIT.md` (this document)
- `p4_v2/manifests/aurora_parallel_evidence_readiness_manifest.json`
- `p4_v2/results/aurora_artifact_inventory.csv`
- `p4_v2/results/aurora_data_access_inventory.csv`
- `p4_v2/results/aurora_execution_blockers.csv`
- `p4_v2/results/aurora_pipeline_readiness.csv`

Placed in this repository's `p4_v2/` tree (not the canonical `aurora-pm-station-corrector` repo) because this session only has read access there. No scientific data was copied between repositories; all cross-repo findings are recorded as file-path references and inventory rows only.

---

## 18. Final report

```
PROJECT = P3

AURORA_PRODUCT = Aurora Air Pollution
AURORA_VERSION = NOT_FROZEN

REPOSITORIES_INSPECTED = 10
REPOSITORIES_ACCESS_BLOCKED = 5

REAL_AURORA_DATA_FOUND = NO
REAL_AURORA_PREDICTIONS_FOUND = NO
REAL_STATION_LEVEL_RESULTS_FOUND = NO (for Aurora specifically); real non-Aurora
                                    local-model station-level results DO exist
                                    in sibling repos (Madrid, Ireland, Valencia)

PM10_AVAILABLE = NO
PM25_AVAILABLE = NO

FORECAST_PROVENANCE = NOT_ASSESSABLE

STATION_MAPPING_FEASIBLE = PARTIAL

COMMON_SUPPORT_CONSTRUCTION = NOT_FEASIBLE

LOCAL_COMPARATOR_PREDICTIONS_AVAILABLE = PARTIAL

PIPELINE_READINESS = LOW

FATAL_BLOCKERS = 2
MAJOR_BLOCKERS = 7

MINIMUM_EXECUTABLE_SUBSET_IDENTIFIED = YES (candidate named; not executable today)

SCIENTIFIC_EXECUTION_PERFORMED = NO

AURORA_EXPERIMENT_AUTHORIZED = NO

NEXT_TECHNICAL_ACTION = Resolve the two FATAL data-access blockers: install/register
a real Aurora Air Pollution checkpoint (microsoft/aurora package + explicit version
decision) and provision real CAMS access (CDSAPI_KEY + registered dataset name).
Every other pipeline component is either already implemented or trivially
recoverable once real data can flow.

STOP.
```
