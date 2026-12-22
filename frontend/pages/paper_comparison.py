
import streamlit as st

st.set_page_config(
    page_title="Paper Comparison",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Research Paper Comparison")

st.write("Compare research papers based on their methodologies and findings.")

st.divider()

st.subheader("Select Research Papers")

paper1 = st.text_input(
    "First Research Paper",
    placeholder="Enter first paper title"
)

paper2 = st.text_input(
    "Second Research Paper",
    placeholder="Enter second paper title"
)

if st.button("Compare Papers"):
    if paper1.strip() and paper2.strip():
        st.success("Papers selected successfully!")

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Paper 1")
            st.write(paper1)

        with col2:
            st.subheader("Paper 2")
            st.write(paper2)

        st.info("AI-based comparison will be connected in a later step.")
    else:
        st.warning("Please enter both paper titles.")

st.divider()

st.subheader("Comparison Areas")

st.markdown("""
- Research objectives
- Methodology
- Dataset used
- Key findings
- Limitations
- Research gaps
""")
