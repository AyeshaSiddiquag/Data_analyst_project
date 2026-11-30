import pandas as pd
import numpy as np
from statsmodels.tsa.arima.model import ARIMA
from sklearn.metrics import mean_squared_error, mean_absolute_error, mean_absolute_percentage_error
import logging

class SalesForecaster:
    def __init__(self):
        self.errors = []
        self.models = {}
        self.forecasts = {}

    def build_arima_forecast(self, df: pd.DataFrame, product_id: int, order: tuple = (1, 1, 1),
                            forecast_periods: int = 30) -> dict:
        """Build ARIMA model and forecast."""
        try:
            if df.empty:
                raise ValueError("DataFrame is empty")

            # Filter product data
            product_data = df[df['product_id'] == product_id].copy()
            if len(product_data) < 10:
                raise ValueError(f"Insufficient data for product {product_id}")

            # Time series
            ts = product_data.set_index('date')['quantity_sold'].asfreq('D', fill_value=product_data['quantity_sold'].mean())

            # Fit ARIMA
            model = ARIMA(ts, order=order)
            fitted_model = model.fit()

            # Forecast
            forecast = fitted_model.get_forecast(steps=forecast_periods)
            forecast_df = forecast.conf_int(alpha=0.05)
            forecast_df['forecast'] = forecast.predicted_mean

            # Store results
            self.models[product_id] = {
                'model': fitted_model,
                'aic': fitted_model.aic,
                'bic': fitted_model.bic
            }

            self.forecasts[product_id] = forecast_df

            return {
                'product_id': product_id,
                'aic': fitted_model.aic,
                'bic': fitted_model.bic,
                'forecast_df': forecast_df
            }

        except Exception as e:
            self.errors.append({"type": "ForecastingError", "product": product_id, "message": str(e)})
            raise

    def evaluate_forecast(self, actual: pd.Series, predicted: pd.Series) -> dict:
        """Evaluate forecast accuracy."""
        try:
            if len(actual) != len(predicted):
                raise ValueError(f"Length mismatch: {len(actual)} vs {len(predicted)}")

            mse = mean_squared_error(actual, predicted)
            rmse = np.sqrt(mse)
            mae = mean_absolute_error(actual, predicted)
            mape = mean_absolute_percentage_error(actual, predicted)

            return {
                'rmse': rmse,
                'mae': mae,
                'mape': mape,
                'mse': mse
            }

        except Exception as e:
            self.errors.append({"type": "EvaluationError", "message": str(e)})
            raise

    def inventory_optimization(self, df: pd.DataFrame, safety_stock_factor: float = 1.5) -> pd.DataFrame:
        """Calculate optimal inventory levels."""
        try:
            if df.empty:
                raise ValueError("DataFrame is empty")

            if safety_stock_factor <= 0:
                raise ValueError("safety_stock_factor must be positive")

            # Group by product
            inventory_opt = []
            for product_id in df['product_id'].unique():
                product_data = df[df['product_id'] == product_id]

                avg_demand = product_data['quantity_sold'].mean()
                std_demand = product_data['quantity_sold'].std()
                lead_time = 7  # days

                # Safety stock
                safety_stock = safety_stock_factor * std_demand * np.sqrt(lead_time)

                # Reorder point
                reorder_point = avg_demand * lead_time + safety_stock

                # Economic order quantity (simplified)
                eoq = np.sqrt((2 * avg_demand * 10) / 0.5)  # ordering cost=10, holding cost=0.5

                inventory_opt.append({
                    'product_id': product_id,
                    'avg_daily_demand': avg_demand,
                    'std_daily_demand': std_demand,
                    'safety_stock': safety_stock,
                    'reorder_point': reorder_point,
                    'economic_order_quantity': eoq
                })

            return pd.DataFrame(inventory_opt)

        except Exception as e:
            self.errors.append({"type": "InventoryError", "message": str(e)})
            raise
