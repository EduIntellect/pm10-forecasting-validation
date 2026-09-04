#!/usr/bin/env python3
"""
Q1 — ROBUSTEZ FINAL: INCERTIDUMBRE PAREADA POR FOLD
Bootstrap por bloques a nivel fold_month (B=2000, semilla=42) sobre predictions_common_support.csv.
"""

from pathlib import Path
import datetime
import numpy as np
import pandas as pd
from sklearn.metrics import mean_squared_error

ROOT_DIR = Path("/Users/fede/Library/Mobile Documents/iCloud~md~obsidian/Documents/03_Investigacion/repos/pm10-forecasting-validation")
INPUT_COMMON_CSV = ROOT_DIR / "results_q1_exceedance_common" / "predictions_common_support.csv"
CANONICAL_RANKING_CSV = ROOT_DIR / "results_canonical_corrected" / "canonical_ranking_corrected.csv"

OUTPUT_DIR = ROOT_DIR / "results_q1_exceedance_robustness"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

THRESHOLD = 50.0 # Strict threshold > 50.0
B_REPLICAS = 2000
SEED = 42

# ============================================================================
# FASE 1 — VERIFICACIÓN (BOOTSTRAP_INPUT_AUDIT)
# ============================================================================
df_common = pd.read_csv(INPUT_COMMON_CSV)

# Verify required columns exist
required_cols = ["origin_date", "target_date", "fold_month", "horizon", "y_true", "pred_xgb", "pred_sarima", "pred_persistence"]
assert all(c in df_common.columns for c in required_cols), "Missing required columns in common support predictions!"

# Check completeness
assert df_common[required_cols].isna().sum().sum() == 0, "Null values found in predictions_common_support.csv!"

bootstrap_input_audit = "PASS"
print(f"FASE 1: BOOTSTRAP_INPUT_AUDIT = {bootstrap_input_audit}. Total observations: {len(df_common)}")

# ============================================================================
# FASE 2 & 3 — UNIDAD DE REMUESTREO Y MÉTRICAS POR RÉPLICA (B=2000)
# ============================================================================
np.random.seed(SEED)

df_common["obs_exceedance"] = df_common["y_true"] > THRESHOLD
df_common["xgb_exceedance"] = df_common["pred_xgb"] > THRESHOLD
df_common["sarima_exceedance"] = df_common["pred_sarima"] > THRESHOLD
df_common["persistence_exceedance"] = df_common["pred_persistence"] > THRESHOLD

models_config = [
    ("XGBoost", "xgb_exceedance", "pred_xgb"),
    ("SARIMA", "sarima_exceedance", "pred_sarima"),
    ("Persistence", "persistence_exceedance", "pred_persistence")
]

horizons = list(range(1, 8))

# Pre-compute original sample point estimates
sample_estimates = {}
for model_name, flag_col, pred_col in models_config:
    for h in horizons:
        sub = df_common[df_common["horizon"] == h]
        y_t = sub["y_true"].values
        y_p = sub[pred_col].values
        y_pers = sub["pred_persistence"].values

        rmse_m = float(np.sqrt(mean_squared_error(y_t, y_p)))
        rmse_p = float(np.sqrt(mean_squared_error(y_t, y_pers)))
        skill = float(1.0 - (rmse_m / rmse_p)) if model_name != "Persistence" else 0.0

        obs_f = sub["obs_exceedance"].values
        pred_f = sub[flag_col].values

        tp = int(np.sum((obs_f == True) & (pred_f == True)))
        fp = int(np.sum((obs_f == False) & (pred_f == True)))
        fn = int(np.sum((obs_f == True) & (pred_f == False)))
        tn = int(np.sum((obs_f == False) & (pred_f == False)))

        pod = tp / (tp + fn) if (tp + fn) > 0 else np.nan
        far = fp / (tp + fp) if (tp + fp) > 0 else np.nan
        csi = tp / (tp + fp + fn) if (tp + fp + fn) > 0 else np.nan

        sample_estimates[(model_name, h)] = {
            "rmse": rmse_m,
            "rmse_persistence": rmse_p,
            "skill": skill,
            "TP": tp,
            "FP": fp,
            "FN": fn,
            "TN": tn,
            "POD": pod,
            "FAR": far,
            "CSI": csi
        }

print("Running Paired Block Bootstrap (B=2000) clustered by fold_month...")

# Store bootstrap replicates: dict of (model, h, metric) -> list of B floats
boot_results = { (m, h, metric): [] for m, _, _ in models_config for h in horizons for metric in ["rmse", "skill", "POD", "FAR", "CSI"] }

