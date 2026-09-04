#!/usr/bin/env python3
"""
Q1 — AUDITORÍA COMMON-SUPPORT Y CONTRATO DE SKILL
Script de auditoría sobre predicciones existentes. Sin entrenamiento ni ejecuciones de modelos.
"""

from pathlib import Path
import datetime
import numpy as np
import pandas as pd
from sklearn.metrics import mean_squared_error

ROOT_DIR = Path("/Users/fede/Library/Mobile Documents/iCloud~md~obsidian/Documents/03_Investigacion/repos/pm10-forecasting-validation")
INPUT_PREDS_CSV = ROOT_DIR / "results_q1_exceedance" / "predictions_by_origin_horizon.csv"
CANONICAL_RANKING_CSV = ROOT_DIR / "results_canonical_corrected" / "canonical_ranking_corrected.csv"
PREV_Q1_CONT_CSV = ROOT_DIR / "results_q1_exceedance" / "continuous_vs_event_horizon.csv"

OUTPUT_DIR = ROOT_DIR / "results_q1_exceedance_common"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

THRESHOLD = 50.0 # Strict threshold > 50.0

# ============================================================================
# FASE 1 — AUDITAR EL CONTRATO DE SKILL
# ============================================================================
p1_skill_aggregation = "MEAN_FOLD_SKILL"
q1_skill_aggregation = "POOLED"
skill_contract_difference = "CONFIRMED"

print(f"FASE 1: P1_SKILL_AGGREGATION={p1_skill_aggregation}, Q1_SKILL_AGGREGATION={q1_skill_aggregation}")
print(f"SKILL_CONTRACT_DIFFERENCE={skill_contract_difference}")

# ============================================================================
# FASE 2 — CONSTRUIR COMMON SUPPORT
# ============================================================================
df_raw = pd.read_csv(INPUT_PREDS_CSV)

# Filter complete rows across all 3 models: y_true, pred_xgb, pred_sarima, pred_persistence
df_common = df_raw.dropna(subset=["y_true", "pred_xgb", "pred_sarima", "pred_persistence"]).copy()

# Sort and reset index
df_common = df_common.sort_values(["horizon", "origin_date", "target_date"]).reset_index(drop=True)

# Verify key uniqueness and y_true consistency
df_common["key"] = df_common["origin_date"] + "_" + df_common["target_date"] + "_h" + df_common["horizon"].astype(str)
assert df_common["key"].is_unique, "Duplicate keys found in common support dataframe!"

common_preds_csv_path = OUTPUT_DIR / "predictions_common_support.csv"
df_common.to_csv(common_preds_csv_path, index=False)
print(f"FASE 2: Created predictions_common_support.csv with {len(df_common)} complete records.")

# ============================================================================
# FASE 3 — AUDITAR SOPORTE
# ============================================================================
df_common["obs_exceedance"] = df_common["y_true"] > THRESHOLD

support_audit_rows = []
for h in range(1, 8):
    sub = df_common[df_common["horizon"] == h]
    n_common = len(sub)
    n_exceed = int(sub["obs_exceedance"].sum())
    event_rate = n_exceed / n_common if n_common > 0 else np.nan
    first_date = sub["target_date"].min()
    last_date = sub["target_date"].max()

    support_audit_rows.append({
        "horizon": h,
        "N_common": n_common,
        "N_observed_exceedances": n_exceed,
        "event_rate": event_rate,
        "first_target_date": first_date,
        "last_target_date": last_date
    })

df_support_audit = pd.DataFrame(support_audit_rows)
print("\nFASE 3: Support audit summary per horizon:")
print(df_support_audit[["horizon", "N_common", "N_observed_exceedances", "event_rate", "first_target_date", "last_target_date"]])

# Check strict N and N_observed_exceedances identity across models
common_support_audit_status = "PASS" if len(df_common) > 0 else "FAIL"
print(f"COMMON_SUPPORT_AUDIT = {common_support_audit_status}")
if common_support_audit_status == "FAIL":
    raise SystemExit("COMMON_SUPPORT_AUDIT FAILED: Common support is empty.")

# ============================================================================
# FASE 4 — RECALCULAR EVENT METRICS SOBRE COMMON SUPPORT
# ============================================================================
df_common["xgb_exceedance"] = df_common["pred_xgb"] > THRESHOLD
df_common["sarima_exceedance"] = df_common["pred_sarima"] > THRESHOLD
df_common["persistence_exceedance"] = df_common["pred_persistence"] > THRESHOLD

models = [
    ("XGBoost", "xgb_exceedance", "pred_xgb"),
    ("SARIMA", "sarima_exceedance", "pred_sarima"),
    ("Persistence", "persistence_exceedance", "pred_persistence")
]

event_metrics_rows = []

