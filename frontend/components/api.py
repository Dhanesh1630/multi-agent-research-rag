
import requests
import streamlit as st

DEFAULT_API_URL = "http://127.0.0.1:8000"


def get_api_url():
    return st.session_state.get(
        "api_url",
        DEFAULT_API_URL
    ).rstrip("/")


def api_request(method, endpoint, **kwargs):
    """
    Send HTTP requests from Streamlit to FastAPI.
    """

    url = get_api_url() + endpoint

    try:
        response = requests.request(
            method=method,
            url=url,
            timeout=120,
            **kwargs
        )

        try:
            result = response.json()
        except ValueError:
            result = response.text

        if not response.ok:
            if isinstance(result, dict):
                error_message = result.get("detail", result)
            else:
                error_message = result

            st.error(
                f"API Error ({response.status_code}): "
                f"{error_message}"
            )

            return None

        return result

    except requests.exceptions.ConnectionError:
        st.error(
            "Cannot connect to FastAPI backend. "
            "Please start the backend server."
        )

        return None

    except requests.exceptions.Timeout:
        st.error(
            "Request timed out. Please try again."
        )

        return None

    except requests.exceptions.RequestException as error:
        st.error(f"Request failed: {error}")

        return None


def api_get(endpoint):
    return api_request("GET", endpoint)


def api_post(endpoint, data=None, files=None):
    if files is not None:
        return api_request(
            "POST",
            endpoint,
            files=files
        )

    return api_request(
        "POST",
        endpoint,
        json=data
    )


def api_delete(endpoint):
    return api_request(
        "DELETE",
        endpoint
    )


def check_backend():
    try:
        response = requests.get(
            get_api_url() + "/health",
            timeout=10
        )

        if response.status_code == 200:
            return True

        return False

    except requests.exceptions.RequestException:
        return False


def get_documents():
    return api_get("/documents/")


def get_research_history():
    return api_get("/research/history")


def get_evaluation_results():
    return api_get("/evaluation")