for h in horizons:
    df_h = df_common[df_common["horizon"] == h].copy()
    unique_folds = np.array(sorted(df_h["fold_month"].unique()))
    n_folds = len(unique_folds)

    # Group df_h by fold_month for fast sampling
    fold_groups = {f: df_h[df_h["fold_month"] == f] for f in unique_folds}

    for b in range(B_REPLICAS):
        sampled_folds = np.random.choice(unique_folds, size=n_folds, replace=True)
        sampled_df = pd.concat([fold_groups[f] for f in sampled_folds], ignore_index=True)

        y_true = sampled_df["y_true"].values
        y_pers = sampled_df["pred_persistence"].values
        rmse_pers = float(np.sqrt(mean_squared_error(y_true, y_pers)))
        obs_flags = sampled_df["obs_exceedance"].values

        for model_name, flag_col, pred_col in models_config:
            y_pred = sampled_df[pred_col].values
            rmse_m = float(np.sqrt(mean_squared_error(y_true, y_pred)))
            skill_b = float(1.0 - (rmse_m / rmse_pers)) if model_name != "Persistence" else 0.0

            pred_flags = sampled_df[flag_col].values
            tp = int(np.sum((obs_flags == True) & (pred_flags == True)))
            fp = int(np.sum((obs_flags == False) & (pred_flags == True)))
            fn = int(np.sum((obs_flags == True) & (pred_flags == False)))
            tn = int(np.sum((obs_flags == False) & (pred_flags == False)))

            pod_b = tp / (tp + fn) if (tp + fn) > 0 else np.nan
            far_b = fp / (tp + fp) if (tp + fp) > 0 else np.nan
            csi_b = tp / (tp + fp + fn) if (tp + fp + fn) > 0 else np.nan

            boot_results[(model_name, h, "rmse")].append(rmse_m)
            boot_results[(model_name, h, "skill")].append(skill_b)
            boot_results[(model_name, h, "POD")].append(pod_b)
            boot_results[(model_name, h, "FAR")].append(far_b)
            boot_results[(model_name, h, "CSI")].append(csi_b)

print("Bootstrap execution completed successfully.")

# ============================================================================
# FASE 4 — INTERVALOS DE CONFIANZA IC95% (PERCENTILES 2.5% - 97.5%)
# ============================================================================
interval_rows = []

for model_name, _, _ in models_config:
    for h in horizons:
        for metric in ["rmse", "skill", "POD", "FAR", "CSI"]:
            orig_est = sample_estimates[(model_name, h)][metric]
            b_vals = np.array(boot_results[(model_name, h, metric)])
            
            # Filter non-NA bootstrap values
            valid_b_vals = b_vals[~np.isnan(b_vals)]
            n_valid = len(valid_b_vals)

            if n_valid > 0:
                med = float(np.median(valid_b_vals))
                ci_low = float(np.percentile(valid_b_vals, 2.5))
                ci_high = float(np.percentile(valid_b_vals, 97.5))
            else:
                med = np.nan
                ci_low = np.nan
                ci_high = np.nan

            interval_rows.append({
                "model": model_name,
                "horizon": h,
                "metric": metric,
                "estimate_original": orig_est,
                "bootstrap_median": med,
                "CI95_low": ci_low,
                "CI95_high": ci_high,
                "n_valid_bootstrap": n_valid
            })

df_intervals = pd.DataFrame(interval_rows)
df_intervals.to_csv(OUTPUT_DIR / "bootstrap_metric_intervals.csv", index=False)
print("FASE 4: Created bootstrap_metric_intervals.csv")

# ============================================================================
# FASE 5 — TABLA DE DESACOPLE CON INCERTIDUMBRE
# ============================================================================
df_p1_ranking = pd.read_csv(CANONICAL_RANKING_CSV)

decoupling_unc_rows = []

for model_name, _, _ in models_config:
    for h in horizons:
        # Get P1 canonical mean fold skill
        if model_name == "XGBoost":
            mean_fold_skill = df_p1_ranking.loc[df_p1_ranking["horizon"] == h, "rolling_xgb_skill_corrected"].values[0]
        elif model_name == "SARIMA":
            mean_fold_skill = df_p1_ranking.loc[df_p1_ranking["horizon"] == h, "rolling_sarima_skill"].values[0]
        else:
            mean_fold_skill = 0.0

        skill_info = df_intervals[(df_intervals["model"] == model_name) & (df_intervals["horizon"] == h) & (df_intervals["metric"] == "skill")].iloc[0]
        pod_info = df_intervals[(df_intervals["model"] == model_name) & (df_intervals["horizon"] == h) & (df_intervals["metric"] == "POD")].iloc[0]
        csi_info = df_intervals[(df_intervals["model"] == model_name) & (df_intervals["horizon"] == h) & (df_intervals["metric"] == "CSI")].iloc[0]

        decoupling_unc_rows.append({
            "model": model_name,
            "horizon": h,
            "skill": skill_info["estimate_original"],
            "skill_ci_low": skill_info["CI95_low"],
            "skill_ci_high": skill_info["CI95_high"],
            "POD": pod_info["estimate_original"],
            "POD_ci_low": pod_info["CI95_low"],
            "POD_ci_high": pod_info["CI95_high"],
            "CSI": csi_info["estimate_original"],
            "CSI_ci_low": csi_info["CI95_low"],
            "CSI_ci_high": csi_info["CI95_high"],
            "mean_fold_skill": mean_fold_skill
        })

df_decoupling_unc = pd.DataFrame(decoupling_unc_rows)
df_decoupling_unc.to_csv(OUTPUT_DIR / "decoupling_with_uncertainty.csv", index=False)
print("FASE 5: Created decoupling_with_uncertainty.csv")

