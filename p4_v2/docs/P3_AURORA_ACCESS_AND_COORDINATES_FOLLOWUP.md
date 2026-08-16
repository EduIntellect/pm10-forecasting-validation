# P3 Aurora — Access Route and Station Coordinate Follow-Up

**Scope (as instructed):** resolve only whether a real, reproducible access route exists to Aurora Air Pollution outputs/checkpoints; attempt to recover station coordinates; reclassify CAMS as FATAL only if an "Amendment 01" governance document demonstrates it is mandatory. Nothing else. Read-only; no downloads of Aurora/CAMS data; no experiment execution.

This supersedes nothing in the two prior audits — it adds new evidence to `p4_v2/results/aurora_execution_blockers.csv` (new rows B13–B16 below; B01/B02 left in place for traceability, read together with this note).

---

## 1. Amendment 01 — searched, not found

Re-fetched `fedeg-umh-es/aurora-pm-station-corrector` in full (all branches, not just `main`):

- `main`, `p1/station-eligibility`, `p2/aurora-single-cycle` are all the **same commit** (`6f05ca6`) — no new work, no Amendment 01.
- `claude/aurora-pm-station-corrector-2hg6vo` — the pre-registration scaffold branch, already covered in the prior audit.
- `experiments/incremental-skill-v1` — a **real, divergent, unmerged** branch (base commit `47421fc`, before the P0 registration merge). It defines a competing/parallel experiment design (`configs/incremental_skill.yaml`, `docs/experiment_protocol.md`) with its own model ladder (`persistence`, `aurora_raw`, `cams_raw`, `local_only`, `local_aurora`, `local_cams`, `local_aurora_cams`) and its own primary decision rules — including one that **does** require CAMS for a specific sub-claim: *"local_aurora_cams must outperform local_cams to support a claim that Aurora contributes information not already available in CAMS."* This is a real requirement for that **specific sub-claim only** ("Aurora beyond CAMS"), not a blanket requirement that CAMS is needed to test Aurora at all — the same branch's ladder also supports `local_aurora` vs `local_only` (Aurora vs local history alone, no CAMS involved).
- Checked for open/closed PRs and an "Amendment" document by name (git log/grep across all branches, and a GitHub web check) — **none found.**
- **`fedeg-umh-es/e2-met-validation` and `fedeg-umh-es/pm10-research-audits` remain access-blocked** in this session (re-attempted; both still refuse anonymous clone as private/internal). If Codex's "Amendment 01" lives in either of those, it remains outside this session's reach.

**Conclusion: Amendment 01 was not found anywhere accessible in this session. Per instruction, CAMS is therefore NOT reclassified as FATAL on the basis of Amendment 01** — there is nothing to verify that condition against. The `experiments/incremental-skill-v1` branch is unmerged, pre-dates the registered protocol, and is not itself "Amendment 01"; it is reported here as related evidence, not as governance.

---

## 2. Real access route to Aurora Air Pollution — CONFIRMED TO EXIST (route only, not exercised)

Checked externally (small metadata fetches only; no model or data download attempted):

| Check | Result |
|---|---|
| Is `microsoft/aurora` a real, official release? | **Yes.** GitHub repo `microsoft/aurora`; published in *Nature* (2025), DOI `10.1038/s41586-025-09005-y`. |
| Is there an installable package? | **Yes.** `pip install microsoft-aurora`, confirmed live on PyPI, current version **2.0.1**, released **2026-08-04** (12 days before this check) — actively maintained. |
| Does it include an air-pollution variant? | **Yes**, documented explicitly: "four such specialised versions: one for medium-resolution weather prediction, one for high-resolution weather prediction, one for air pollution prediction, and one for ocean wave prediction." |
| Is CAMS part of its training data? | **Yes**, documented explicitly: checkpoints incorporate "CAMS reanalysis, and CAMS analysis" alongside ERA5, CMIP6, HRES, GFS. This independently corroborates the Aurora repo's own registered-protocol claim that Aurora was fine-tuned on CAMS-derived products. |
| Exact air-pollution checkpoint identifier / HuggingFace path? | **Not confirmed.** `microsoft.github.io/aurora`, `huggingface.co`, and GitHub's authenticated code search are all blocked or inaccessible from this session's network egress policy (egress proxy blocks most non-code-hosting domains; only GitHub raw/PyPI succeeded). |
| Exact version (is it "0.4")? | **Still NOT_FROZEN / not verified.** Nothing found anywhere — in the Aurora repo, in its branches, or in this external check — ties an air-pollution checkpoint to the string "0.4". The package's own current release is v2.0.1, which is the *package* version, not necessarily a per-checkpoint version tag. This finding does not resolve `AURORA_VERSION`; it only confirms an access route exists once a specific checkpoint is chosen. |

**Route status: a real, reproducible, actively-maintained access path exists in principle** — `pip install microsoft-aurora` plus a HuggingFace Hub checkpoint download, exactly as `docs/registered_protocol.md` already assumed. This materially **downgrades B01 from "no known route" to "route known and installable; specific checkpoint selection and HuggingFace access still unconfirmed from this environment."** It does not download or exercise the model — no scientific execution occurred.

---

## 3. Station coordinates — attempted, blocked by this session's network policy (not by absence of the data)

