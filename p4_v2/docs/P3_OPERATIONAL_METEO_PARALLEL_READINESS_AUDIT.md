# P3 Operational Meteorology Parallel Readiness Audit

**Role:** repository + data provenance auditor. **Type:** read-only forensic audit, run in parallel with Codex's scientific source-selection gate. No scientific novelty decided here, no forecasting run, no models trained, no PM performance metrics calculated, no Overleaf modified, no repositories merged.

Companion outputs:
- `p4_v2/results/p3_operational_meteo_asset_inventory.csv`
- `p4_v2/results/p3_operational_meteo_readiness_blockers.csv`
- `p4_v2/manifests/p3_operational_meteo_parallel_readiness_manifest.json`

---

## 1. Primary question and scope

Current P3 question: *Does meteorological information provide incremental PM10/PM2.5 predictive value when restricted to information genuinely available at each forecast origin?*

Three future conditions matter: `lags_only`, `lags_meteo_retrospective`, `lags_meteo_operational`. **This audit concerns only readiness for `lags_meteo_operational`** — but to assess it honestly, the retrospective layer had to be inventoried too, since (as it turns out) it is the only meteorology evidence that actually exists anywhere in the accessible corpus.

---

## 2. Repositories searched

4 repositories were inspected with real content; 2 previously-confirmed-blocked repositories (`fedeg-umh-es/e2-met-validation`, `fedeg-umh-es/pm10-research-audits`, both private/internal, per the earlier Aurora parallel audit) remain inaccessible this session and were not re-attempted here — no new information changes their status.

| Repo | Role in this audit |
|---|---|
| `fedeg-umh-es/P1_PM10_Meteorology_Hstar` | **Primary source of every real meteorology asset found** — Madrid and Ireland retrospective observed-meteorology pipelines, with real data, real row-level predictions, and a real methodological contract governing exactly the retrospective-vs-operational distinction this audit cares about |
| `fedeg-umh-es/aurora-pm-station-corrector` | CAMS meteorological variable specification (unexecuted); confirmed-empty `aurora15_meteo.yaml` stub |
| `EduIntellect/pm10-forecasting-validation` | This session's designated repo; undocumented single-series meteorology columns |
| `fedeg-umh-es/Hstar_PM10_PM25_Madrid_Valencia` | Checked and confirmed to contain **no** meteorological variables — PM10/PM2.5-only |

No open-ended internet search was performed. No repository was moved, merged, or altered.

---

## 3. The single most important finding

**`fedeg-umh-es/P1_PM10_Meteorology_Hstar/docs/PROG_P2_01_METEOROLOGICAL_AVAILABILITY_CONTRACT.md`** is a real, dated (2026-07-28), already-completed methodological contract that pre-answers most of what this audit was asked to determine. It defines six availability classes (A–F) for any predictor, and classifies **every one of the 9 meteorological variables used in both the Madrid and Ireland experiments as Class D**: *"Observation timestamped exactly at `t`, but publication latency unknown → No operational claim; hindcast only."*

The manuscript itself (`manuscripts/manuscript_main.tex`, lines 313–322) says this in plain language: *"Because observed meteorological values are used rather than numerical weather prediction (NWP) forecasts, the reported skill scores represent an **upper bound** on what an operationally deployed lags-plus-meteorology system could achieve."*

This is not this audit's interpretation — it is the source repository's own, already-frozen, self-classification. It directly answers the operational-vs-retrospective question for both Madrid and Ireland: **retrospective, not operational, by the data owner's own admission.**

---

## 4. Every meteorological asset classified

Full table (16 assets): `p4_v2/results/p3_operational_meteo_asset_inventory.csv`. Applying the mandated taxonomy:

