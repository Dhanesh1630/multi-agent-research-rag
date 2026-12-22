
import streamlit as st

st.set_page_config(
    page_title="Evidence Viewer",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 Evidence Viewer")

st.write("View research claims and verify them using supporting evidence.")

st.divider()

st.subheader("Enter Research Claim")

claim = st.text_area(
    "Research Claim",
    placeholder="Example: Machine learning improves prediction accuracy."
)

evidence = st.text_area(
    "Supporting Evidence",
    placeholder="Enter evidence extracted from a research paper."
)

if st.button("Verify Claim"):
    if claim.strip() and evidence.strip():
        st.success("Claim and evidence submitted!")
        
        st.subheader("Verification Details")

        st.write("**Claim:**", claim)
        st.write("**Evidence:**", evidence)

        st.info("Automated claim verification will be connected later.")
    else:
        st.warning("Please enter both the claim and supporting evidence.")

st.divider()

st.subheader("Verification Status")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Supported Claims", "0")

with col2:
    st.metric("Contradicted Claims", "0")

with col3:
    st.metric("Unverified Claims", "0")
