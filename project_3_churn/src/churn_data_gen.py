import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from pathlib import Path

class ChurnDataGenerator:
    def __init__(self):
        self.errors = []

    def generate_customer_data(self, n_customers: int = 2000, seed: int = 42) -> pd.DataFrame:
        """Generate customer data with churn labels."""
        try:
            np.random.seed(seed)

            if n_customers <= 0:
                raise ValueError("n_customers must be positive")

            # Customer demographics
            customer_ids = np.arange(1, n_customers + 1)
            tenure_months = np.random.exponential(12, n_customers)
            monthly_charges = np.random.lognormal(4, 0.7, n_customers)
            total_charges = tenure_months * monthly_charges

            # Service usage
            internet_service = np.random.choice(['Fiber optic', 'DSL', 'No'], n_customers)
            phone_service = np.random.choice(['Yes', 'No'], n_customers)
            online_security = np.random.choice(['Yes', 'No'], n_customers)
            streaming_tv = np.random.choice(['Yes', 'No'], n_customers)

            # Satisfaction
            satisfaction_score = np.random.randint(1, 10, n_customers)
            contract_length = np.random.choice(['Month-to-month', '1 year', '2 year'], n_customers)

            # Churn (higher tenure, lower charges, services = less churn)
            churn_prob = (0.5 - 0.3 * (tenure_months / tenure_months.max()) +
                         0.4 * (monthly_charges / monthly_charges.max()) -
                         0.1 * (satisfaction_score / 10))
            churn_prob = np.clip(churn_prob, 0.1, 0.9)
            churned = np.random.binomial(1, churn_prob)

            df = pd.DataFrame({
                'customer_id': customer_ids,
                'tenure_months': tenure_months,
                'monthly_charges': monthly_charges,
                'total_charges': total_charges,
                'internet_service': internet_service,
                'phone_service': phone_service,
                'online_security': online_security,
                'streaming_tv': streaming_tv,
                'satisfaction_score': satisfaction_score,
                'contract_type': contract_length,
                'churned': churned
            })

            return df

        except Exception as e:
            self.errors.append({"type": "DataGeneration", "message": str(e)})
            raise

    def save_data(self, df: pd.DataFrame, filepath: str = "data/customer_data.csv") -> bool:
        try:
            Path(filepath).parent.mkdir(parents=True, exist_ok=True)
            df.to_csv(filepath, index=False)
            return True
        except Exception as e:
            self.errors.append({"type": "FileIO", "message": str(e)})
            return False