| Asset | Classification |
|---|---|
| Madrid meteorology (Madrid City Council open-data portal, Casa de Campo) | `OBSERVED_METEOROLOGY` |
| Ireland meteorology (Irish EPA monitoring network, 8 stations) | `OBSERVED_METEOROLOGY` |
| Madrid/Ireland row-level predictions under `lags_meteo`/`lags_only` conditions | `REGENERATED` |
| `PROG_P2_01_METEOROLOGICAL_AVAILABILITY_CONTRACT.md` | `SPECIFICATION_ONLY` |
| `meteorology_vs_lags_protocol.md` | `SPECIFICATION_ONLY` |
| `docs/audit/data_inventory.md`, `reports/ireland_dataset_inventory.csv` | `PROVENANCE` |
| E2-MET config files | `CONFIGURATION` |
| E2-MET run scripts | `EXECUTABLE_PIPELINE` |
| `manuscripts/manuscript_main.tex` | `PLANNING_ONLY` |
| Station coordinates (Madrid, Ireland) | not found anywhere → `UNKNOWN` |
| CAMS meteorological variable mapping (`build_cams_batch.py`) | `SPECIFICATION_ONLY` |
| `configs/aurora15_meteo.yaml` | empty → `UNKNOWN` |
| Current repo's `temp/hr/ws/wd` columns | `OBSERVED_METEOROLOGY` (undocumented source) |
| `Hstar_PM10_PM25_Madrid_Valencia` (entire repo) | `UNKNOWN` (no meteorology of any kind) |

**No `REANALYSIS` asset was found and none was mistakenly treated as operational.** No `OPERATIONAL_ARCHIVED_FORECAST` or `REFORECAST`/`HINDCAST`-from-NWP asset exists anywhere in the accessible corpus — everything meteorological that is real and executed is `OBSERVED_METEOROLOGY`.

---

## 5. Provenance fields recovered

For the two real assets (Madrid, Ireland observed meteorology):

| Field | Madrid | Ireland |
|---|---|---|
| Provider | Madrid City Council open-data portal | Irish EPA monitoring network ("nearest EPA synoptic station" per site) |
| Version | not versioned | not versioned |
| File paths | `data_processed/madrid_pm10_meteorology_experiment_base.csv` | `data_processed/ireland_pm10_meteorology_hourly.csv` |
| Initialization/issue time | N/A — these are observations, not forecasts | N/A |
| Valid time | timestamp column, hourly | timestamp column, hourly |
| Lead time | N/A at the source (lead time applies to the downstream PM10 forecast, not to the meteorology itself) | N/A |
| Availability/latency | **undocumented — this is precisely why the source classifies it Class D** | **undocumented — same** |
| Latitude/longitude | **not found** | **not found** |
| Variables | rain, temp, wetb, dewpt, vappr, rhum, msl, wdsp, wddir | identical 9 variables |
| Coverage | ~2019/2020-01-01 to 2023-12-31 | 2020-06-30 to 2023-08-03 |

---

## 6. Madrid asset audit

- **Station coordinates:** NOT_FOUND. Casa de Campo is named but no lat/lon is committed anywhere in the accessible corpus.
- **Forecast origins:** N/A in the NWP sense; rolling-origin evaluation origins exist and are fully documented (362 origins, `test_start` 2023-01-01 → `test_end` 2023-12-31, 24 h stride).
- **Meteorological observations:** real, 9 variables, concurrent, from a named public portal.
- **Historical meteorological forecasts (NWP):** none found.
- **Temporal mapping:** documented in config and in the availability contract; explicitly Class D.
- **Spatial mapping:** N/A — data is already station-level, no grid extraction needed.
- **Local-model row-level predictions:** real, executed (`predictions_all_models.csv`, `predictions_lags_meteo.csv`, `predictions_lags_only.csv`).

**`MADRID_OPERATIONAL_METEO_ASSETS = PARTIAL`** — substantial retrospective/observational infrastructure exists; zero operational-class asset exists; coordinates missing.

---

## 7. Ireland asset audit

- **Met Éireann-specific assets:** not found by that name. The manuscript and `run_metadata.json` both attribute the source to the **Irish EPA monitoring network**, describing the meteorology as pulled from "the nearest EPA synoptic station" per PM10 monitoring site — not explicitly Met Éireann-branded data, though EPA-co-located synoptic sensors are plausible. Reported exactly as documented, not reinterpreted.
- **Station coordinates:** not found for any of the 8 stations.
- **Historical forecast cycles:** none — same Class D / "not NWP forecasts" status as Madrid, and additionally confirmed independently in `run_metadata.json`: `"meteorological_source": "concurrent (same-timestep) observations ... not NWP forecasts"`, `"operational_status": "retrospective"`.
- **Existing timestamps:** real, hourly, with a full per-station joint-availability audit already computed (`docs/audit/data_inventory.md`: 187,857 rows, 8 stations, period 2020-06-30 to 2023-08-03).
- **Local-model row-level predictions:** real and richer than Madrid's — confirmed by direct inspection to contain **3 conditions** (`lags_only`, `lags_meteo`, `reference`) × **3 models** (persistence, SARIMA, XGBoost-direct) × **8 real stations**, with the full `station/origin/forecast_timestamp/horizon/condition/model/y_true/y_pred` schema.

