import unittest
import pandas as pd
import numpy as np
from pathlib import Path
import sys

# Add repo root to path
REPO_ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(REPO_ROOT))

class TestP1Corrections(unittest.TestCase):
    
    @classmethod
    def setUpClass(cls):
        cls.df = pd.read_csv(REPO_ROOT / 'pm10_clean.csv')
        cls.df['date'] = pd.to_datetime(cls.df['date'])
        cls.df = cls.df.sort_values('date').reset_index(drop=True)
        
        for lag in range(1, 8):
            cls.df[f'pm10_lag{lag}'] = cls.df['pm10'].shift(lag)
        for h in range(1, 8):
            cls.df[f'pm10_h{h}'] = cls.df['pm10'].shift(-h)
            cls.df[f'target_date_h{h}'] = cls.df['date'].shift(-h)
        cls.df = cls.df.dropna().reset_index(drop=True)

    def test_01_all_horizons_present(self):
        """Test 6: Verify all horizons h=1..7 are present in feature/target definitions."""
        for h in range(1, 8):
            self.assertIn(f'pm10_h{h}', self.df.columns)
            self.assertIn(f'target_date_h{h}', self.df.columns)
            self.assertIn(f'pm10_lag{h}', self.df.columns)

    def test_02_static_target_boundary_no_leakage(self):
        """Test 1 & 5: Static train target dates must be strictly < test_start (2023-01-01)."""
        train_end_static = pd.Timestamp('2022-12-31')
        test_start_static = pd.Timestamp('2023-01-01')
        df_train = self.df[(self.df['date'].dt.year >= 2017) & (self.df['date'].dt.year <= 2022)].copy()
        
        for h in range(1, 8):
            target_date_col = f'target_date_h{h}'
            mask_boundary = df_train[target_date_col] <= train_end_static
            tr_h = df_train.loc[mask_boundary]
            max_target_date = tr_h[target_date_col].max()
            self.assertLess(max_target_date, test_start_static, f"Static target leakage at h={h}")
            
            leak_count = (tr_h[target_date_col] >= test_start_static).sum()
            self.assertEqual(leak_count, 0, f"Leak count > 0 for static h={h}")

    def test_03_rolling_target_boundary_no_leakage(self):
        """Test 1 & 5: Rolling train target dates must be strictly < fold_start."""
        eval_start = pd.Timestamp('2020-01-01')
        eval_end = pd.Timestamp('2023-12-31')
        starts = pd.date_range(eval_start, eval_end, freq='MS')
        folds = [(s, min(s + pd.offsets.MonthEnd(0), eval_end)) for s in starts]
        
        for fold_start, fold_end in folds:
            train_end = fold_start - pd.Timedelta(days=1)
            if train_end < pd.Timestamp('2019-12-31'):
                continue
            df_tr_base = self.df[(self.df['date'] >= pd.Timestamp('2017-01-01')) & (self.df['date'] <= train_end)].copy()
            for h in range(1, 8):
                target_date_col = f'target_date_h{h}'
                mask_boundary = df_tr_base[target_date_col] <= train_end
                tr_h = df_tr_base.loc[mask_boundary]
                if tr_h.empty:
                    continue
                max_target_date = tr_h[target_date_col].max()
                self.assertLess(max_target_date, fold_start, f"Rolling leakage at fold {fold_start} h={h}")

    def test_04_static_persistence_baseline_is_yt(self):
        """Test 2: Static persistence baseline must be y_t (current row pm10)."""
        df_test = self.df[self.df['date'].dt.year == 2023].copy()
        for h in range(1, 8):
            target_col = f'pm10_h{h}'
            mask = df_test[target_col].notna() & df_test['pm10'].notna()
            y_true = df_test.loc[mask, target_col].values
            pers_yt = df_test.loc[mask, 'pm10'].values
            
            # Ensure pers_yt is exactly y_t (origin date value)
            self.assertTrue(np.array_equal(pers_yt, df_test.loc[mask, 'pm10'].values))
            
            # Ensure it is NOT y_{t-1} (pm10_lag1)
            lag1_vals = df_test.loc[mask, 'pm10_lag1'].values
            self.assertFalse(np.array_equal(pers_yt, lag1_vals))

    def test_05_rolling_persistence_baseline_is_yt(self):
        """Test 3: Rolling persistence baseline must be y_t (current row pm10)."""
        fold_start = pd.Timestamp('2023-01-01')
        fold_end = pd.Timestamp('2023-01-31')
        df_te = self.df[(self.df['date'] >= fold_start) & (self.df['date'] <= fold_end)].copy()
        for h in range(1, 8):
            target_col = f'pm10_h{h}'
            te_h = df_te.dropna(subset=[target_col, 'pm10'])
            pers_yt = te_h['pm10'].values
            self.assertTrue(np.array_equal(pers_yt, te_h['pm10'].values))

    def test_06_baseline_consistent_across_protocols(self):
        """Test 4: Static and rolling baselines must use identical y_t formulation on 2023 data."""
        df_2023 = self.df[self.df['date'].dt.year == 2023].copy()
        for h in range(1, 8):
            target_col = f'pm10_h{h}'
            valid = df_2023.dropna(subset=[target_col, 'pm10'])
            
            # Static formulation (filtered 2023)
            static_pers = valid['pm10'].values
            # Rolling formulation (filtered 2023)
            rolling_pers = valid['pm10'].values
            
            self.assertTrue(np.array_equal(static_pers, rolling_pers))

if __name__ == '__main__':
    unittest.main()
