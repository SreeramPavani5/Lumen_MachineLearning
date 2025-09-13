import streamlit as st
from modules import recommendation_module

st.set_page_config(page_title="Plan Recommendations", layout="wide")
st.title("📊 Plan Recommendations Module")

uploaded_file = st.file_uploader("Upload Excel dataset", type=["xlsx"], key="rec_file")


if uploaded_file:
    try:
        rec_df = recommendation_module(uploaded_file)
        st.subheader("Plan Recommendations Results")
        st.dataframe(rec_df)
    except Exception as e:
        st.error(f"Error in Recommendation Module: {e}")
else:
    st.info("Please upload your Excel dataset to see the plan recommendations output.")
