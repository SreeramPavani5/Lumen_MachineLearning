import streamlit as st
from modules import forecast_module  # make sure your module function is correct
import pandas as pd

st.set_page_config(page_title="Subscription Forecasting", layout="wide")
st.title("📊 Subscription Forecasting Module")

# --- Only ONE file uploader with a unique key ---
uploaded_file = st.file_uploader(
    "Upload Excel dataset", type=["xlsx"], key="forecast_file_unique"
)

if uploaded_file:
    try:
        # forecast_module should return both the dataframe and the figure
        forecast_df, forecast_fig = forecast_module(uploaded_file)

        st.subheader("Forecast Plot")
        st.plotly_chart(forecast_fig)

        st.subheader("Forecast Table (Next 12 months)")
        st.dataframe(forecast_df.tail(12))

    except Exception as e:
        st.error(f"Error in Forecast Module: {e}")

else:
    st.info("Please upload your Excel dataset to see the subscription forecasting output.")
