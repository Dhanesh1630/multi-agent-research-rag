
import streamlit as st
import requests
import pandas as pd

st.set_page_config(
    page_title="Evaluation Dashboard",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Evaluation Dashboard")

st.write("Monitor and evaluate the performance of the Research RAG Assistant.")

API_URL = "http://127.0.0.1:8000"

st.divider()

st.subheader("Performance Overview")

try:
    response = requests.get(f"{API_URL}/evaluation/results")

    if response.status_code == 200:
        results = response.json()

        if results:
            st.success(f"Total evaluation records: {len(results)}")

            df = pd.DataFrame(results)
            st.dataframe(df, use_container_width=True)

            if "score" in df.columns and "metric_name" in df.columns:
                st.subheader("Evaluation Scores")
                st.bar_chart(
                    df.set_index("metric_name")["score"]
                )
        else:
            st.info("No evaluation results available yet.")
    else:
        st.error("Unable to retrieve evaluation results.")

except requests.exceptions.ConnectionError:
    st.error("Backend is not running. Please start FastAPI.")

st.divider()

st.subheader("Evaluation Metrics")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Answer Accuracy", "Not available")

with col2:
    st.metric("Retrieval Quality", "Not available")

with col3:
    st.metric("Citation Accuracy", "Not available")
