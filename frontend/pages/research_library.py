
import streamlit as st

from components.api import (
    api_get,
    api_post,
    api_delete
)

from components.ui import page_header


def render():

    # ----------------------------------------
    # PAGE HEADER
    # ----------------------------------------

    page_header(
        "Research Library",
        "Upload, manage and organize your research papers."
    )

    # ----------------------------------------
    # PDF UPLOAD SECTION
    # ----------------------------------------

    st.subheader("Upload Research Paper")

    st.write(
        "Upload a PDF file to extract text, create chunks, "
        "generate embeddings and store it in the vector database."
    )

    uploaded_file = st.file_uploader(
        "Choose PDF file",
        type=["pdf"],
        help="Only PDF files are supported."
    )

    if uploaded_file:

        file_size = uploaded_file.size / (1024 * 1024)

        col1, col2 = st.columns(2)

        with col1:
            st.info(f"File: {uploaded_file.name}")

        with col2:
            st.info(f"Size: {file_size:.2f} MB")

        if file_size > 50:
            st.error("Maximum allowed file size is 50 MB.")

        else:

            if st.button(
                "Upload and Process PDF",
                type="primary",
                use_container_width=True
            ):

                with st.spinner(
                    "Processing PDF and generating embeddings..."
                ):

                    result = api_post(
                        "/documents/upload",
                        files={
                            "file": (
                                uploaded_file.name,
                                uploaded_file.getvalue(),
                                "application/pdf"
                            )
                        }
                    )

                if result:

                    st.success(
                        result.get(
                            "message",
                            "PDF uploaded successfully."
                        )
                    )

                    # Processing information

                    st.subheader("Processing Information")

                    col1, col2, col3 = st.columns(3)

                    with col1:
                        st.metric(
                            "Total Chunks",
                            result.get("total_chunks", 0)
                        )

                    with col2:
                        st.metric(
                            "Embedding Dimensions",
                            result.get("embedding_dimensions", 0)
                        )

                    with col3:
                        st.metric(
                            "Status",
                            "Completed"
                        )

                    st.write("Document ID")

                    st.code(
                        result.get("document_id", "N/A")
                    )

                    st.balloons()

    # ----------------------------------------
    # DOCUMENT LIST SECTION
    # ----------------------------------------

    st.divider()

    st.subheader("Uploaded Research Papers")

    col1, col2 = st.columns([4, 1])

    with col2:

        if st.button("Refresh", use_container_width=True):
            st.rerun()

    documents = api_get("/documents/")

    if documents is None:

        st.warning(
            "Unable to retrieve documents. "
            "Check your backend server."
        )

        return

    if not documents:

        st.info(
            "No research papers uploaded yet."
        )

        return

    st.caption(
        f"Total documents: {len(documents)}"
    )

    # ----------------------------------------
    # DISPLAY DOCUMENTS
    # ----------------------------------------

    for index, document in enumerate(documents, start=1):

        document_id = document.get("document_id")

        with st.container(border=True):

            col1, col2 = st.columns([5, 1])

            with col1:

                st.markdown(
                    f"### 📄 {document.get('title', 'Untitled')}"
                )

                st.write(
                    f"**Document ID:** `{document_id}`"
                )

                st.caption(
                    f"Uploaded: {document.get('uploaded_at', 'N/A')}"
                )

            with col2:

                if st.button(
                    "Delete",
                    key=f"delete_{document_id}"
                ):

                    st.session_state[
                        f"confirm_delete_{document_id}"
                    ] = True

            if st.session_state.get(
                f"confirm_delete_{document_id}",
                False
            ):

                st.warning(
                    "Are you sure you want to delete this document "
                    "and its stored vector chunks?"
                )

                yes_col, no_col = st.columns(2)

                with yes_col:

                    if st.button(
                        "Confirm Delete",
                        key=f"confirm_{document_id}"
                    ):

                        result = api_delete(
                            f"/documents/{document_id}"
                        )

                        if result is not None:

                            st.success(
                                "Document deleted successfully."
                            )

                            st.session_state.pop(
                                f"confirm_delete_{document_id}",
                                None
                            )

                            st.rerun()

                with no_col:

                    if st.button(
                        "Cancel",
                        key=f"cancel_{document_id}"
                    ):

                        st.session_state.pop(
                            f"confirm_delete_{document_id}",
                            None
                        )

                        st.rerun()
