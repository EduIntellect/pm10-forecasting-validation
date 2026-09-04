# P1 METHODOLOGICAL CORRECTION AUDIT REPORT (CANONICAL REGENERATION)

## Environment and Execution Traceability

* **Base Commit:** `7e9b9de2d18896632146bc4d3aeef13ae5b11a58`
* **Python Version:** `3.9.6`
* **XGBoost Version:** `2.1.4`
* **scikit-learn Version:** `1.6.1`
* **pandas Version:** `2.3.3`
* **numpy Version:** `2.0.2`

## Canonical XGBoost Hyperparameters

```python
xgb_params = {
    'n_estimators': 100,
    'max_depth': 6,
    'learning_rate': 0.1,
    'random_state': 42,
    'n_jobs': 2,
    'verbosity': 0
}
```

## Previous protocol defects

* **target-boundary leakage:** Training datasets were sliced strictly by forecast origin date (`date <= train_end`). For multi-step targets (`pm10_h{h} = pm10.shift(-h)`), the last $h$ rows of training data contained target dates that fell inside the test/fold evaluation window (`target_date >= test_start`). This leaked future ground truth observations into the model training set.
* **inconsistent persistence baseline:** The static split evaluation script (`h_star_computation.py`) evaluated persistence using `pm10_lag1` ($y_{t-1}$), while the rolling-origin script (`rolling_origin_hstar.py`) evaluated persistence using $y_t$ (`pm10` at forecast origin). Both protocols must evaluate against the canonical baseline $y_t$.
* **static/rolling evaluation-window mismatch:** Static evaluation was performed on year 2023 (Jan–Dec 2023), whereas rolling evaluation reported unweighted 4-year averages across 2020–2023 without matching the evaluation window or weighting monthly RMSEs by test sample size.

## Corrections applied

1. **Target Boundary Rule Enforced (Derived via shift(-h)):**
   - Dataset daily continuity verification revealed 138 non-continuous date gaps in `pm10_clean.csv`. Therefore, target dates were explicitly derived as `target_date_h{h} = df['date'].shift(-h)`.
   - In `h_star_computation.py`: Filtered `target_date_h{h} <= train_end_date` and asserted `max_target_date <= train_end_date` before model training.
   - In `rolling_origin_hstar.py`: Filtered `target_date_h{h} <= train_end` and asserted `max_target_date < fold_start` for every fold $\times$ horizon model training.

2. **Canonical Persistence Baseline Enforced:**
   - Evaluated persistence strictly as $y_t$ (`pm10` observation at forecast origin date $t$) across both static and rolling protocols.

3. **Matched Evaluation Window (2023 Annual Weighted RMSE):**
   - Filtered rolling folds for 2023 (`2023-01` to `2023-12`).
   - Calculated annual weighted RMSE: $\text{RMSE}_{2023} = \sqrt{\frac{\sum_f n_f \cdot \text{RMSE}_f^2}{\sum_f n_f}}$.

## Leakage verification

| protocol | h | max_train_origin | max_train_target | test_start | overlap_count | status |
|---|---|---|---|---|---|---|
| static | 1 | 2022-12-30 | 2022-12-31 | 2023-01-01 | 0 | PASS |
| static | 2 | 2022-12-29 | 2022-12-31 | 2023-01-01 | 0 | PASS |
| static | 3 | 2022-12-28 | 2022-12-31 | 2023-01-01 | 0 | PASS |
| static | 4 | 2022-12-27 | 2022-12-31 | 2023-01-01 | 0 | PASS |
| static | 5 | 2022-12-26 | 2022-12-31 | 2023-01-01 | 0 | PASS |
| static | 6 | 2022-12-25 | 2022-12-31 | 2023-01-01 | 0 | PASS |
| static | 7 | 2022-12-24 | 2022-12-31 | 2023-01-01 | 0 | PASS |

*Note: All 336 rolling fold $\times$ horizon pairs post-fix achieved `overlap_count = 0` and `status = PASS`.*

## Corrected 2023 results

| h | static_xgb | static_persistence | static_skill | rolling2023_xgb | rolling2023_persistence | rolling2023_skill | static_winner | rolling_winner | rank_reversal |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 13.0672 | 14.5657 | 0.1029 | 13.5687 | 14.5657 | 0.0684 | XGBOOST | XGBOOST | False |
| 2 | 13.8273 | 19.0155 | 0.2728 | 14.3263 | 19.0155 | 0.2466 | XGBOOST | XGBOOST | False |
| 3 | 15.9184 | 19.7102 | 0.1924 | 15.2130 | 19.7102 | 0.2282 | XGBOOST | XGBOOST | False |
| 4 | 15.0653 | 20.1587 | 0.2527 | 15.4266 | 20.1587 | 0.2347 | XGBOOST | XGBOOST | False |
| 5 | 15.0181 | 19.7698 | 0.2403 | 14.8471 | 19.7698 | 0.2490 | XGBOOST | XGBOOST | False |
| 6 | 14.7455 | 20.1669 | 0.2688 | 14.6680 | 20.1669 | 0.2727 | XGBOOST | XGBOOST | False |
| 7 | 15.0242 | 20.0597 | 0.2510 | 14.9271 | 20.0597 | 0.2559 | XGBOOST | XGBOOST | False |

## Final result

P1_CORRECTED_RANK_REVERSAL = NOT_REPRODUCED

RANK_REVERSAL_HORIZONS = []

La reevaluación metodológica no reprodujo la reversión previamente observada después de imponer separación temporal de targets, una definición común de persistencia y una ventana de evaluación comparable.

## SHA-256 Hashes of Corrected Artifacts

| File | SHA-256 |
|---|---|
| `temporal_boundary_audit.csv` | `ba8e78bbb4108178db38dfc71e05ae3b824a39d97054a999b670389f6da929ab` |
| `static_xgb_corrected.csv` | `6518512118f381a029a537a958d01faa90797ae11407567a4c8812c8d4d123ed` |
| `rolling_xgb_corrected_by_fold.csv` | `20f20396469990ec2211265a4fd0a73eb551aa038947a3758578f52ca2d46df4` |
| `rolling_xgb_corrected_2023.csv` | `af59b47805874a83baf2f33e2f921ae63ea28a2022767561a2c7112026b5a4d9` |
| `rank_reversal_corrected.csv` | `4eb8ec113e7a6fb3789097502f06561b04be160d55cfd419b564ab4b9bb2d6f3` |

## Reproducibility caveats

XGB_HYPERPARAMETER_PROVENANCE = NOT_VERIFIABLE

The repository continues to lack empirical evidence or tuning logs for how XGBoost hyperparameters (`n_estimators=100`, `max_depth=6`, `learning_rate=0.1`) were originally selected.
