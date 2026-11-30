import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from sklearn.metrics import (classification_report, confusion_matrix, roc_auc_score,
                             roc_curve, precision_recall_curve)

class ChurnAnalyzer:
    def __init__(self):
        self.errors = []
        self.models = {}
        self.results = {}

    def rfm_analysis(self, df: pd.DataFrame) -> pd.DataFrame:
        """Recency, Frequency, Monetary analysis."""
        try:
            if df.empty:
                raise ValueError("DataFrame is empty")

            # Tenure as Recency (more recent = less churn)
            # Monthly charges as Frequency
            # Total charges as Monetary

            rfm = df[['customer_id', 'tenure_months', 'monthly_charges', 'total_charges', 'churned']].copy()

            # Quantile scoring (1=worst, 5=best)
            rfm['recency_score'] = pd.qcut(rfm['tenure_months'], 5, labels=[5,4,3,2,1], duplicates='drop')
            rfm['frequency_score'] = pd.qcut(rfm['monthly_charges'].rank(method='first'), 5,
                                            labels=[1,2,3,4,5], duplicates='drop')
            rfm['monetary_score'] = pd.qcut(rfm['total_charges'].rank(method='first'), 5,
                                           labels=[1,2,3,4,5], duplicates='drop')

            rfm['rfm_segment'] = (rfm['recency_score'].astype(int) * 100 +
                                 rfm['frequency_score'].astype(int) * 10 +
                                 rfm['monetary_score'].astype(int))

            return rfm

        except Exception as e:
            self.errors.append({"type": "RFMAnalysis", "message": str(e)})
            raise

    def churn_segmentation(self, df: pd.DataFrame) -> pd.DataFrame:
        """Segment customers by churn risk."""
        try:
            rfm = self.rfm_analysis(df)

            # Segment based on RFM + churn
            def classify_segment(row):
                if row['recency_score'] >= 4 and row['frequency_score'] >= 4:
                    return 'Champions'
                elif row['recency_score'] >= 4 and row['monetary_score'] >= 4:
                    return 'Loyal Customers'
                elif row['recency_score'] <= 2 and row['churned'] == 1:
                    return 'At-Risk'
                elif row['recency_score'] >= 3:
                    return 'Potential'
                else:
                    return 'Need Attention'

            rfm['customer_segment'] = rfm.apply(classify_segment, axis=1)
            return rfm

        except Exception as e:
            self.errors.append({"type": "Segmentation", "message": str(e)})
            raise

    def build_churn_model(self, df: pd.DataFrame, test_size: float = 0.2) -> dict:
        """Build churn prediction models."""
        try:
            if df.empty:
                raise ValueError("DataFrame is empty")

            # Feature engineering
            X = df[['tenure_months', 'monthly_charges', 'total_charges', 'satisfaction_score']].copy()
            y = df['churned']

            # Encode categorical features
            categorical_cols = ['internet_service', 'phone_service', 'online_security', 'streaming_tv', 'contract_type']
            for col in categorical_cols:
                if col in df.columns:
                    le = LabelEncoder()
                    X[col] = le.fit_transform(df[col].astype(str))

            # Scale features
            scaler = StandardScaler()
            X_scaled = scaler.fit_transform(X)

            # Split data
            X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=test_size,
                                                                  random_state=42, stratify=y)

            # Train models
            models = {
                'Logistic Regression': LogisticRegression(max_iter=1000),
                'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42),
                'XGBoost': XGBClassifier(n_estimators=100, random_state=42, use_label_encoder=False,
                                        eval_metric='logloss')
            }

            results = {}
            for name, model in models.items():
                model.fit(X_train, y_train)
                y_pred = model.predict(X_test)
                y_pred_proba = model.predict_proba(X_test)[:, 1]

                results[name] = {
                    'model': model,
                    'accuracy': (y_pred == y_test).mean(),
                    'roc_auc': roc_auc_score(y_test, y_pred_proba),
                    'classification_report': classification_report(y_test, y_pred, output_dict=True)
                }

            self.results['churn_models'] = results
            return results

        except Exception as e:
            self.errors.append({"type": "ChurnModeling", "message": str(e)})
            raise

    def churn_cohort_analysis(self, df: pd.DataFrame, group_col: str = 'contract_type') -> pd.DataFrame:
        """Analyze churn by cohort."""
        try:
            if group_col not in df.columns:
                raise ValueError(f"Column {group_col} not found")

            cohort = df.groupby(group_col).agg({
                'churned': ['sum', 'mean', 'count'],
                'monthly_charges': 'mean',
                'tenure_months': 'mean',
                'satisfaction_score': 'mean'
            }).round(3)

            cohort.columns = ['churn_count', 'churn_rate', 'customer_count',
                            'avg_monthly_charge', 'avg_tenure', 'avg_satisfaction']

            return cohort

        except Exception as e:
            self.errors.append({"type": "CohortAnalysis", "message": str(e)})
            raise
