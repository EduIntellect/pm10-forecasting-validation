# Q1 Exceedance Evaluation Protocol Notes

## Protocol Parameters
- **Regulatory Threshold**: PM10 > 50 µg/m³ (strictly enforced).
- **Evaluation Period**: 2020-01-01 to 2023-12-31 (monthly rolling-origin folds).
- **Initial Training Window**: 2017-01-01 to 2019-12-31.
- **Horizons**: h = 1 to 7 days.
- **Models**:
  - XGBoost (retrained monthly, target boundary controlled: target_date_h <= train_end).
  - SARIMA (fitted on initial train, updated via append(..., refit=False) per fold/origin).
  - Persistence Baseline (y_t = PM10 observation at origin_date).

## Methodological Integrity & Anti-Leakage Controls
1. Target boundary control strictly enforced (`target_date_h <= train_end`).
2. Persistence baseline uses $y_t$ (current observation at origin date).
3. Metric calculations preserve zero denominators as `NA` without zero-imputation.
4. Threshold fixed *a priori* at 50 µg/m³; no model calibration or post-hoc threshold optimization performed.
5. Rule status: `HSTAR_EXCEEDANCE_RULE_STATUS = NOT_PRE_SPECIFIED`. No post-hoc rule invented for $H^*_{	ext{exceedance}}$.


## Regulatory Framework Note
- **Threshold Analyzed**: PM10 > 50 µg/m³.
- **Regulatory Context**: Corresponds directly to the 24-hour PM10 limit set by European Union air quality standards (Directive 2008/50/EC) and national regulations applicable throughout the study period (2017–2023).
- **Threshold Integrity**: Evaluated strictly at 50 µg/m³; no lower or alternative thresholds (e.g. 45 µg/m³) were introduced or post-calibrated.
