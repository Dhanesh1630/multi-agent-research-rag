
import streamlit as st

st.set_page_config(
    page_title="Multi-Agent Research Assistant",
    page_icon="📚",
    layout="wide"
)

# Main heading
st.title("📚 Multi-Agent Research Assistant")

st.write(
    "An intelligent research assistant to upload, "
    "analyze, compare and verify research papers."
)

st.divider()

# Dashboard overview
st.header("Research Dashboard")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Research Papers", "0")

with col2:
    st.metric("Research Queries", "0")

with col3:
    st.metric("Evaluations", "0")

st.divider()

st.subheader("Welcome!")

st.write(
    "Use the sidebar to navigate through the application."
)

st.markdown("""
### Available Modules

- 📁 Research Library – Upload and manage research papers.
- 💬 Research Chat – Ask questions about uploaded papers.
- 📊 Paper Comparison – Compare research methodologies.
- 🔍 Evidence Viewer – Verify claims and citations.
- 📈 Evaluation Dashboard – View RAG performance.
""")

st.info(
    "Select a module from the sidebar to get started."
)