**`IRELAND_OPERATIONAL_METEO_ASSETS = PARTIAL`** — the stronger of the two sites on infrastructure maturity (multi-station, deeper audit trail, an explicit written upgrade-path spec), but equally zero operational-class asset and equally missing coordinates.

---

## 8. Retrospective meteorology inventory (`lags_meteo_retrospective`)

| | Madrid | Ireland |
|---|---|---|
| Source | Madrid City Council open-data portal | Irish EPA monitoring network |
| Variables | rain, temp, wetb, dewpt, vappr, rhum, msl, wdsp, wddir | same 9 |
| Period | ~2020-01-01 to 2023-12-31 | 2020-06-30 to 2023-08-03 |
| Stations | 1 (Casa de Campo) | 8 (named) |
| Timestamp resolution | hourly | hourly |
| Spatial mapping | N/A, pre-extracted at station | N/A, pre-extracted at station |

**Could an operational product supply comparable variables on the same support?** Plausibly yes on variable names/units alone — temperature, humidity, pressure, and wind are standard NWP surface outputs — but no operational archive with matching station-level extraction and issue-time provenance currently exists in the accessible corpus to verify this directly. This is an open question for the technical-access track, not answered here.

**`RETROSPECTIVE_METEO_ASSETS = READY`** — this layer is real, executed, audited, and immediately usable as-is for retrospective/hindcast analysis (which is exactly how the source repo already frames it).

The retrospective experiment was **not rerun** to produce this section — everything reported comes from already-committed files.

---

## 9. Row-level PM support

| Region | Location | Fields present |
|---|---|---|
| Madrid | `P1_PM10_Meteorology_Hstar/results/e2_met_madrid_pm10/predictions/predictions_all_models.csv` | `origin, forecast_timestamp, horizon, condition, model, y_true, y_pred` — no `station` column (single-station) |
| Ireland | `P1_PM10_Meteorology_Hstar/results/e2_met_ireland_pm10_regenerated/predictions/predictions_all_models.csv` | `station, origin, forecast_timestamp, horizon, condition, model, y_true, y_pred` — full schema, confirmed by direct inspection |
| Other P3 subsets (Valencia) | `Hstar_PM10_PM25_Madrid_Valencia` | Real station-level PM10/PM2.5 event and coverage tables exist, but **no** row-level prediction table with the full schema, and **no meteorology at all** |

**`ROW_LEVEL_PM_SUPPORT_AVAILABLE = YES`.** Nothing was regenerated to produce this section.

---

## 10. Operational product candidates with actual project evidence

Per instruction, only candidates with real evidence in the accessible repos are listed — no speculative external products.

