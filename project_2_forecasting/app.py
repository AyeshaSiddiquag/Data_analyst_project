import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent / "src"))

from forecast_data_gen import ForecastDataGenerator
from forecast_analysis import SalesForecaster

st.set_page_config(page_title="Sales Forecasting Dashboard", layout="wide")

@st.cache_data
def load_or_generate_data():
    gen = ForecastDataGenerator()

    if Path("data/sales_data.csv").exists():
        df = pd.read_csv("data/sales_data.csv")
        df['date'] = pd.to_datetime(df['date'])
    else:
        df = gen.generate_sales_data(n_months=720, n_products=5)
        gen.save_data(df, "data/sales_data.csv")

    return df, gen

def main():
    st.title("📊 Sales Forecasting & Inventory Optimization")
    st.markdown("ARIMA time-series forecasting with optimal inventory planning")

    # Load data
    df, gen = load_or_generate_data()

    # Sidebar
    st.sidebar.header("Configuration")
    selected_product = st.sidebar.selectbox("Select Product", sorted(df['product_id'].unique()))
    forecast_periods = st.sidebar.slider("Forecast Periods (days)", 7, 90, 30)
    arima_order = st.sidebar.selectbox("ARIMA Order (p,d,q)", [(1,1,1), (2,1,1), (1,1,2), (2,1,2)])

    forecaster = SalesForecaster()

    try:
        # Build forecast
        forecast_result = forecaster.build_arima_forecast(df, selected_product, order=arima_order,
                                                         forecast_periods=forecast_periods)

        tab1, tab2, tab3, tab4 = st.tabs(["Forecast", "Historical", "Inventory", "Error Analysis"])

        with tab1:
            product_data = df[df['product_id'] == selected_product].copy()
            product_data = product_data.set_index('date')['quantity_sold'].asfreq('D',
                                                   fill_value=product_data['quantity_sold'].mean())

            forecast_df = forecast_result['forecast_df']

            fig = go.Figure()
            fig.add_trace(go.Scatter(x=product_data.index, y=product_data.values,
                                     mode='lines', name='Historical'))
            fig.add_trace(go.Scatter(x=forecast_df.index, y=forecast_df['forecast'],
                                     mode='lines+markers', name='Forecast'))
            fig.add_trace(go.Scatter(x=forecast_df.index,
                                    y=forecast_df.iloc[:, 0],
                                    fill=None, mode='lines',
                                    line_color='rgba(0,100,80,0)',
                                    showlegend=False))
            fig.add_trace(go.Scatter(x=forecast_df.index,
                                    y=forecast_df.iloc[:, 1],
                                    fill='tonexty',
                                    mode='lines',
                                    line_color='rgba(0,100,80,0)',
                                    name='95% Confidence Interval'))

            fig.update_layout(title=f"Product {selected_product} - 30-Day Forecast",
                            yaxis_title="Quantity Sold", hovermode='x unified')
            st.plotly_chart(fig, use_container_width=True)

            col1, col2 = st.columns(2)
            with col1:
                st.metric("AIC", f"{forecast_result['aic']:.2f}")
            with col2:
                st.metric("BIC", f"{forecast_result['bic']:.2f}")

        with tab2:
            product_hist = df[df['product_id'] == selected_product]

            fig = px.bar(product_hist, x='date', y='quantity_sold',
                        title=f"Product {selected_product} - Daily Sales")
            st.plotly_chart(fig, use_container_width=True)

            st.metric("Average Daily Sales", f"{product_hist['quantity_sold'].mean():.0f}")

        with tab3:
            inventory_opt = forecaster.inventory_optimization(df, safety_stock_factor=1.5)

            st.subheader("Optimal Inventory Levels")
            st.dataframe(inventory_opt[inventory_opt['product_id'] == selected_product])

            st.info("💡 Reorder when inventory drops below the **Reorder Point**. Order quantity: **Economic Order Quantity**")

        with tab4:
            if forecaster.errors:
                st.error(f"⚠️ {len(forecaster.errors)} errors occurred during analysis")
                for err in forecaster.errors:
                    st.write(f"- {err['type']}: {err['message']}")
            else:
                st.success("✅ No errors detected")

    except Exception as e:
        st.error(f"Error: {e}")

if __name__ == "__main__":
    main()
