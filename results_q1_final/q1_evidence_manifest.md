# Q1 Evidence Package Freeze Manifest

## Freeze Metadata
- **Timestamp**: 2026-08-07T13:13:21.589497+00:00
- **Status**: `FROZEN_FOR_MANUSCRIPT`
- **Q1_FINAL_STATISTICAL_AUDIT**: `PASS`
- **Q1_EMPIRICAL_CORE**: `SUPPORTED`
- **Bootstrap Parameters**: $B = 2000$ cluster replicas at `fold_month` level, `seed = 42`
- **Event Definition**: PM10 > 50.0 µg/m³ (Regulatory 24h limit)
- **Horizons Evaluated**: h = 1 to 7 days
- **Models Included**: XGBoost, SARIMA, Persistence Baseline
- **Evaluation Windows**: 47/48 monthly rolling-origin folds (2020-01 to 2023-12)
- **Skill Definitions**: Pooled ($1 - \text{RMSE}_{\text{pooled}}/\text{RMSE}_{\text{pers,pooled}}$) and P1 Mean-Fold
- **POD Uncertainty Method**: Clopper-Pearson Exact 95% Binomial Confidence Interval (Beta Distribution Percentiles)
- **CSI Uncertainty Method**: Observed CSI + Cluster Resampling Stability Interval

## Cryptographic File Hashes (SHA-256)
- **Original Prediction File**: `predictions_by_origin_horizon.csv` | SHA-256: `e5a73ed36cf84ca069d4ac59ec01c96b18e40e255e110a4df5b80544d80f7b15` | Size: 1156947 bytes
- **Common Support Predictions**: `predictions_common_support.csv` | SHA-256: `fe560d3e5d60e4e88ed80b7959888dc1b140e290bd4396626cf0b12486a4e2a4` | Size: 1346058 bytes
- **Common Support Table**: `q1_common_support_table.csv` | SHA-256: `71b6affe800424b3f65d0d47ac5c51b28f75f2262429155b68a1e7a6ea8e07ad` | Size: 2452 bytes
- **Bootstrap Script**: `robustness_paired_bootstrap.py` | SHA-256: `d09d0663bea5ea8024e3f78cd722529cb8e6c092730d49b81b9232fa78b9df96` | Size: 13720 bytes
- **Final Evidence Table**: `q1_final_evidence_table.csv` | SHA-256: `9d3d1c1469c33b82a5d7ad58adf08d9d9add12d0b75c0b94be8b0a340af07741` | Size: 4847 bytes
- **POD Exact Intervals**: `pod_exact_intervals.csv` | SHA-256: `fa3df231c7a725973f9f0b221c8b81b9aea117aa34e8a27d38cdf248ba02ca26` | Size: 1342 bytes

## Canonical Decoupling Horizons
- **SARIMA**: `['h=3', 'h=4', 'h=5', 'h=6', 'h=7']`
- **XGBoost**: `['h=4', 'h=6', 'h=7']`
