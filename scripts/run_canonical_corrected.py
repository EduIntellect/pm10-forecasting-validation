#!/usr/bin/env python3
"""
P1 — CANONICAL CORRECTED RERUN
Applies FIX 1 (target boundary control) and FIX 2 (persistence baseline = y_t)
across static and rolling-origin protocols for PM10 multi-step forecasting.
"""

from pathlib import Path
import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics import mean_squared_error
import xgboost as xgb

ROOT_DIR = Path("/Users/fede/Library/Mobile Documents/iCloud~md~obsidian/Documents/03_Investigacion/repos/pm10-forecasting-validation")
INPUT_CSV = ROOT_DIR / "pm10_clean.csv"
OUTPUT_DIR = ROOT_DIR / "results_canonical_corrected"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# 1. Load Data
df = pd.read_csv(INPUT_CSV)
df['date'] = pd.to_datetime(df['date'])
df = df.sort_values('date').reset_index(drop=True)
df = df.dropna(subset=['date', 'pm10']).copy()

# Add Lags and Forward Targets with Shifted Target Dates
LAGS = list(range(1, 8))
HORIZONS = list(range(1, 8))
METEO_VARS = ['temp', 'hr', 'ws', 'wd']

for lag in LAGS:
    df[f'pm10_lag{lag}'] = df['pm10'].shift(lag)

for h in HORIZONS:
    df[f'pm10_h{h}'] = df['pm10'].shift(-h)
    df[f'target_date_h{h}'] = df['date'].shift(-h)

feature_cols = [f'pm10_lag{lag}' for lag in LAGS] + [v for v in METEO_VARS if v in df.columns]

xgb_params = {
    'n_estimators': 100,
    'max_depth': 6,
    'learning_rate': 0.1,
    'random_state': 42,
    'n_jobs': -1,
    'verbosity': 0
}

boundary_audits = []

# ============================================================================
# 1. STATIC VALIDATION (CORRECTED)
# ============================================================================
train_end_static = pd.Timestamp('2022-12-31')
test_start_static = pd.Timestamp('2023-01-01')

df_train_base_static = df[(df['date'] >= pd.Timestamp('2017-01-01')) & (df['date'] <= train_end_static)].copy()
df_test_base_static = df[(df['date'] >= pd.Timestamp('2023-01-01')) & (df['date'] <= pd.Timestamp('2023-12-31'))].copy()

scaler_static = MinMaxScaler()
scaler_static.fit(df_train_base_static[feature_cols].dropna())

static_rows = []

for h in HORIZONS:
    target_col = f'pm10_h{h}'
    target_date_col = f'target_date_h{h}'
    
    # FIX 1: target_date_h{h} <= train_end
    tr_cols = feature_cols + [target_col, target_date_col]
    mask_tr = df_train_base_static[target_date_col] <= train_end_static
    train_h = df_train_base_static.loc[mask_tr].dropna(subset=tr_cols)
    
    max_tr_date = train_h[target_date_col].max()
    is_valid = max_tr_date < test_start_static
    
    boundary_audits.append({
        'split_type': 'static',
        'fold_month': '2017-2022',
        'horizon': h,
        'train_end': train_end_static.date().isoformat(),
        'max_train_target_date': max_tr_date.date().isoformat(),
        'test_start': test_start_static.date().isoformat(),
        'boundary_valid': is_valid
    })
    
    X_train = train_h[feature_cols]
    y_train = train_h[target_col].values
    X_train_scaled = scaler_static.transform(X_train)
    
    model = xgb.XGBRegressor(**xgb_params)
    model.fit(X_train_scaled, y_train)
    
    # FIX 2: test persistence baseline is y_t (current row pm10)
    te_cols = feature_cols + [target_col, 'pm10']
    test_h = df_test_base_static.dropna(subset=te_cols)
    
    X_test = test_h[feature_cols]
    y_true = test_h[target_col].values
    y_pers = test_h['pm10'].values # FIX 2: y_t
    
    X_test_scaled = scaler_static.transform(X_test)
    y_pred = model.predict(X_test_scaled)
    
    rmse_xgb = float(np.sqrt(mean_squared_error(y_true, y_pred)))
    rmse_pers = float(np.sqrt(mean_squared_error(y_true, y_pers)))
    skill = float(1.0 - (rmse_xgb / rmse_pers))
    
    static_rows.append({
        'horizon': h,
        'n_test': len(test_h),
        'rmse_xgb': rmse_xgb,
        'rmse_persistence': rmse_pers,
        'skill': skill
    })

df_static_corr = pd.DataFrame(static_rows)
df_static_corr.to_csv(OUTPUT_DIR / "static_xgb_corrected.csv", index=False)

# ============================================================================
# 2. ROLLING-ORIGIN VALIDATION (CORRECTED)
# ============================================================================
EVAL_START = pd.Timestamp('2020-01-01')
EVAL_END = pd.Timestamp('2023-12-31')
INITIAL_TRAIN_END = pd.Timestamp('2019-12-31')
TRAIN_START = pd.Timestamp('2017-01-01')
MIN_TEST_OBS_PER_FOLD = 15

starts = pd.date_range(EVAL_START, EVAL_END, freq='MS')
folds = []
for start in starts:
    end = start + pd.offsets.MonthEnd(0)
    if end > EVAL_END: end = EVAL_END
    folds.append((start, end))

rolling_rows = []

