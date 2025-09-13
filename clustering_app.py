import streamlit as st
from modules import clustering_module

st.set_page_config(page_title="User Segmentation", layout="wide")
st.title("📊 User Segmentation / Clustering Module")

uploaded_file = st.file_uploader("Upload Excel dataset", type=["xlsx"], key="cluster_file")



if uploaded_file:
    try:
        seg_df = clustering_module(uploaded_file)
        st.subheader("User Segmentation Results")
        st.dataframe(seg_df)
    except Exception as e:
        st.error(f"Error in Clustering Module: {e}")
else:
    st.info("Please upload your Excel dataset to see the user segmentation output.")
