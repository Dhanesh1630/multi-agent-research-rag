
import streamlit as st
import requests
import os

st.set_page_config(
    page_title="Research Library",
    page_icon="📁",
    layout="wide"
)

st.title("📁 Research Library")
st.write("Upload and manage your research papers.")

API_URL = "http://127.0.0.1:8000"

st.divider()

st.subheader("Upload Research Paper")

uploaded_file = st.file_uploader(
    "Choose a PDF file",
    type=["pdf"]
)

if uploaded_file is not None:
    st.write("Selected file:", uploaded_file.name)

    if st.button("Upload PDF"):
        os.makedirs("uploaded_papers", exist_ok=True)

        file_path = os.path.join(
            "uploaded_papers",
            uploaded_file.name
        )

        with open(file_path, "wb") as file:
            file.write(uploaded_file.getbuffer())

        document_id = uploaded_file.name.replace(" ", "_")

        payload = {
            "document_id": document_id,
            "title": uploaded_file.name,
            "file_path": file_path
        }

        try:
            response = requests.post(
                f"{API_URL}/documents/upload",
                json=payload
            )

            if response.status_code == 200:
                st.success("PDF details saved successfully!")
            elif response.status_code == 409:
                st.warning("This document already exists.")
            else:
                st.error(response.text)

        except requests.exceptions.ConnectionError:
            st.error("Backend is not running.")

st.divider()

st.subheader("Uploaded Research Papers")

try:
    response = requests.get(f"{API_URL}/documents/")

    if response.status_code == 200:
        documents = response.json()

        if documents:
            for document in documents:
                with st.container(border=True):
                    st.write("**Title:**", document["title"])
                    st.write("**Document ID:**", document["document_id"])
                    st.write("**File Path:**", document["file_path"])

                    if st.button(
                        "Delete",
                        key=document["document_id"]
                    ):
                        delete_response = requests.delete(
                            f"{API_URL}/documents/{document['document_id']}"
                        )

                        if delete_response.status_code == 200:
                            st.success("Document deleted!")
                            st.rerun()
                        else:
                            st.error(delete_response.text)
        else:
            st.info("No research papers uploaded yet.")

except requests.exceptions.ConnectionError:
    st.error("Backend is not running.")
