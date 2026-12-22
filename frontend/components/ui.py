
import streamlit as st


def load_css():
    st.markdown(
        """
        <style>

        /* Main application */
        .block-container {
            padding-top: 2rem;
            padding-bottom: 3rem;
            max-width: 1450px;
        }

        /* Sidebar */
        section[data-testid="stSidebar"] {
            border-right: 1px solid rgba(128, 128, 128, 0.2);
        }

        /* Branding */
        .brand-title {
            font-size: 25px;
            font-weight: 800;
            margin-bottom: 5px;
        }

        .brand-subtitle {
            font-size: 13px;
            opacity: 0.7;
        }

        /* Page headings */
        .page-title {
            font-size: 34px;
            font-weight: 800;
            margin-bottom: 5px;
        }

        .page-subtitle {
            font-size: 15px;
            opacity: 0.7;
            margin-bottom: 25px;
        }

        .section-label {
            font-size: 12px;
            font-weight: 700;
            letter-spacing: 2px;
            opacity: 0.65;
            text-transform: uppercase;
        }

        /* Metric cards */
        div[data-testid="stMetric"] {
            border: 1px solid rgba(128, 128, 128, 0.25);
            padding: 18px;
            border-radius: 12px;
        }

        /* Buttons */
        div.stButton > button {
            border-radius: 8px;
            font-weight: 600;
        }

        /* Expanders */
        div[data-testid="stExpander"] {
            border-radius: 10px;
        }

        </style>
        """,
        unsafe_allow_html=True
    )


def sidebar_brand():
    st.markdown(
        """
        <div class="brand-title">
            📚 Research RAG
        </div>

        <div class="brand-subtitle">
            Multi-Agent Research Assistant
        </div>
        """,
        unsafe_allow_html=True
    )


def page_header(title, subtitle):
    st.markdown(
        '<div class="section-label">Research Workspace</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        f'<div class="page-title">{title}</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        f'<div class="page-subtitle">{subtitle}</div>',
        unsafe_allow_html=True
    )


def show_success(message):
    st.success(message)


def show_error(message):
    st.error(message)


def show_loading(message="Please wait..."):
    return st.spinner(message)
