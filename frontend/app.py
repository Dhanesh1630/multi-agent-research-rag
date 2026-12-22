
import streamlit as st

from components.api import (
    api_get,
    check_backend
)

from components.ui import (
    load_css,
    page_header,
    sidebar_brand
)


# PAGE CONFIGURATION

st.set_page_config(
    page_title="Multi-Agent Research RAG",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

load_css()


# SESSION STATE

if "api_url" not in st.session_state:
    st.session_state.api_url = "http://127.0.0.1:8000"

if "latest_research_result" not in st.session_state:
    st.session_state.latest_research_result = None


# SIDEBAR NAVIGATION

with st.sidebar:

    sidebar_brand()
    st.divider()

    st.subheader("Navigation")

    selected_page = st.radio(
        "Select Module",
        [
            "Dashboard",
            "Research Library",
            "Research Chat",
            "Paper Comparison",
            "Evidence Viewer",
            "Evaluation Dashboard"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.subheader("Backend Settings")

    st.session_state.api_url = st.text_input(
        "FastAPI URL",
        value=st.session_state.api_url
    ).rstrip("/")

    if st.button("Check Backend Connection", use_container_width=True):
        if check_backend():
            st.success("Backend Connected")
        else:
            st.error("Backend Not Connected")

    st.divider()

    st.caption("Multi-Agent Research RAG Assistant")
    st.caption("Application Development Module")


# DASHBOARD PAGE

if selected_page == "Dashboard":

    page_header(
        "Research Dashboard",
        "Manage research papers, explore information "
        "and analyze retrieved evidence."
    )

    st.subheader("Project Overview")

    # Correct backend endpoints
    documents = api_get("/documents/")
    history = api_get("/research/history")
    evaluations = api_get("/evaluation/results")

    document_count = len(documents) if isinstance(documents, list) else 0
    query_count = len(history) if isinstance(history, list) else 0
    evaluation_count = len(evaluations) if isinstance(evaluations, list) else 0

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Research Papers", document_count)

    with col2:
        st.metric("Research Queries", query_count)

    with col3:
        st.metric("Evaluation Records", evaluation_count)

    st.divider()

    st.subheader("Research Workflow")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 📄 Document Upload")
        st.write(
            "Upload PDF research papers, extract text, "
            "create chunks and generate embeddings."
        )

    with col2:
        st.markdown("### 🔍 Semantic Retrieval")
        st.write(
            "Ask research questions and retrieve "
            "relevant passages from stored papers."
        )

    with col3:
        st.markdown("### 📊 Research Evaluation")
        st.write(
            "Explore evidence, inspect retrieved "
            "passages and view evaluation records."
        )

    st.divider()

    st.subheader("Recent Research Queries")

    if isinstance(history, list) and history:

        for query in history[:5]:

            with st.container(border=True):

                st.write(f"**Query ID:** {query.get('id', 'N/A')}")
                st.write(query.get("question", "Question unavailable"))

                st.caption(
                    f"Execution Mode: "
                    f"{query.get('execution_mode', 'N/A')}"
                )

    elif history == []:
        st.info("No research queries available yet.")

    else:
        st.warning("Unable to load research history. Check backend connection.")

    st.divider()

    st.success("Welcome to the Multi-Agent Research RAG Assistant!")


# RESEARCH LIBRARY

elif selected_page == "Research Library":

    from pages.research_library import render
    render()


# RESEARCH CHAT

elif selected_page == "Research Chat":

    from pages.research_chat import render
    render()


# PAPER COMPARISON

elif selected_page == "Paper Comparison":

    from pages.paper_comparison import render
    render()


# EVIDENCE VIEWER

elif selected_page == "Evidence Viewer":

    from pages.evidence_viewer import render
    render()


# EVALUATION DASHBOARD

elif selected_page == "Evaluation Dashboard":

    from pages.evaluation_dashboard import render
    render()