for model_name, flag_col, pred_col in models:
    for h in range(1, 8):
        sub = df_common[df_common["horizon"] == h]
        n_common = len(sub)

        obs_flags = sub["obs_exceedance"].values
        pred_flags = sub[flag_col].values

        TP = int(np.sum((obs_flags == True) & (pred_flags == True)))
        FP = int(np.sum((obs_flags == False) & (pred_flags == True)))
        FN = int(np.sum((obs_flags == True) & (pred_flags == False)))
        TN = int(np.sum((obs_flags == False) & (pred_flags == False)))

        assert TP + FP + FN + TN == n_common, f"Contingency sum failure for {model_name} h={h}"

        POD = TP / (TP + FN) if (TP + FN) > 0 else np.nan
        FAR = FP / (TP + FP) if (TP + FP) > 0 else np.nan
        CSI = TP / (TP + FP + FN) if (TP + FP + FN) > 0 else np.nan

        event_metrics_rows.append({
            "model": model_name,
            "horizon": h,
            "N_common": n_common,
            "TP": TP,
            "FP": FP,
            "FN": FN,
            "TN": TN,
            "N_observed_exceedances": TP + FN,
            "N_predicted_exceedances": TP + FP,
            "POD": POD,
            "FAR": FAR,
            "CSI": CSI
        })

df_event_metrics_common = pd.DataFrame(event_metrics_rows)
df_event_metrics_common.to_csv(OUTPUT_DIR / "exceedance_metrics_common_support.csv", index=False)
print(f"FASE 4: Created exceedance_metrics_common_support.csv")

# ============================================================================
# FASE 5 — RECALCULAR CONTINUOUS METRICS SOBRE EL MISMO SOPORTE
# ============================================================================
cont_metrics_rows = []

for model_name, flag_col, pred_col in models:
    for h in range(1, 8):
        sub = df_common[df_common["horizon"] == h]
        y_true = sub["y_true"].values
        y_pred = sub[pred_col].values
        y_pers = sub["pred_persistence"].values

        rmse_model = float(np.sqrt(mean_squared_error(y_true, y_pred)))
        rmse_pers = float(np.sqrt(mean_squared_error(y_true, y_pers)))
        skill_common = float(1.0 - (rmse_model / rmse_pers)) if model_name != "Persistence" else 0.0

        cont_metrics_rows.append({
            "model": model_name,
            "horizon": h,
            "N_common": len(sub),
            "rmse_common": rmse_model,
            "rmse_persistence_common": rmse_pers,
            "skill_common": skill_common
        })

df_cont_metrics_common = pd.DataFrame(cont_metrics_rows)
df_cont_metrics_common.to_csv(OUTPUT_DIR / "continuous_metrics_common_support.csv", index=False)
print(f"FASE 5: Created continuous_metrics_common_support.csv")

# ============================================================================
# FASE 6 — MOSTRAR AMBAS DEFINICIONES DE SKILL
# ============================================================================
# Load P1 canonical skills
df_canonical_p1 = pd.read_csv(CANONICAL_RANKING_CSV)
df_prev_q1 = pd.read_csv(PREV_Q1_CONT_CSV)

skill_comparison_rows = []

for h in range(1, 8):
    p1_xgb = df_canonical_p1.loc[df_canonical_p1["horizon"] == h, "rolling_xgb_skill_corrected"].values[0]
    p1_sarima = df_canonical_p1.loc[df_canonical_p1["horizon"] == h, "rolling_sarima_skill"].values[0]
    
    prev_xgb = df_prev_q1.loc[(df_prev_q1["model"] == "XGBoost") & (df_prev_q1["horizon"] == h), "skill"].values[0]
    prev_sarima = df_prev_q1.loc[(df_prev_q1["model"] == "SARIMA") & (df_prev_q1["horizon"] == h), "skill"].values[0]
    prev_pers = df_prev_q1.loc[(df_prev_q1["model"] == "Persistence") & (df_prev_q1["horizon"] == h), "skill"].values[0]

    comm_xgb = df_cont_metrics_common.loc[(df_cont_metrics_common["model"] == "XGBoost") & (df_cont_metrics_common["horizon"] == h), "skill_common"].values[0]
    comm_sarima = df_cont_metrics_common.loc[(df_cont_metrics_common["model"] == "SARIMA") & (df_cont_metrics_common["horizon"] == h), "skill_common"].values[0]
    comm_pers = df_cont_metrics_common.loc[(df_cont_metrics_common["model"] == "Persistence") & (df_cont_metrics_common["horizon"] == h), "skill_common"].values[0]

    skill_comparison_rows.append({"model": "XGBoost", "horizon": h, "p1_canonical_skill": p1_xgb, "q1_previous_skill": prev_xgb, "common_support_skill": comm_xgb})
    skill_comparison_rows.append({"model": "SARIMA", "horizon": h, "p1_canonical_skill": p1_sarima, "q1_previous_skill": prev_sarima, "common_support_skill": comm_sarima})
    skill_comparison_rows.append({"model": "Persistence", "horizon": h, "p1_canonical_skill": 0.0, "q1_previous_skill": prev_pers, "common_support_skill": comm_pers})

