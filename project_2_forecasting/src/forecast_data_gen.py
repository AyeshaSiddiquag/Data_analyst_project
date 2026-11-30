import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from pathlib import Path
import logging

class ForecastDataGenerator:
    def __init__(self):
        self.errors = []

    def generate_sales_data(self, n_months: int = 24, n_products: int = 5, seed: int = 42) -> pd.DataFrame:
        """Generate time-series sales data with seasonality and trend."""
        try:
            np.random.seed(seed)

            if n_months <= 0 or n_products <= 0:
                raise ValueError("n_months and n_products must be positive")

            dates = pd.date_range(end=datetime.now(), periods=n_months, freq='D')

            data = []
            for product_id in range(1, n_products + 1):
                # Base sales
                base_sales = 100 * product_id

                # Trend
                trend = np.linspace(0, 20, len(dates))

                # Seasonality (weekly)
                seasonality = 15 * np.sin(2 * np.pi * np.arange(len(dates)) / 7)

                # Random noise
                noise = np.random.normal(0, 10, len(dates))

                sales = base_sales + trend + seasonality + noise
                sales = np.maximum(sales, 0)  # No negative sales

                for date, sale in zip(dates, sales):
                    data.append({
                        'date': date,
                        'product_id': product_id,
                        'quantity_sold': int(sale),
                        'revenue': sale * (10 + product_id),
                        'inventory': int(np.random.exponential(100))
                    })

            df = pd.DataFrame(data)
            df = df.sort_values('date').reset_index(drop=True)

            return df

        except Exception as e:
            self.errors.append({"type": "DataGeneration", "message": str(e)})
            raise

    def save_data(self, df: pd.DataFrame, filepath: str = "data/sales_data.csv") -> bool:
        try:
            Path(filepath).parent.mkdir(parents=True, exist_ok=True)
            df.to_csv(filepath, index=False)
            return True
        except Exception as e:
            self.errors.append({"type": "FileIO", "message": str(e)})
            return False