| Candidate | Assets found | Execution readiness |
|---|---|---|
| CAMS meteorological fields (via `aurora-pm-station-corrector`'s `build_cams_batch.py`) | Variable mapping + `BatchSpec` validator only; zero real CAMS data ever downloaded | **LOW** |
| Madrid E2-MET retrospective pipeline, as an infrastructure **scaffold** | Real data, real row-level predictions, real config, real methodological contract | **MEDIUM as scaffold** — not an operational data source itself |
| Ireland E2-MET retrospective pipeline, as an infrastructure **scaffold** | Real data (8 stations), real row-level predictions across 3 conditions × 3 models, real per-station QC audit, a written upgrade-path spec | **MEDIUM as scaffold** — the most technically mature candidate found, still not an operational data source |

**Per instruction, this audit does not return "best scientific source"** — that is Codex's judgment to make. It returns the **best technically supported candidate from existing assets**, which is a different question: which asset has the most reusable engineering already built around it, independent of whether it will end up being the scientifically chosen data source.

**`HIGHEST_TECHNICAL_READINESS_CANDIDATE` = Ireland E2-MET retrospective meteorology pipeline** — reported strictly as infrastructure/scaffold readiness. **No candidate anywhere in the accessible corpus is currently operational-data-ready**; this ranking says only that if/when a real operational meteorology source is selected, the Ireland pipeline's code, station set, and audit conventions are the most mature starting point to adapt it into.

---

## 11. Blockers

Full table (8 entries): `p4_v2/results/p3_operational_meteo_readiness_blockers.csv`.

| ID | Candidate | Severity | Recoverable |
|---|---|---|---|
| M01 | All candidates | MAJOR | YES |
| M02 | Madrid pipeline (coordinates) | MAJOR | YES |
| M03 | Ireland pipeline (coordinates) | MAJOR | YES |
| M04 | All candidates (latency evidence) | MAJOR | YES |
| M05 | Current repo's undocumented meteo columns | MINOR | YES |
| M06 | CAMS meteorology via Aurora repo | MAJOR | YES |
| M07 | Hardcoded absolute paths in E2-MET configs | MINOR | YES |
| M08 | Repository governance debt | MINOR | YES (governance action) |

**No blocker is classified FATAL.** Every gap identified — missing coordinates, missing latency documentation, absence of a genuine operational forecast archive — is recoverable through data acquisition or documentation work, and none of it is the absence of an "optional product" being wrongly escalated to fatal.

---

## 12. Repository governance debt

**`REPOSITORY_GOVERNANCE_DEBT = YES`.** Meteorology-adjacent assets are spread across three repositories with no cross-repo reconciliation:

- `fedeg-umh-es/P1_PM10_Meteorology_Hstar` holds the only real, executed retrospective meteorology and row-level PM evidence, governed by its own availability-class framework (Classes A–F, `PROG_P2_01`).
- `fedeg-umh-es/aurora-pm-station-corrector` holds an entirely separate, unexecuted CAMS meteorological variable specification, governed by its own independent availability framework (`available_time`/`target_available_time`), apparently built without cross-reference to `P1_PM10_Meteorology_Hstar`'s framework despite addressing the same underlying operational-availability problem.
- `EduIntellect/pm10-forecasting-validation` holds an undocumented single-series meteorology asset disconnected from both.

**Nothing was moved, merged, or consolidated.** Per instruction, repository consolidation is a separate post-vacation task — this section only records the debt for that future work.

---

## 13. No scientific interpretation performed

This audit does not decide whether meteorology adds value, whether any candidate is scientifically preferable, or which condition (`lags_only`/`lags_meteo_retrospective`/`lags_meteo_operational`) should be reported as primary. Those are Codex's parallel gate's questions.

---

## 14. Final report

```
PROJECT = P3

REPOSITORIES_INSPECTED = 4

OPERATIONAL_METEO_ASSETS_FOUND = NO

MADRID_OPERATIONAL_METEO_ASSETS = PARTIAL

IRELAND_OPERATIONAL_METEO_ASSETS = PARTIAL

RETROSPECTIVE_METEO_ASSETS = READY

ROW_LEVEL_PM_SUPPORT_AVAILABLE = YES

TECHNICALLY_SUPPORTED_CANDIDATES = [
  CAMS meteorological fields via aurora-pm-station-corrector (LOW readiness),
  Madrid E2-MET retrospective pipeline as scaffold (MEDIUM readiness, not an
    operational data source),
  Ireland E2-MET retrospective pipeline as scaffold (MEDIUM readiness, not an
    operational data source)
]

HIGHEST_TECHNICAL_READINESS_CANDIDATE = Ireland E2-MET retrospective meteorology
  pipeline (infrastructure/scaffold readiness only -- no candidate is
  operational-data-ready)

PIPELINE_READINESS = LOW

FATAL_BLOCKERS = 0
MAJOR_BLOCKERS = 5

REPOSITORY_GOVERNANCE_DEBT = YES

SCIENTIFIC_SOURCE_SELECTION_PERFORMED = NO
FORECASTING_EXECUTED = NO
MANUSCRIPT_MODIFIED = NO

NEXT_TECHNICAL_ACTION = Recover station coordinates (Madrid Casa de Campo + the
8 Ireland stations) and source-specific publication/ingestion latency
documentation -- the two recoverable, non-scientific gaps that block every
candidate equally, regardless of which operational product Codex eventually
selects.

STOP.
```
