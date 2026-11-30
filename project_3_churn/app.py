import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent / "src"))

from churn_data_gen import ChurnDataGenerator
from churn_analysis import ChurnAnalyzer

st.set_page_config(page_title="Customer Churn Analysis", layout="wide")

@st.cache_data
def load_or_generate_data():
    gen = ChurnDataGenerator()

    if Path("data/customer_data.csv").exists():
        df = pd.read_csv("data/customer_data.csv")
    else:
        df = gen.generate_customer_data(n_customers=5000)
        gen.save_data(df, "data/customer_data.csv")

    return df, gen

def main():
    st.title("👥 Customer Segmentation & Churn Analysis")
    st.markdown("RFM segmentation, churn prediction, and cohort analysis")

    # Load data
    df, gen = load_or_generate_data()

    analyzer = ChurnAnalyzer()

    try:
        # Tabs
        tab1, tab2, tab3, tab4, tab5 = st.tabs(["Overview", "RFM Segmentation", "Churn Models",
                                               "Cohort Analysis", "Error Analysis"])

        with tab1:
            col1, col2, col3, col4 = st.columns(4)

            total_customers = len(df)
            churned_customers = df['churned'].sum()
            churn_rate = churned_customers / total_customers
            avg_tenure = df['tenure_months'].mean()

            with col1:
                st.metric("Total Customers", f"{total_customers:,}")
            with col2:
                st.metric("Churned", f"{churned_customers:,}")
            with col3:
                st.metric("Churn Rate", f"{churn_rate:.1%}")
            with col4:
                st.metric("Avg Tenure (months)", f"{avg_tenure:.1f}")

            # Churn distribution
            fig = px.histogram(df, x='tenure_months', color='churned', nbins=30,
                             title="Tenure Distribution by Churn Status")
            st.plotly_chart(fig, use_container_width=True)

            # Satisfaction vs Churn
            fig = px.box(df, x='churned', y='satisfaction_score',
                        title="Satisfaction Score by Churn Status")
            st.plotly_chart(fig, use_container_width=True)

        with tab2:
            st.subheader("RFM Segmentation")
            rfm_data = analyzer.churn_segmentation(df)

            # Segment distribution
            segment_counts = rfm_data['customer_segment'].value_counts()
            fig = px.pie(values=segment_counts.values, names=segment_counts.index,
                        title="Customer Distribution by Segment")
            st.plotly_chart(fig, use_container_width=True)

            # Segment metrics
            segment_analysis = rfm_data.groupby('customer_segment').agg({
                'churned': ['sum', 'mean'],
                'tenure_months': 'mean',
                'monthly_charges': 'mean',
                'satisfaction_score': 'mean'
            }).round(2)

            st.dataframe(segment_analysis)

        with tab3:
            st.subheader("Churn Prediction Models")

            model_results = analyzer.build_churn_model(df)

            # Model comparison
            model_comparison = pd.DataFrame({
                'Model': list(model_results.keys()),
                'Accuracy': [v['accuracy'] for v in model_results.values()],
                'ROC-AUC': [v['roc_auc'] for v in model_results.values()]
            })

            fig = px.bar(model_comparison, x='Model', y=['Accuracy', 'ROC-AUC'],
                        barmode='group', title="Model Performance Comparison")
            st.plotly_chart(fig, use_container_width=True)

            st.dataframe(model_comparison)

        with tab4:
            st.subheader("Churn by Contract Type")
            cohort_data = analyzer.churn_cohort_analysis(df, 'contract_type')
            st.dataframe(cohort_data)

            st.subheader("Churn by Internet Service")
            cohort_data_internet = analyzer.churn_cohort_analysis(df, 'internet_service')
            st.dataframe(cohort_data_internet)

        with tab5:
            if analyzer.errors:
                st.error(f"⚠️ {len(analyzer.errors)} errors occurred")
                for err in analyzer.errors:
                    st.write(f"- {err['type']}: {err['message']}")
            else:
                st.success("✅ No errors detected")

    except Exception as e:
        st.error(f"Error: {e}")

if __name__ == "__main__":
    main()
