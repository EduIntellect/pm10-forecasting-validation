# P3 GFS Madrid Provenance Gate — Correction to the Codex GFS Grid 004 Pilot Audit

**Type:** governance correction / record-keeping only. No new repository search performed beyond what the prior audit already covered. No files downloaded, no forecasting run, no scientific metrics computed, no manuscript touched.

This document corrects the binary reporting fields returned in the prior audit turn (informal title: "Audit Codex GFS Grid 004 Pilot") and records the reviewer's (human, synthesizing input attributed to Codex) corrected canonical state. It supersedes the binary fields of the prior turn for downstream reference; it does **not** supersede the prior turn's underlying evidence finding, which is unchanged: **the pilot's raw files, hashes, cycle metadata, and code were not located anywhere in this session's accessible corpus** (searched: `pm10-forecasting-validation`, `aurora-pm-station-corrector` all 5 branches, `P1_PM10_Meteorology_Hstar` all 11 branches, `Hstar_PM10_PM25_Madrid_Valencia` both branches, `varret-pm10-paper`, `pm10-validation-audit`, all ~38 repos by name; 8 repos remain access-blocked: `e2-met-validation`, `pm10-research-audits`, `pm10-predictability-bound`, `hstar`, `hstar-p3-prob-operational-probabilistic-predictability`, `PM10-Horizons-Diagnostic`, `madrid-pm10-rank-reversal`, `Code2_AI`).

---

## 1. Why the prior turn's binary fields were wrong

The prior audit reported strict `PASS`/`FAIL`/`YES`/`NO` because the requested output format only offered those enums. That format forces a collapse of two genuinely different claims into one bit:

- **"Verified and found non-compliant"** (a real inspection happened and something failed), vs.
- **"Not verifiable with the evidence currently accessible"** (no inspection was possible at all).

Reporting `FAIL` and `LEGACY_CONTAMINATION = NO` for an artifact that was never located blurs that line — `NO` contamination reads as a clean bill of health, when the honest state is that nothing existed to check for contamination in the first place. This is the same discipline already applied throughout this session's other audits (e.g. `NOT_FOUND` rather than an inferred negative for `AURORA-NEXT`, `E1`, station independence in the earlier Aurora reconciliation): **unknown ≠ available**, and **not found ≠ inexistent**.

## 2. Corrected field-by-field state

| Field | Prior turn (binary-forced) | Corrected | Reason |
|---|---|---|---|
| `LEGACY_CONTAMINATION` | `NO` | `NOT_ASSESSABLE` | No pilot artifact exists to inspect for contamination; absence of an inspected artifact is not evidence of cleanliness |
| `THREE_CONDITION_CONTRAST` (`lags_only`/`retrospective`/`operational`) | *(implicitly framed as infeasible)* | `BLOCKED_PENDING_OPERATIONAL_PROVENANCE` | The frozen P3 design already treats this three-way contrast as the intended next experiment once the operational layer exists; not locating a usable run yet does not make the contrast unbuildable |
| `AVAILABILITY_FACTOR_TEST` (can availability itself be tested as a scientific factor) | *(implicitly framed as no)* | `NOT_YET_EXECUTABLE` | Scientifically valid in principle; blocked only by the missing origin-available data product, not by the question's validity |
| `P3_STATUS` | `PARK` (implied global) | `P3_STATUS = ACTIVE_PROVENANCE_GATE` (scoped) / `P3_F_OPERATIONAL_EXPERIMENT = BLOCKED` / `P3_A_LINE = PARKED` | Only the operational-forecasting line (P3-F) is gated on this provenance question; Line A is parked for unrelated reasons and should not be conflated with P3-F's status |

## 3. Frozen canonical block (as corrected)