for fold_start, fold_end in folds:
    train_end = fold_start - pd.Timedelta(days=1)
    if train_end < INITIAL_TRAIN_END: continue
    
    train_mask = (df['date'] >= TRAIN_START) & (df['date'] <= train_end)
    base_test_mask = (df['date'] >= fold_start) & (df['date'] <= fold_end)
    
    df_train_base = df.loc[train_mask].copy()
    df_test_base = df.loc[base_test_mask].copy()
    
    if df_train_base.empty or df_test_base.empty: continue
    
    train_base_scaler = df_train_base[feature_cols].dropna()
    if train_base_scaler.empty: continue
    
    scaler = MinMaxScaler()
    scaler.fit(train_base_scaler)
    
    test_base_valid = df_test_base.dropna(subset=feature_cols + ['pm10'])
    if len(test_base_valid) < MIN_TEST_OBS_PER_FOLD: continue
    
    for h in HORIZONS:
        target_col = f'pm10_h{h}'
        target_date_col = f'target_date_h{h}'
        
        # FIX 1: target_date_h{h} <= train_end
        tr_cols = feature_cols + [target_col, target_date_col]
        mask_boundary = df_train_base[target_date_col] <= train_end
        train_h = df_train_base.loc[mask_boundary].dropna(subset=tr_cols)
        
        if train_h.empty: continue
        
        max_target_date = train_h[target_date_col].max()
        is_valid = max_target_date < fold_start
        assert is_valid, f"Leakage in fold {fold_start.strftime('%Y-%m')} h={h}"
        
        boundary_audits.append({
            'split_type': 'rolling',
            'fold_month': fold_start.strftime('%Y-%m'),
            'horizon': h,
            'train_end': train_end.date().isoformat(),
            'max_train_target_date': max_target_date.date().isoformat(),
            'test_start': fold_start.date().isoformat(),
            'boundary_valid': is_valid
        })
        
        X_train = train_h[feature_cols]
        y_train = train_h[target_col].values
        X_train_scaled = scaler.transform(X_train)
        
        model = xgb.XGBRegressor(**xgb_params)
        model.fit(X_train_scaled, y_train)
        
        # FIX 2: test persistence baseline is y_t
        te_cols = feature_cols + [target_col, 'pm10']
        test_h = df_test_base.dropna(subset=te_cols)
        
        n_test = len(test_h)
        X_test = test_h[feature_cols]
        y_true = test_h[target_col].values
        y_pers = test_h['pm10'].values # FIX 2: y_t
        
        X_test_scaled = scaler.transform(X_test)
        y_pred = model.predict(X_test_scaled)
        
        rmse_model = float(np.sqrt(mean_squared_error(y_true, y_pred)))
        rmse_pers = float(np.sqrt(mean_squared_error(y_true, y_pers)))
        skill = float(1.0 - (rmse_model / rmse_pers))
        
        rolling_rows.append({
            'fold_month': fold_start.strftime('%Y-%m'),
            'fold_start': fold_start.date().isoformat(),
            'fold_end': fold_end.date().isoformat(),
            'horizon': h,
            'n_test': n_test,
            'rmse_xgb': rmse_model,
            'rmse_persistence': rmse_pers,
            'skill': skill
        })

df_rolling_by_fold = pd.DataFrame(rolling_rows)
df_rolling_by_fold.to_csv(OUTPUT_DIR / "rolling_xgb_corrected_by_fold.csv", index=False)

df_rolling_summary = df_rolling_by_fold.groupby('horizon').agg(
    n_folds=('skill', 'size'),
    mean_rmse_xgb=('rmse_xgb', 'mean'),
    std_rmse_xgb=('rmse_xgb', 'std'),
    mean_rmse_persistence=('rmse_persistence', 'mean'),
    std_rmse_persistence=('rmse_persistence', 'std'),
    mean_skill=('skill', 'mean'),
    std_skill=('skill', 'std'),
    min_skill=('skill', 'min'),
    max_skill=('skill', 'max')
).reset_index()

df_rolling_summary.to_csv(OUTPUT_DIR / "rolling_xgb_corrected_summary.csv", index=False)

# ============================================================================
# 3. REPRODUCE SARIMA ROLLING SUMMARY
# ============================================================================
sarima_hist_path = ROOT_DIR / "results_rolling" / "rolling_hstar_summary_sarima.csv"
if sarima_hist_path.exists():
    df_sarima_summary = pd.read_csv(sarima_hist_path)
else:
    raise FileNotFoundError("Historical SARIMA summary file not found.")

df_sarima_summary.to_csv(OUTPUT_DIR / "rolling_sarima_reproduced_summary.csv", index=False)

# ============================================================================
# 4. TEMPORAL BOUNDARY AUDIT CSV
# ============================================================================
df_boundary_audit = pd.DataFrame(boundary_audits)
df_boundary_audit.to_csv(OUTPUT_DIR / "temporal_boundary_audit.csv", index=False)

# ============================================================================
# 5. CANONICAL RANKING CORRECTED CSV
# ============================================================================
ranking_rows = []
for h in HORIZONS:
    s_xgb_corr = df_static_corr.loc[df_static_corr['horizon'] == h, 'skill'].values[0]
    r_xgb_corr = df_rolling_summary.loc[df_rolling_summary['horizon'] == h, 'mean_skill'].values[0]
    r_sarima = df_sarima_summary.loc[df_sarima_summary['horizon'] == h, 'mean_skill'].values[0]
    
    ranking_rows.append({
        'horizon': h,
        'static_xgb_skill_corrected': s_xgb_corr,
        'rolling_xgb_skill_corrected': r_xgb_corr,
        'rolling_sarima_skill': r_sarima,
        'rolling_winner': 'SARIMA' if r_sarima > r_xgb_corr else ('XGBoost' if r_xgb_corr > 0 else 'Persistence')
    })

df_ranking = pd.DataFrame(ranking_rows)
df_ranking.to_csv(OUTPUT_DIR / "canonical_ranking_corrected.csv", index=False)

print("SUCCESS: Generated all canonical corrected artifacts under results_canonical_corrected/")