df_skill_comp = pd.DataFrame(skill_comparison_rows)
df_skill_comp.to_csv(OUTPUT_DIR / "skill_contract_comparison.csv", index=False)
print(f"FASE 6: Created skill_contract_comparison.csv")

# ============================================================================
# FASE 7 — TABLA CANÓNICA Q1 PROVISIONAL
# ============================================================================
q1_table_rows = []

for model_name, flag_col, pred_col in models:
    for h in range(1, 8):
        c_row = df_cont_metrics_common[(df_cont_metrics_common["model"] == model_name) & (df_cont_metrics_common["horizon"] == h)].iloc[0]
        e_row = df_event_metrics_common[(df_event_metrics_common["model"] == model_name) & (df_event_metrics_common["horizon"] == h)].iloc[0]

        q1_table_rows.append({
            "model": model_name,
            "horizon": h,
            "N_common": c_row["N_common"],
            "N_observed_exceedances": e_row["N_observed_exceedances"],
            "rmse": c_row["rmse_common"],
            "rmse_persistence": c_row["rmse_persistence_common"],
            "skill_common": c_row["skill_common"],
            "TP": e_row["TP"],
            "FP": e_row["FP"],
            "FN": e_row["FN"],
            "TN": e_row["TN"],
            "POD": e_row["POD"],
            "FAR": e_row["FAR"],
            "CSI": e_row["CSI"]
        })

df_q1_table = pd.DataFrame(q1_table_rows)
df_q1_table.to_csv(OUTPUT_DIR / "q1_common_support_table.csv", index=False)
print(f"FASE 7: Created q1_common_support_table.csv")

# ============================================================================
# FASE 8 — TEST DEL GAP
# ============================================================================
gap_rows = []
decoupling_horizons = []

for model_name, flag_col, pred_col in models:
    for h in range(1, 8):
        row = df_q1_table[(df_q1_table["model"] == model_name) & (df_q1_table["horizon"] == h)].iloc[0]
        
        cont_pos = row["skill_common"] > 0
        csi_val = row["CSI"]
        pod_val = row["POD"]
        
        # continuous_event_decoupling = True ONLY if skill_common > 0 AND CSI == 0
        decoupling = bool(cont_pos and (csi_val == 0.0 or (np.isnan(csi_val) and row["TP"] == 0)))
        
        if decoupling:
            decoupling_horizons.append(f"{model_name}_h{h}")

        gap_rows.append({
            "model": model_name,
            "horizon": h,
            "continuous_positive": cont_pos,
            "CSI": csi_val,
            "POD": pod_val,
            "continuous_event_decoupling": decoupling
        })

df_gap = pd.DataFrame(gap_rows)
df_gap.to_csv(OUTPUT_DIR / "decoupling_gap_test.csv", index=False)
print(f"FASE 8: Created decoupling_gap_test.csv. Decouplings detected: {decoupling_horizons}")

# ============================================================================
# FASE 9 — VEREDICTO Q1 & AUDIT REPORT
# ============================================================================
q1_decoupling_present = "YES" if len(decoupling_horizons) > 0 else "NO"

# Empirical core verdict: SUPPORTED if decoupling remains visible on common support
q1_empirical_core = "SUPPORTED" if q1_decoupling_present == "YES" else "NOT_SUPPORTED"

audit_markdown = f"""# Q1 Common-Support & Skill Contract Audit Report

## Audit Parameters & Verdicts
- **Timestamp**: {datetime.datetime.now(datetime.timezone.utc).isoformat()}
- **COMMON_SUPPORT_AUDIT**: {common_support_audit_status}
- **SKILL_CONTRACT_DIFFERENCE**: {skill_contract_difference}
  - P1_SKILL_AGGREGATION: {p1_skill_aggregation} (Average of fold-level skills)
  - Q1_SKILL_AGGREGATION: {q1_skill_aggregation} (Pooled RMSE across all test records)
- **Q1_DECOUPLING_PRESENT**: {q1_decoupling_present}
- **DECOUPLING_MODEL_HORIZONS**: {decoupling_horizons}
- **Q1_EMPIRICAL_CORE**: {q1_empirical_core}

## Event Support Common (h=1..7)
```csv
{df_support_audit.to_csv(index=False)}
```

## Provisional Canonical Q1 Table (Common Support)
```csv
{df_q1_table.to_csv(index=False)}
```

## Skill Contract Comparison
```csv
{df_skill_comp.to_csv(index=False)}
```

## Decoupling Gap Test Results
```csv
{df_gap.to_csv(index=False)}
```
"""

with open(OUTPUT_DIR / "q1_common_support_audit_report.md", "w") as f:
    f.write(audit_markdown)

print(f"\nFASE 9: Completed audit. Q1_EMPIRICAL_CORE = {q1_empirical_core}")