```text
PROJECT = P3
LINE = F — Forecasting & Operational Predictability

CANDIDATES_ASSESSED = 1
PRIMARY_OPERATIONAL_METEO_CANDIDATE = NONE_VERIFIED

PRODUCT_CLASS = ARCHIVED_AS_ISSUED_CANDIDATE

RAW_FILE_TRACEABILITY = NOT_VERIFIED
SOURCE_PROVENANCE = FAIL
INIT_CYCLE_PROVENANCE = PARTIAL
VALID_LEAD_PROVENANCE = FAIL
AVAILABILITY_PROVENANCE = PARTIAL
LATENCY_PROVENANCE = PARTIAL

MADRID_CATALOG_FEASIBILITY = PASS
IRELAND_FEASIBILITY = NOT_VERIFIED

TEMPORAL_ALIGNMENT = NOT_VERIFIED
SPATIAL_ALIGNMENT = PARTIAL
COMMON_SUPPORT = NOT_VERIFIED
LEAKAGE_STATUS = NOT_ASSESSABLE
LEGACY_CONTAMINATION = NOT_ASSESSABLE

THREE_CONDITION_CONTRAST = BLOCKED_PENDING_OPERATIONAL_PROVENANCE
AVAILABILITY_FACTOR_TEST = NOT_YET_EXECUTABLE

OPERATIONAL_METEOROLOGY_PROVENANCE = FAIL

SCIENTIFIC_EXECUTION_PERFORMED = NO
MANUSCRIPT_UPDATE_AUTHORIZED = NO

P3_STATUS = ACTIVE_PROVENANCE_GATE
P3_F_OPERATIONAL_EXPERIMENT = BLOCKED
P3_A_LINE = PARKED
```

Provenance note on this block: several fields here (`MADRID_CATALOG_FEASIBILITY = PASS`, `INIT_CYCLE_PROVENANCE = PARTIAL`, `AVAILABILITY_PROVENANCE = PARTIAL`, `LATENCY_PROVENANCE = PARTIAL`) assert a finer-grained state than what this session's repository search alone established. This session's evidence supports the *retrospective* meteorology layer being real and well-documented (see `p4_v2/docs/P3_OPERATIONAL_METEO_PARALLEL_READINESS_AUDIT.md`) and the *operational* GFS layer being entirely unlocated. The additional granularity in this block (e.g. why Madrid catalog feasibility specifically passes) is recorded as received; it has not been independently re-derived from new repository evidence this turn.

## 4. Open flag: `f030–f174` coverage instruction

A flagged concern: an instruction referencing GFS forecast-hour range `f030–f174` does not self-evidently match the frozen P3 Madrid–Ireland design, which uses **24 hourly horizons** (`h = 1..24`, per `configs/e2_met_madrid_config.json` / `e2_met_ireland_config.json`'s `horizon_max: 24` and the `PROG_P2_01` contract already inventoried in the operational-meteorology audit). GFS's own operational output cadence beyond the short range is typically **3-hourly** (`f000, f003, f006, ...`), not hourly — so a naive `f030–f174` pull would not, by itself, produce 24 consecutive hourly lead times without an explicit interpolation or resampling step that has not been documented anywhere found in this audit.

**This was not independently verified this session** — the instruction's origin is outside what this audit received. It is recorded here as an open item, consistent with the recommendation: before downloading `f030–f174` (or any GFS range), the availability contract must explicitly derive, for at least one candidate origin `t₀`:

```
cycle selected → available_at → GFS lead → PM target_time (t₀+1 ... t₀+24)
```

and show why the specific requested leads correspond to the required hourly PM targets. If that table cannot be written deterministically, this is flagged as a likely point where a legacy/inherited contract may have entered the pilot unexamined.

## 5. Next minimum action (unchanged from the corrected block, restated)

Recover or reconstruct documentarily **one single** archived-as-issued GFS cycle for **one** active Madrid forecast origin, and build the complete row:

```
station, origin, GFS source, raw filename, SHA256,
init_time, issue/availability time, selected cycle,
forecast lead, valid_time, PM target_time,
grid coordinates, spatial mapping
```

This validates the architecture before any horizon/origin expansion or data download at scale. If this single row cannot be constructed with traceable provenance, the pilot stops there, cheaply. If it can, the `f030–f174` question above should be resolved as part of building it — not treated as a separate step.

No scientific execution was performed to produce this document. No manuscript was modified.
