# P3 Aurora Prior-State Reconciliation

**Type:** Documentation and provenance reconciliation only. No experiments run, no metrics recomputed, no Overleaf touched, no new Aurora hypotheses created, no gates executed.

**Search scope actually available in this session:**
- `EduIntellect/pm10-forecasting-validation` (this repo, attached) — full history searched, **zero Aurora-related content found** (7 commits, all PM10 H*/rolling-origin work; no `p3`/`p4_v2` prior art, no Aurora/CAMS/JEM references anywhere in history).
- `fedeg-umh-es/aurora-pm-station-corrector` (public, cloned read-only, full unshallowed history) — **this is the repository holding the frozen Aurora prior state.** All AURORA-P0/P1/P2 material recovered below comes from here.
- `EduIntellect/pm10-validation-audit` (public, cloned read-only) — checked as a candidate governance/audit repo; contains a PRISMA/Scopus screening pipeline, **no Aurora, JEM, SUBMITTED_AND_FROZEN, or FINALIZATION_ACTIVE content**.
- `fedeg-umh-es/e2-met-validation` and `fedeg-umh-es/pm10-research-audits` — both **inaccessible in this session** (private/internal visibility; this session's cross-owner attach is blocked because it already holds an `eduintellect`-owned repo, and anonymous read does not serve non-public repos). If JEM reconciliation, `AURORA-NEXT` activation records, `SUBMITTED_AND_FROZEN`, or `FINALIZATION_ACTIVE` states live anywhere, these two repos (names strongly suggestive of governance/audit tracking) are the most likely remaining location. **This is a genuine gap, not a negative finding** — flagged explicitly rather than inferred around.

Every "NOT_FOUND" below means: searched, not present in the accessible corpus above. It does not mean "does not exist anywhere."

---

## 1. Product identity

| Field | Value |
|---|---|
| `PRODUCT_NAME` | **Aurora Air Pollution** (canonical, per `docs/registered_protocol.md` and `configs/experiment_registered.yaml`, both dated 2026-08-06). The earlier scaffold phase (2026-07-22) used the informal name **"Aurora-AQ"** (`docs/scientific_question.md`, `README.md`, `configs/experiment.yaml`) for the same underlying system. |
| `PRODUCT_VERSION` | **Not frozen / TBD.** Every real config (`experiment_registered.yaml: dataset.aurora_source`, `hindcast_single_cycle.yaml: aurora.checkpoint`) carries the literal value `TBD`. The only concrete checkpoint string anywhere in the repo is `"microsoft/aurora-0.25-pretrained"`, and it appears **only as a synthetic fixture value inside a unit test** (`tests/test_time_alignment.py:70`), not as a registered decision. **No occurrence of "0.4" exists anywhere in the repository, in any commit, in any branch.** |
| `PRODUCT_CLASS` | An externally-trained atmospheric/air-quality forecast model, explicitly documented as **fine-tuned on CAMS-derived products** (`docs/registered_protocol.md §2`, `docs/claim_boundaries.md §2.1–2.2`). Consumed as a raw forecast (`aurora_raw` baseline) and as a corrector input feature, never fine-tuned or modified within this project ("Not an Aurora fine-tuning project yet" — `docs/scientific_question.md`). |

**Explicit determination:** the previous work refers to **Aurora Air Pollution** (with "Aurora-AQ" as an earlier informal alias for the same thing). There is **no frozen record of "Aurora 0.4 Air Pollution"** as a version-qualified product identity — that exact label was not found anywhere in the accessible history. **Aurora 1.5 was never referenced at all** and must not be substituted.

⚠️ **Conflation risk found in the repo itself:** `configs/aurora15_meteo.yaml` exists but is a **0-byte empty file** — an unpopulated scaffold stub, never wired into any pipeline, script, or doc. It is structurally present but scientifically inert. Nothing in it should be read as evidence of an "Aurora 1.5" decision; it is exactly the kind of artifact this reconciliation task warns against substituting in.

---

## 2. Previous dominant question

Two versions exist, chronologically:

1. **v0 / smoke-test phase (2026-07-22, `docs/scientific_question.md`, `configs/experiment.yaml`) — superseded by (2) below:**
   > "Can a train-only local corrector improve PM10/PM2.5 peak skill relative to raw Aurora-AQ and persistence at urban Mediterranean stations?"

2. **Registered protocol (2026-08-06, `docs/registered_protocol.md §1.1`, mirrored in `configs/experiment_registered.yaml`) — the last explicitly frozen, canonical version:**
   > **AURORA_PREVIOUS_DOMINANT_QUESTION =** "Do frozen Aurora Air Pollution forecasts contain predictive information for PM10 and PM2.5 at station scale beyond the information already contained in CAMS forecasts and in the local observational history available at emission time?"

   With a registered secondary/operational question (`§1.2`):
   > "Does that incremental predictive content — if it exists — improve the detection, magnitude, duration, and timing of elevated-PM episodes relative to the reference systems?"

Version (1) is superseded by version (2) on internal evidence (later date, explicit "registered"/"canonical" framing, formal Phase-gate status, and version (2) reframes the same corrector idea in stricter conditional-incremental-value terms). This chronological/content relationship is directly observable in the two documents; no external supersession record was needed or found.

---

## 3. Previous thesis

**AURORA_PREVIOUS_THESIS =** External air-pollution forecast value, tested strictly as **incremental value conditional on CAMS**, not as an independent-source claim. `docs/registered_protocol.md §2`: "Aurora Air Pollution was fine-tuned using CAMS products. Any apparent improvement of Aurora over CAMS may therefore reflect shared training signal rather than independent physical content." The thesis category is explicitly **not** "Aurora is independent of CAMS" — that framing is a *prohibited interpretation* (`docs/claim_boundaries.md §2.2`).

**AURORA_PREVIOUS_PRIMARY_NOVELTY_CANDIDATE =** Whether Aurora contributes measurable incremental predictive content for PM10/PM2.5 station-level episodes **beyond CAMS + local observational history**, evaluated under a strict operational-availability (train-only, origin-restricted) protocol. `docs/what_is_not_novelty.md` explicitly rules out rolling-origin validation itself, MOS/EMOS/bias-correction, gradient-boosting correction, station-scale NWP evaluation, and simple raw-vs-corrected comparisons as novelty — the novelty claim is narrowly the **incremental-value-conditional-on-CAMS-dependency** framing itself, applied to this product and region, not the methodology.

---

## 4. AURORA-P0

- **Purpose:** Phase-A registration — freeze the scientific question, claim boundaries, data contract, and validation protocol before any data is touched.
- **Inputs:** none (registration phase; `phases.A.data_download_allowed: false`).
- **Outputs:** `docs/registered_protocol.md`, `docs/claim_boundaries.md`, `docs/data_contract.md`, `docs/what_is_not_novelty.md`, `configs/experiment_registered.yaml`, `src/validation/rolling_origin.py`, `src/metrics/basic.py`, `src/features/lag_builder.py`, `tests/test_no_future_leak.py` (22 tests) plus 3 more test files (55 tests total), `.github/workflows/tests.yml`.
- **Pass/fail criterion (`phases.A.gate`):** "this document committed and reviewed."
- **Actual result:** `docs/registered_protocol.md §13` — **"Phase A — CONDITIONAL PASS."** 55/55 local tests passed (`results/local_validation/pytest-phase-p0.txt`, commit `8ba7658`, 2026-08-06T10:12:00Z). GitHub-hosted CI was **waived**, not passed — `results/local_validation/validation-manifest.txt`: `remote_ci_status: waived`, reason: "GitHub account blocked by billing; runner_id=0; no runner allocated." **Explicit open blocker recorded:** `estimator_family: TBD` must be resolved before the first rolling-origin corrector training run. Phase B is explicitly stated as **"not permitted until this protocol document is reviewed and merged"** — i.e. the CONDITIONAL PASS itself has an unresolved condition (external review confirmation).
- **Files/manifests:** listed above; merged via PR "P0 registration and P1/P2 infrastructure (#2)," commit `6f05ca6`, 2026-08-06.
- **Frozen:** Yes — registered and merged to `main`.
- **Superseded:** No.

**AURORA_P0 = PARTIAL** (explicit source status is "CONDITIONAL PASS," which is stronger than a bare partial but weaker than an unconditional PASS — reported verbatim above rather than collapsed into a single enum value).

---

## 5. AURORA-P1

- **Purpose:** Station eligibility screening — determine, from real coverage statistics, which stations qualify for inclusion and at what regional scale (strong/bounded/pilot-only/stop).
- **Inputs (intended):** hourly PM10/PM2.5 observations 2023–2025 from the Generalitat Valenciana open-data portal (`configs/station_eligibility.yaml: sources.gva_portal`, `base_url: TBD`).
- **Outputs (intended):** `data/metadata/station_eligibility_2023_2025.csv`, `data/metadata/station_summary.csv`.
- **Pass/fail criteria:** coverage ≥90%/year/pollutant, ≥85% joint, max gap ≤30 days, 3 full years of both pollutants required; regional scale decided by count of eligible stations (≥20 `REGIONAL_STRONG`, 10–19 `REGIONAL_BOUNDED`, 5–9 `PILOT_ONLY`, <5 `STOP_OR_EXPAND_REGION`).
- **Actual result:** Pipeline (`scripts/p1_01_compute_station_eligibility.py`) is implemented and unit-tested (`tests/test_station_eligibility.py`) **only against synthetic series with known gaps/duplicates/negatives**. `gva_portal.base_url` is still `TBD`; no real station data was ever downloaded or scored. Commit message for the merge (`6f05ca6`) states explicitly: **"P1 and P2 infrastructure included but not executed on real data."**
- **Files/manifests:** `configs/station_eligibility.yaml`, `scripts/p1_01_compute_station_eligibility.py`, `tests/test_station_eligibility.py`.
- **Frozen:** Infrastructure and thresholds are frozen/registered; no eligibility decision has been reached.
- **Superseded:** No.

**AURORA_P1 = PARTIAL** (infrastructure complete and tested on synthetic data; not executed on real data; no eligibility result exists).

---

## 6. AURORA-P2

- **Purpose:** Single-cycle Aurora/CAMS hindcast — 1 cycle, 3 stations, PM10+PM2.5, lead hours 12/24/36/48, to validate the extraction and alignment pipeline before scaling up.
- **Inputs (intended):** Aurora checkpoint (`TBD`), CAMS dataset via CDS API (`TBD`), 3 station coordinates (`TBD_001/002/003`, all fields `TBD`).
- **Outputs (intended):** a table with the schema defined in `configs/hindcast_single_cycle.yaml: output_schema` (cycle/available/valid times, both forecasts, observation, grid coords, spatial operator, checkpoint/dataset IDs, source hash).
- **Pass/fail criteria (`gate_tests`):** valid-time invariant holds; Aurora and CAMS share `cycle_time`; both outputs in µg m⁻³; all stations within both model grid domains; all 4 lead hours present; same spatial operator (bilinear) applied to both; no unexplained negatives; `available_time` set on every row.
- **Actual result:** **Configuration/spec only.** No script implements this gate (no `p2_01_...` script exists in `scripts/`, unlike P1). Explicitly gated: "Gate condition: Phase A must be PASS or CONDITIONAL PASS before executing any download script that references this file" — and per §4 above, Phase A's CONDITIONAL PASS itself has an unresolved review condition. Not executed.
- **Files/manifests:** `configs/hindcast_single_cycle.yaml` only.
- **Frozen:** Spec/gate criteria are frozen; nothing has been run against them.
- **Superseded:** No.

**AURORA_P2 = PARTIAL** (spec and pass/fail criteria are registered; no implementation exists yet; not executed; gated behind an unresolved Phase A condition).

---

## 7. E1

**No artifact anywhere in the accessible corpus uses the literal label "E1."** Searched by exact token across both repos' full history (all branches, all commits): zero matches.

- `E1_PURPOSE` = **NOT_FOUND**
- `E1_STATUS` = **NOT_FOUND**
- `E1_VALIDITY_CONDITIONS` = **NOT_FOUND**
- `E1_RESULT_IF_AVAILABLE` = **NOT_FOUND**

No inference is offered mapping "E1" onto any of P0/P1/P2/the smoke test — the task instructions prohibit inferring a canonical identity where none was explicitly frozen, and nothing in the accessible material names or numbers an "E1." If E1 was defined, it most plausibly lives in one of the two inaccessible repos flagged in the scope note above (`e2-met-validation`, `pm10-research-audits`).

---

## 8. CAMS role

**CAMS_PREVIOUS_ROLE** — CAMS occupies three simultaneous, explicitly documented roles, none of which is "cycle-stability control":

1. **Training-data source / dependency** — Aurora Air Pollution was fine-tuned on CAMS-derived products (`registered_protocol.md §2`); this is the dominant framing and the reason the primary question is stated conditionally.
2. **Comparator / reference system** — `cams_raw` is one of the 9 registered model variants; `aurora_raw vs cams_raw` is a registered secondary contrast (raw head-to-head).
3. **Co-predictor input feature** — CAMS forecasts feed `local_plus_cams` and `local_plus_cams_plus_aurora` corrector variants; the primary contrast `local_plus_cams_plus_aurora vs local_plus_cams` is literally "does Aurora add beyond CAMS."

**CAMS_CYCLE_STABILITY_REQUIREMENT = NOT_FOUND.** No document anywhere uses the phrase "cycle stability," and no requirement concerning CAMS's own forecast consistency across cycles/versions was found. The closest related-but-distinct artifact is a **`shared_cycle` gate test** in `configs/hindcast_single_cycle.yaml` (`gate_tests.shared_cycle: "aurora and CAMS must use the same cycle_time"`), implemented and passing (`tests/test_time_alignment.py::test_shared_cycle_passes`, `test_shared_cycle_fails_on_mismatch`). This is a **cross-source alignment invariant** (Aurora and CAMS rows must share one `cycle_time`), not a statement about CAMS cycle-to-cycle stability. Reported separately rather than folded into a "yes."

---

## 9. Station independence

**STATION_INDEPENDENCE_REQUIRED = NOT_FOUND.** No document uses the phrase "station independence," and no concept of statistical/methodological independence *between* stations is defined anywhere in the accessible corpus.

The nearest related-but-distinct concept is **station eligibility** (§5/AURORA-P1 above): a per-station **coverage/data-quality admission** criterion (not an independence test), plus a **regional-scale decision rule** based on the *count* of eligible stations (`<5 eligible stations → STOP_OR_EXPAND_REGION`). This implies "multiple stations matter for scaling the study" but says nothing about independence between them, and it has never been executed against real data (§5).

**STATION_INDEPENDENCE_STATUS = NOT_FOUND.**

---

## 10. AURORA-NEXT

**No artifact anywhere in the accessible corpus uses the literal label "AURORA-NEXT."** Searched by exact token; zero matches in either repo, any branch, any commit.

**AURORA_NEXT_STATUS = NOT_FOUND**
**AURORA_NEXT_ACTIVATION_CONDITION = NOT_FOUND**

The closest thing to a defined "next step" in the accessible governance is the Phase sequence itself: Phase B (single-cycle, = P2) is next after Phase A, gated on Phase A's unresolved review condition; Phase C (pilot) is gated on Phase B; Phase D (full scale) is gated on A–C all being PASS or CONDITIONAL PASS. None of this is labeled "AURORA-NEXT," so it is reported here only as context, not as an answer to the question asked.

---

## 11. Superseded pilot tasks

**No artifact anywhere explicitly marks any task as "superseded."** The exact phrase / concept was searched and not found. What *is* observable structurally, and is reported here as structural evidence only — **not** as confirmation of the "two pilot tasks marked superseded" the task description assumes:

- **Three empty stub scripts** — `scripts/01_baselines.py`, `scripts/02_corrector.py`, `scripts/03_tables.py` — created 0 bytes in the very first commit ("Create initial scaffold," 2026-07-22) and never populated in any later commit. Their numbering (01/02/03) collides with a second, differently-purposed, fully-implemented pipeline that was built immediately afterward in the same week: `01_check_inputs.py` → `02_validate_station_observations.py` → `03_prepare_station_series.py` → `04_run_persistence_baseline.py` → `05_build_smoke_test_report.py`, which *did* execute end-to-end and produced `results/runs/smoke_test_v0/`.
- This is **three** empty placeholders, not two, and none carries an explicit supersession record — only the circumstantial evidence of being empty, never implemented, and numerically shadowed by a working pipeline that shipped in the same period.
- The **v0 smoke-test scientific question and config** (`docs/scientific_question.md`, `configs/experiment.yaml`, both 2026-07-22) are, on the same chronological/content basis, the pilot-level predecessor to the registered Phase-A question and config (`docs/registered_protocol.md`, `configs/experiment_registered.yaml`, 2026-08-06) — see §2. No document declares the earlier pair "superseded"; the relationship is inferred from date order and explicit "registered"/"canonical" language in the later pair only, and is flagged here as inference, not fact.

**What replaced them:** the P0/P1/P2 registered infrastructure (§4–§6).

**Useful evidence remaining:** the smoke-test pipeline (`00_smoke_aurora_point.py` … `05_build_smoke_test_report.py`) is real, executable code and its one completed run (`results/runs/smoke_test_v0/`) is a valid **pipeline-mechanics validation** (persistence baseline runs, produces predictions + metrics + report). It carries **no scientific evidentiary value** — all data is synthetic/dummy (`TBD_001`, `Mediterranean_city`, lat/lon `0.0, 0.0`).

Per instructions, none of this was reactivated or re-executed.

---

## 12. Existing evidence

| Artifact | Type | Scientific role | Status | Canonical | Superseded | Usable now |
|---|---|---|---|---|---|---|
| `docs/registered_protocol.md` | planning / decision record | defines P0/A registration, questions, phases, gates | CONDITIONAL PASS | Yes | No | Yes — governance reference |
| `docs/claim_boundaries.md` | decision record | permitted/prohibited interpretations | frozen | Yes | No | Yes |
| `docs/data_contract.md` | planning | row schema for aligned data | frozen | Yes | No | Yes |
| `docs/what_is_not_novelty.md` | decision record | novelty exclusions | frozen | Yes | No | Yes |
| `docs/scientific_question.md` | notes / planning (v0) | earliest question wording | pre-registration | No | Likely (inferred, not declared) | Historical only |
| `docs/datasets.md` | planning (v0) | minimal input contract | pre-registration | No | Likely (inferred, not declared) | Historical only |
| `configs/experiment.yaml` | planning (v0) | smoke-test config | pre-registration | No | Likely (inferred, not declared) | Historical only |
| `configs/experiment_registered.yaml` | planning / manifest | full registered protocol as config | frozen (Phase A) | Yes | No | Yes |
| `configs/station_eligibility.yaml` | planning / manifest | P1 thresholds | frozen | Yes | No | Yes (thresholds); no real output yet |
| `configs/hindcast_single_cycle.yaml` | planning / manifest | P2 spec + gate tests | frozen (spec only) | Yes | No | Spec only; not executable yet |
| `configs/aurora_aq.yaml` | empty stub | none | inert | No | N/A | No |
| `configs/aurora15_meteo.yaml` | empty stub | none (unrelated "Aurora 1.5" placeholder) | inert | No | N/A | No — flag conflation risk |
| `scripts/00_smoke_aurora_point.py` … `05_build_smoke_test_report.py` | pilot pipeline code | v0 smoke-test mechanics | executed on dummy data | No | Functionally, not declared | As scaffold only |
| `scripts/01_baselines.py`, `02_corrector.py`, `03_tables.py` | empty stubs | none | abandoned | No | N/A | No |
| `scripts/p1_01_compute_station_eligibility.py` | pipeline code | P1 eligibility computation | tested on synthetic data only | Yes | No | Code yes; no real evidence |
| `src/validation/rolling_origin.py`, `src/metrics/basic.py`, `src/features/lag_builder.py`, `src/extract_point/interpolation.py`, `src/aurora_infer/build_cams_batch.py`, `src/baselines/persistence.py` | reusable modules | protocol infrastructure | frozen | Yes | No | Yes (tooling) |
| `tests/*` (4 files, 55 tests) | provenance / CI | leakage, availability, time-alignment, spatial-operator, station-eligibility tests | 55/55 passed locally | Yes | No | Yes |
| `.github/workflows/tests.yml` | provenance / CI config | remote CI gate | present but **waived**, not run (billing lock) | Yes | No | Config only; not verified remotely |
| `results/local_validation/*` | provenance | local test run, pip freeze, commit sha, python version | recorded 2026-08-06 | Yes | No | Yes, as provenance record |
| `results/runs/smoke_test_v0/persistence_predictions.csv`, `persistence_metrics.csv`, `README.md` | row-level predictions / station-level metrics (synthetic) | pipeline smoke test | completed, synthetic only | No | N/A | Mechanics only, no scientific value |
| `data/raw/stations/*`, `data/processed/*` | dummy data | placeholder station observations | synthetic (`TBD_001`) | No | N/A | No |

**No CAMS comparison data, no cycle analysis, no station-independence evidence, and no aggregate real-world metrics exist anywhere in the accessible corpus.** Everything scientific is still at the specification/registration stage.

---

## 13. Previous stop rules

**AURORA_PREVIOUS_STOP_RULES =**

1. "This repo only advances if raw Aurora-AQ can be aligned to station-level observations and evaluated reproducibly under train-only temporal validation." (`docs/scientific_question.md`, immediate decision rule.)
2. Regional-scale stop: **fewer than 5 eligible stations → `STOP_OR_EXPAND_REGION`** (`configs/station_eligibility.yaml: regional_decision`).
3. Data-download gating: `phases.A.data_download_allowed: false`, `phases.B.data_download_allowed: false` (flips to true only after the Phase A gate passes); "Full hindcast data must not be downloaded before Phase B gate is passed" (`docs/registered_protocol.md §10`). P2's own header repeats this: "Gate condition: Phase A must be PASS or CONDITIONAL PASS before executing any download script that references this file."
4. Phase D is gated on **A, B, and C all documented as PASS or CONDITIONAL PASS** (`experiment_registered.yaml: phases.D.gate`).
5. Leakage test is a **hard stop**: `on_violation: fail_hard` (non-zero exit; CI must catch this) — `max(train.target_available_time) <= origin` at every origin.
6. Explicitly prohibited methodological choices, each carrying "results discarded" or "test invalid" as consequence (`docs/claim_boundaries.md §3`): random/shuffled cross-validation; preprocessing fitted on the full series; using observations after `available_time`; pooling horizons in a single DM test; thresholds derived from test data.
7. Conditional acceptance criteria for reporting *any* result (`docs/claim_boundaries.md §4`) — all 6 conditions must hold (all 9 models produced predictions; leakage test passed; provenance complete; thresholds train-only; DM tests unpooled; Aurora–CAMS training dependency acknowledged in methods) — failing any one means the result may not be reported.
8. Open blocking item recorded against Phase A itself: **`estimator_family: TBD` must be resolved before the first rolling-origin corrector training run** (`docs/registered_protocol.md §13`).
9. Phase B is explicitly stated as **not permitted** until the registered protocol document "is reviewed and merged into main" — i.e. the Phase A CONDITIONAL PASS has an outstanding condition attached to it.

None of these are weakened, restated, or relaxed here.

---

## 14. Relationship to current P3 question

**Current P3 candidate question:** "Does meteorological information provide incremental PM10/PM2.5 predictive value when restricted to information genuinely available at each forecast origin?"

**Classification: COMPLEMENTARY**

- Both questions share the same deep methodological skeleton: incremental predictive value, tested strictly under origin-restricted, genuinely-available information (Aurora's `available_time`/`target_available_time` train-admissibility invariant is structurally the same idea as P3's "genuinely available at each forecast origin").
- They differ in **information class under test**: Aurora's frozen question tests an externally-trained AI/NWP *pollution forecast product* (Aurora, benchmarked against CAMS) as the candidate incremental source; the P3 candidate question tests *meteorological* variables as the candidate incremental source. These are not the same input.
- Aurora's question is explicitly conditioned on CAMS dependency (a training-signal confound); the P3 candidate question carries no such confound in its stated form.
- Neither is a subset of the other (not SUBQUESTION): P3's meteorological-availability question could be asked and answered with zero Aurora/CAMS involvement, and Aurora's CAMS-conditional question could be answered with zero raw meteorological variables.
- Not ORTHOGONAL: they are too methodologically close (origin-restricted availability, station-level, rolling-origin) to be unrelated — a shared validation skeleton could plausibly serve both, which is exactly why they should not be silently merged.

---

## 15. New-gate redundancy assessment

**Target:** `P3_AURORA04_AIR_POLLUTION_EVIDENCE_GATE`.

**No document defining this gate was found anywhere in the accessible corpus** (searched by exact token, both repos, all history). It is referenced by the task description but does not exist as a frozen artifact I can inspect.

**NEW_AURORA_GATE = CANNOT_DETERMINE** — formally, without the gate's own specification text, its scope cannot be compared line-by-line against the recovered Aurora-P0/P1/P2 governance.

That said, the recovered state raises a concrete, specific risk worth flagging rather than staying silent on:

- The gate's name pins a product version ("**0.4**") that **was never frozen or registered** anywhere in the Aurora prior state (§1) — the registered product is "Aurora Air Pollution" with checkpoint `TBD`.
- The exact scientific territory this gate's name implies ("air pollution evidence") is **already governed** by a live, still-open Phase A→D / P0→P2 gate sequence (§4–§6), currently sitting at Phase A **CONDITIONAL PASS with an unresolved review condition** and an explicit unresolved blocker (`estimator_family: TBD`).
- Introducing a differently-named, differently-versioned gate over the same territory — without first resolving the Phase A condition it is nested under — risks **CONFLICTS_WITH_PREVIOUS_GOVERNANCE** in practice: it could be read as authorizing new Aurora evidence work while the existing registered protocol still explicitly states "Phase B is not permitted until this protocol document is reviewed and merged."

Recommendation embedded in the report, not executed: before any new Aurora gate is designed, resolve (a) whether it targets the same product as the registered "Aurora Air Pollution" work or a genuinely different one, and (b) the outstanding Phase A review condition in `aurora-pm-station-corrector`, so the new gate is demonstrably additive rather than a parallel path around frozen governance.

---

## 16. Recommended next action

This is a reconciliation deliverable, not a decision. The minimum defensible next action, given everything above:

1. **Do not design or execute `P3_AURORA04_AIR_POLLUTION_EVIDENCE_GATE`** (or any new Aurora gate) until its own specification document is located or (re-)written and checked against §15's findings.
2. **Close the two accessibility gaps** before concluding the prior state is fully recovered: attempt access (with owner/admin help) to `fedeg-umh-es/e2-met-validation` and `fedeg-umh-es/pm10-research-audits`, since `E1`, `AURORA-NEXT`, `SUBMITTED_AND_FROZEN`, `FINALIZATION_ACTIVE`, and any JEM reconciliation record were not found anywhere this session could reach, and those two repos' names are the most plausible remaining location.
3. If a new P3 Aurora-related gate is eventually justified, it should be explicit about **not** duplicating or bypassing the still-open `aurora-pm-station-corrector` Phase A→D sequence, and should state its relationship to the recovered COMPLEMENTARY (not identical) P3 meteorological-availability question rather than merging the two.

No manuscript, Overleaf content, or prior Aurora artifact was modified in the course of this reconciliation.
