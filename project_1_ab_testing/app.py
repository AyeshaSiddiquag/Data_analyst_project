import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from pathlib import Path
import sys
import logging

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from error_handler import ErrorAnalyzer
from data_generator import ABTestDataGenerator
from ab_analysis import ABTestAnalyzer

st.set_page_config(page_title="A/B Testing Dashboard", layout="wide")

@st.cache_resource
def initialize():
    error_analyzer = ErrorAnalyzer("reports")
    return error_analyzer

@st.cache_data
def load_or_generate_data():
    error_analyzer = initialize()
    try:
        generator = ABTestDataGenerator(error_analyzer)

        if Path("data/ab_test_data.csv").exists():
            df = generator.load_data("data/ab_test_data.csv")
        else:
            df = generator.generate_ab_test_data(n_records=50000)
            generator.save_data(df, "data/ab_test_data.csv")

        return df, error_analyzer
    except Exception as e:
        st.error(f"Error loading data: {e}")
        return None, error_analyzer

def main():
    st.title("🧪 E-Commerce A/B Testing Dashboard")
    st.markdown("Statistical analysis of conversion rates and revenue across variants")

    # Load data
    df, error_analyzer = load_or_generate_data()
    if df is None:
        st.stop()

    # Sidebar controls
    st.sidebar.header("Analysis Parameters")
    alpha = st.sidebar.slider("Significance Level (α)", 0.01, 0.1, 0.05)

    # Initialize analyzer
    analyzer = ABTestAnalyzer(error_analyzer)

    try:
        # Run analyses
        conversion_results = analyzer.analyze_conversion_rate(df, alpha=alpha)
        revenue_results = analyzer.analyze_revenue(df, alpha=alpha)
        power_results = analyzer.power_analysis(
            baseline_cr=conversion_results['control_cr'],
            treatment_cr=conversion_results['treatment_cr'],
            alpha=alpha
        )

        # Tabs
        tab1, tab2, tab3, tab4 = st.tabs(["Conversion Rate", "Revenue", "Power Analysis", "Error Analysis"])

        with tab1:
            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric("Control CR", f"{conversion_results['control_cr']:.2%}")
            with col2:
                st.metric("Treatment CR", f"{conversion_results['treatment_cr']:.2%}")
            with col3:
                uplift = conversion_results['uplift']
                st.metric("Uplift", f"{uplift:+.2f}%",
                         delta="Significant" if conversion_results['significant'] else "Not Significant")

            st.write(f"**P-Value**: {conversion_results['p_value']:.4f}")
            st.write(f"**Chi-Square Statistic**: {conversion_results['chi2']:.4f}")

            # Confidence intervals
            col1, col2 = st.columns(2)
            with col1:
                fig = go.Figure()
                fig.add_trace(go.Scatter(
                    x=['Control', 'Treatment'],
                    y=[conversion_results['control_cr'], conversion_results['treatment_cr']],
                    error_y=dict(
                        type='data',
                        symmetric=False,
                        array=[
                            conversion_results['control_cr'] - conversion_results['control_ci'][0],
                            conversion_results['treatment_cr'] - conversion_results['treatment_ci'][0]
                        ],
                        arrayminus=[
                            conversion_results['control_ci'][1] - conversion_results['control_cr'],
                            conversion_results['treatment_ci'][1] - conversion_results['treatment_cr']
                        ]
                    ),
                    mode='markers',
                    marker=dict(size=12)
                ))
                fig.update_layout(title="Conversion Rates with 95% CI", yaxis_title="Conversion Rate")
                st.plotly_chart(fig, use_container_width=True)

        with tab2:
            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric("Control Revenue (Mean)", f"${revenue_results['control_mean']:.2f}")
            with col2:
                st.metric("Treatment Revenue (Mean)", f"${revenue_results['treatment_mean']:.2f}")
            with col3:
                revenue_uplift = revenue_results['uplift']
                st.metric("Revenue Uplift", f"{revenue_uplift:+.2f}%")

            st.write(f"**P-Value**: {revenue_results['p_value']:.4f}")
            st.write(f"**Effect Size (Cohen's d)**: {revenue_results['effect_size']:.4f}")

            # Revenue distribution
            fig = go.Figure()
            fig.add_trace(go.Box(y=df[df['variant']=='control']['revenue'], name='Control', boxmean='sd'))
            fig.add_trace(go.Box(y=df[df['variant']=='treatment']['revenue'], name='Treatment', boxmean='sd'))
            fig.update_layout(title="Revenue Distribution by Variant")
            st.plotly_chart(fig, use_container_width=True)

        with tab3:
            st.subheader("Sample Size Calculator")
            col1, col2 = st.columns(2)
            with col1:
                baseline = st.number_input("Baseline Conversion Rate", 0.01, 0.5, 0.08, 0.01)
            with col2:
                target = st.number_input("Target Conversion Rate", 0.01, 0.5, 0.12, 0.01)

            power_results = analyzer.power_analysis(baseline, target, alpha=alpha, power=0.8)

            col1, col2 = st.columns(2)
            with col1:
                st.metric("Sample Size per Group", f"{power_results['sample_size_per_group']:,}")
            with col2:
                st.metric("Total Sample Size", f"{power_results['total_sample_size']:,}")

            st.info(f"To detect a {(target-baseline)/baseline*100:.1f}% uplift with 80% power, you need {power_results['total_sample_size']:,} total observations.")

        with tab4:
            st.subheader("Error Analysis Report")
            if error_analyzer.errors:
                error_report = error_analyzer.generate_error_report()
                st.write(f"**Total Errors**: {error_report['total_errors']}")
                st.write(f"**Total Warnings**: {error_report['total_warnings']}")

                if error_report['errors_by_type']:
                    st.write("**Errors by Type**:")
                    st.bar_chart(pd.DataFrame(list(error_report['errors_by_type'].items()),
                                            columns=['Error Type', 'Count']).set_index('Error Type'))
            else:
                st.success("✅ No errors detected during analysis")

    except Exception as e:
        st.error(f"Analysis Error: {e}")
        error_analyzer.log_error("Dashboard", str(e))
        error_analyzer.generate_error_report()

if __name__ == "__main__":
    main()
