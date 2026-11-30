import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from pathlib import Path
import logging
from .error_handler import ErrorAnalyzer

class ABTestDataGenerator:
    def __init__(self, error_analyzer: ErrorAnalyzer = None):
        self.error_analyzer = error_analyzer or ErrorAnalyzer()
        self.logger = logging.getLogger(__name__)

    def generate_ab_test_data(self, n_records: int = 10000, start_date: str = "2024-01-01",
                              end_date: str = "2024-12-31", seed: int = 42) -> pd.DataFrame:
        """Generate synthetic A/B test data with error handling."""
        try:
            np.random.seed(seed)

            # Validate inputs
            if n_records <= 0:
                raise ValueError(f"n_records must be positive, got {n_records}")
            if n_records > 1000000:
                self.error_analyzer.log_error(
                    "DataSize", f"Large dataset requested: {n_records}",
                    {"n_records": n_records}, severity="WARNING"
                )

            start = pd.to_datetime(start_date)
            end = pd.to_datetime(end_date)

            if start >= end:
                raise ValueError(f"start_date must be before end_date: {start_date} >= {end_date}")

            # Generate base data
            dates = pd.date_range(start, end, periods=n_records)

            df = pd.DataFrame({
                'user_id': np.arange(1, n_records + 1),
                'timestamp': dates,
                'variant': np.random.choice(['control', 'treatment'], n_records, p=[0.5, 0.5]),
                'converted': np.random.binomial(1, 0.08, n_records),  # 8% conversion
                'revenue': np.random.exponential(25, n_records),
                'session_duration': np.random.exponential(300, n_records)
            })

            # Add treatment effect
            treatment_mask = df['variant'] == 'treatment'
            df.loc[treatment_mask, 'converted'] = np.random.binomial(1, 0.12, treatment_mask.sum())  # 12% conversion
            df.loc[treatment_mask, 'revenue'] = df.loc[treatment_mask, 'revenue'] * 1.15  # 15% uplift

            # Validate generated data
            self._validate_dataframe(df)

            self.logger.info(f"Generated {len(df)} A/B test records")
            return df

        except ValueError as e:
            self.error_analyzer.log_error("DataGeneration", str(e), {"n_records": n_records})
            raise
        except Exception as e:
            self.error_analyzer.log_error("UnexpectedError", str(e),
                                         {"method": "generate_ab_test_data"})
            raise

    def _validate_dataframe(self, df: pd.DataFrame):
        """Validate generated dataframe."""
        try:
            # Check for nulls
            null_counts = df.isnull().sum()
            if null_counts.any():
                null_info = null_counts[null_counts > 0].to_dict()
                self.error_analyzer.log_error("DataQuality", "Null values found",
                                             {"null_counts": null_info}, severity="WARNING")

            # Check data types
            if df['converted'].dtype != 'int64':
                raise TypeError(f"converted column should be int64, got {df['converted'].dtype}")

            # Check value ranges
            if (df['revenue'] < 0).any():
                self.error_analyzer.log_error("DataQuality", "Negative revenue values found",
                                             {"count": (df['revenue'] < 0).sum()}, severity="WARNING")

            if not set(df['variant'].unique()).issubset({'control', 'treatment'}):
                raise ValueError(f"Invalid variant values: {df['variant'].unique()}")

        except Exception as e:
            self.error_analyzer.log_error("Validation", str(e))
            raise

    def save_data(self, df: pd.DataFrame, filepath: str = "data/ab_test_data.csv") -> bool:
        """Save dataframe to CSV with error handling."""
        try:
            Path(filepath).parent.mkdir(parents=True, exist_ok=True)
            df.to_csv(filepath, index=False)
            self.logger.info(f"Data saved to {filepath}")
            return True
        except IOError as e:
            self.error_analyzer.log_error("FileIO", f"Failed to save data: {str(e)}",
                                         {"filepath": filepath})
            return False

    def load_data(self, filepath: str) -> pd.DataFrame:
        """Load data from CSV with error handling."""
        try:
            if not Path(filepath).exists():
                raise FileNotFoundError(f"File not found: {filepath}")

            df = pd.read_csv(filepath)
            df['timestamp'] = pd.to_datetime(df['timestamp'])
            self.logger.info(f"Loaded {len(df)} records from {filepath}")
            return df

        except FileNotFoundError as e:
            self.error_analyzer.log_error("FileNotFound", str(e), {"filepath": filepath})
            raise
        except Exception as e:
            self.error_analyzer.log_error("DataLoad", str(e), {"filepath": filepath})
            raise
