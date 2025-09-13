import streamlit as st
from modules import churn_module

st.set_page_config(page_title="Churn Prediction", layout="wide")
st.title("📊 Churn Prediction Module")

uploaded_file = st.file_uploader("Upload Excel dataset", type=["xlsx"], key="churn_file")


if uploaded_file:
    try:
        churn_df = churn_module(uploaded_file)
        st.subheader("Churn Prediction Results")
        st.dataframe(churn_df)
    except Exception as e:
        st.error(f"Error in Churn Prediction Module: {e}")
else:
    st.info("Please upload your Excel dataset to see the churn prediction output.")
