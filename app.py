import streamlit as st
from modules import recommendation_module, churn_module, clustering_module, forecast_module
import pandas as pd

# --- Page setup ---
st.set_page_config(page_title="Subscription Management Dashboard", layout="wide")
st.title("📊 Subscription Management Dashboard")

# --- File Upload ---
uploaded_file = st.file_uploader("Upload Excel dataset", type=["xlsx"])

if uploaded_file:

    # --- 1️⃣ Plan Recommendations ---
    st.subheader("1️⃣ Plan Recommendations")
    try:
        rec_df = recommendation_module(uploaded_file)
        st.dataframe(rec_df)
    except Exception as e:
        st.error(f"Error in Recommendation Module: {e}")

    # --- 2️⃣ Churn Prediction ---
    st.subheader("2️⃣ Churn Prediction")
    try:
        churn_df = churn_module(uploaded_file)
        st.dataframe(churn_df)
    except Exception as e:
        st.error(f"Error in Churn Prediction Module: {e}")

    # --- 3️⃣ User Segmentation / Clustering ---
    st.subheader("3️⃣ User Segmentation")
    try:
        seg_df = clustering_module(uploaded_file)
        st.dataframe(seg_df)
    except Exception as e:
        st.error(f"Error in Clustering Module: {e}")

    # --- 4️⃣ Subscription Forecasting ---
    st.subheader("4️⃣ Subscription Forecasting")
    try:
        forecast_df, forecast_fig = forecast_module(uploaded_file)
        st.plotly_chart(forecast_fig)
        st.dataframe(forecast_df.tail(12))  # show last 12 months forecast
    except Exception as e:
        st.error(f"Error in Forecasting Module: {e}")

else:
    st.info("Please upload your Excel dataset to see the dashboard results.")