Re-searched both sibling repos (`Hstar_PM10_PM25_Madrid_Valencia`, `P1_PM10_Meteorology_Hstar`) exhaustively for any committed latitude/longitude table, including the `archive/` folder and every markdown/config file — **none found** (all earlier "lat/lon" grep hits were false positives on the Spanish word *longitud*, "length," not longitude).

What *was* newly recovered: the **authoritative source names** for each series, which were not fully pinned down in the prior audit:
- Valencia: **RVVCCA** (Red de Vigilancia y Control de la Contaminación Atmosférica de la Comunitat Valenciana) — the official regional network, source file `rvvcca.csv` per `00_ANCLA_PROYECTO.md`.
- Madrid: **Ayuntamiento de Madrid** open-data portal, source file `201200-1-calidad-aire-horario-csv.csv`.
- Both networks publish official station lists with coordinates as public open data.

**Attempted to fetch these public station registries directly** (Madrid open-data portal, Comunitat Valenciana environmental portal, EEA's own station-metadata endpoint — the same EEA source the sibling repo's `query_eea_stations_v2.py` already targets). **All three attempts failed with `EGRESS_BLOCKED`** — this session's network egress proxy allows GitHub and PyPI but blocks government open-data domains (`datos.madrid.es`) and EEA (`discomap.eea.europa.eu`) outright, independent of whether the data exists or is public.

**Conclusion: station coordinates were NOT recovered in this session — not because they don't exist (they are public, official, and the source portals are named), but because this session's network egress policy blocks the domains that serve them.** The existing `code/query_eea_stations_v2.py` script in the sibling repo is very likely already capable of recovering EEA-listed coordinates once run from an environment with unrestricted egress (or with the source files downloaded through an approved channel) — this was not verified by executing it, per the read-only/no-download boundary.

This is a **recoverable, non-scientific blocker**, exactly as classified in the prior audit (B09), with the added, more specific finding that the blocker is network-policy-shaped in this particular session, not a data-availability problem.

---

## 4. Updated blocker entries

Appended to `p4_v2/results/aurora_execution_blockers.csv` (existing rows unchanged for traceability):

| ID | Component | Status | Severity | Evidence | Can resolve without science? | Next action |
|---|---|---|---|---|---|---|
| B13 | Aurora package/checkpoint access route | **MISSING_BUT_RECOVERABLE** (downgraded from B01's BLOCKED) | MAJOR (downgraded from FATAL — route exists, only exact checkpoint pinning remains) | `pip install microsoft-aurora` confirmed live on PyPI (v2.0.1, 2026-08-04); official GitHub repo + Nature 2025 publication; documented air-pollution variant | YES | Install the package in an environment with real network egress, then select and register an exact air-pollution checkpoint identifier from HuggingFace/the package's own model registry |
| B14 | CAMS requirement — reclassification | **NOT_RECLASSIFIED** (stays as originally reported, non-FATAL/conditional per this task's own instruction) | CONDITIONAL (unchanged) | No "Amendment 01" document found anywhere accessible this session; `experiments/incremental-skill-v1` (unmerged) requires CAMS only for its specific "Aurora beyond CAMS" sub-claim, not for testing Aurora against persistence/local models | N/A | Re-evaluate only if/when Amendment 01 or equivalent governance becomes accessible and is read directly |
| B15 | Station coordinates — network-blocked in this session | BLOCKED (this session only) | MAJOR (unchanged from B09) | `datos.madrid.es`, `discomap.eea.europa.eu`, and the Comunitat Valenciana environmental portal domain all returned `EGRESS_BLOCKED` from this session's proxy; data itself is public and the source networks (RVVCCA, Ayuntamiento de Madrid, EEA) are now explicitly named | YES, from an unrestricted-egress environment | Run the existing `code/query_eea_stations_v2.py` (or equivalent for RVVCCA/Ayuntamiento de Madrid) from an environment permitted to reach these domains |
| B16 | Unmerged `experiments/incremental-skill-v1` branch | discovered, not integrated | MINOR | Real, substantial, unmerged design (7-model ladder, explicit Aurora-vs-CAMS and Aurora-vs-local contrasts); predates the P0 registration merge | YES (reconciliation only, no science) | Flag to the governance track for reconciliation — this may be relevant prior design work that the registered protocol superseded or should incorporate; not resolved here (out of this task's narrow scope) |

---

## 5. What this changes, and what it doesn't

- **B01 (no Aurora model access) is downgraded from an unqualified FATAL to "route exists, checkpoint pinning still needed."** The experiment still cannot run today — nothing was downloaded or exercised — but the blocker is now MISSING_BUT_RECOVERABLE rather than BLOCKED-with-no-known-path.
- **B02 (CAMS access) is deliberately left unreclassified.** No Amendment 01 was found to evaluate against the instructed condition, so per instruction it stays exactly as previously reported — this note does not soften or harden its severity on its own authority.
- **B09 (station coordinates) is refined, not resolved.** The blocker is now understood to be this session's network policy rather than data non-existence — still not recovered, still MAJOR/recoverable, now with named source portals for whoever runs the recovery step next.
- **Aurora governance was not modified.** No file in `aurora-pm-station-corrector` was written to. The `experiments/incremental-skill-v1` branch discovery is reported, not merged, not acted on, and not treated as authoritative.

No scientific interpretation is offered. No experiment was run. No large dataset was downloaded.