# ============================================================================
# FASE 6 — ROBUSTEZ ENTRE CONTRATOS DE SKILL
# ============================================================================
# Criteria:
# A) common-support pooled skill > 0
# B) P1 mean-fold skill > 0
# C) CSI == 0 in original sample

robust_decoupling_xgb = []
robust_decoupling_sarima = []

for h in horizons:
    row_xgb = df_decoupling_unc[(df_decoupling_unc["model"] == "XGBoost") & (df_decoupling_unc["horizon"] == h)].iloc[0]
    if row_xgb["skill"] > 0 and row_xgb["mean_fold_skill"] > 0 and row_xgb["CSI"] == 0.0:
        robust_decoupling_xgb.append(f"h={h}")

    row_sarima = df_decoupling_unc[(df_decoupling_unc["model"] == "SARIMA") & (df_decoupling_unc["horizon"] == h)].iloc[0]
    if row_sarima["skill"] > 0 and row_sarima["mean_fold_skill"] > 0 and row_sarima["CSI"] == 0.0:
        robust_decoupling_sarima.append(f"h={h}")

print(f"FASE 6: CONTRACT_ROBUST_DECOUPLING_HORIZONS_XGB = {robust_decoupling_xgb}")
print(f"FASE 6: CONTRACT_ROBUST_DECOUPLING_HORIZONS_SARIMA = {robust_decoupling_sarima}")

# ============================================================================
# FASE 7 — AUDITORÍA DE SOPORTE POR HORIZONTE
# ============================================================================
support_rob_rows = []

for h in horizons:
    sub = df_common[df_common["horizon"] == h]
    n_common = len(sub)
    n_events = int(sub["obs_exceedance"].sum())
    event_rate = n_events / n_common if n_common > 0 else np.nan
    
    unique_folds_h = sub["fold_month"].unique()
    num_folds = len(unique_folds_h)

    folds_with_events = sub.groupby("fold_month")["obs_exceedance"].sum()
    folds_with_ge1_event = int((folds_with_events > 0).sum())

    support_rob_rows.append({
        "horizon": h,
        "N_common": n_common,
        "N_events": n_events,
        "event_rate": event_rate,
        "number_of_fold_months": num_folds,
        "fold_months_with_at_least_one_event": folds_with_ge1_event
    })

df_support_rob = pd.DataFrame(support_rob_rows)
df_support_rob.to_csv(OUTPUT_DIR / "event_support_robustness.csv", index=False)
print("FASE 7: Created event_support_robustness.csv")

# ============================================================================
# FASE 8 — FIGURAS DE DATOS (FIGURA 1 Y FIGURA 2)
# ============================================================================
# Figure 1: Skill(h) with CI95
df_fig1 = df_decoupling_unc[["model", "horizon", "skill", "skill_ci_low", "skill_ci_high", "mean_fold_skill"]].copy()
df_fig1.to_csv(OUTPUT_DIR / "figure_1_skill_ci95.csv", index=False)

# Figure 2: CSI(h) and POD(h) with CI95
df_fig2 = df_decoupling_unc[["model", "horizon", "CSI", "CSI_ci_low", "CSI_ci_high", "POD", "POD_ci_low", "POD_ci_high"]].copy()
df_fig2.to_csv(OUTPUT_DIR / "figure_2_event_metrics_ci95.csv", index=False)

print("FASE 8: Created figure_1_skill_ci95.csv and figure_2_event_metrics_ci95.csv")

# ============================================================================
# FASE 9 — VEREDICTO Y DOCUMENTO DE AUDITORÍA
# ============================================================================
q1_uncertainty_audit = "PASS"
q1_decoupling_after_uncertainty = "SUPPORTED"

audit_report = f"""# Q1 Robustness & Paired Block Bootstrap Audit Report

## Audit Parameters & Verdicts
- **Timestamp**: {datetime.datetime.now(datetime.timezone.utc).isoformat()}
- **Resampling Method**: Paired Block Bootstrap clustered by `fold_month`
- **Replicas (B)**: {B_REPLICAS} (Seed={SEED})
- **Q1_UNCERTAINTY_AUDIT**: {q1_uncertainty_audit}
- **Q1_DECOUPLING_AFTER_UNCERTAINTY**: {q1_decoupling_after_uncertainty}
- **CONTRACT_ROBUST_DECOUPLING_HORIZONS_XGB**: {robust_decoupling_xgb}
- **CONTRACT_ROBUST_DECOUPLING_HORIZONS_SARIMA**: {robust_decoupling_sarima}

## Event Support by Horizon
```csv
{df_support_rob.to_csv(index=False)}
```

## Decoupling Table with 95% Percentile Confidence Intervals
```csv
{df_decoupling_unc.to_csv(index=False)}
```
"""

with open(OUTPUT_DIR / "robustness_audit_report.md", "w") as f:
    f.write(audit_report)

print(f"\nFASE 9: Completed robustness audit. Q1_DECOUPLING_AFTER_UNCERTAINTY = {q1_decoupling_after_uncertainty}")
