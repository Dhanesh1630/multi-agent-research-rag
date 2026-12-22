
import streamlit as st
import requests

st.set_page_config(
    page_title="Research Chat",
    page_icon="💬",
    layout="wide"
)

st.title("💬 Research Chat")
st.write("Ask questions about your research papers.")

API_URL = "http://127.0.0.1:8000"

st.divider()

question = st.text_area(
    "Enter your research question:",
    placeholder="Example: What are the main findings of this research paper?"
)

execution_mode = st.selectbox(
    "Select execution mode:",
    ["Traditional RAG", "Multi-Agent RAG"]
)

if st.button("Submit Question"):
    if not question.strip():
        st.warning("Please enter a question.")
    else:
        payload = {
            "question": question,
            "selected_document_ids": [],
            "execution_mode": execution_mode
        }

        try:
            response = requests.post(
                f"{API_URL}/research/query",
                json=payload
            )

            if response.status_code == 200:
                result = response.json()
                st.success("Research question saved successfully!")
                st.write("Query ID:", result["query_id"])
                st.write("Question:", result["question"])
                st.info("AI answer generation will be connected in a later step.")
            else:
                st.error(f"Request failed: {response.text}")

        except requests.exceptions.ConnectionError:
            st.error("Backend is not running. Please start FastAPI.")
