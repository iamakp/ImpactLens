import os
import requests
import streamlit as st

API_BASE = os.getenv(
    "IMPACTLENS_API_URL",
    "https://impactlens-api-jd0k.onrender.com"
).rstrip("/")
TIMEOUT = 300

def api_get(path):
    response = requests.get(f"{API_BASE}{path}", timeout=TIMEOUT)
    response.raise_for_status()
    return response.json()

def api_post(path, payload):
    response = requests.post(f"{API_BASE}{path}", json=payload, timeout=TIMEOUT)
    try:
        response.raise_for_status()
    except requests.HTTPError as exc:
        try:
            detail = response.json()
        except ValueError:
            detail = response.text
        raise RuntimeError(f"API {response.status_code}: {detail}") from exc
    return response.json()

def require_scan():
    scan = st.session_state.get("repository_scan")
    if not scan:
        st.warning("Please scan a repository first on the Repository Analysis page.")
        st.stop()
    return scan

def choose_changed_files(scan, key):
    files = scan.get("python_files", [])
    if not files:
        st.warning("The scan did not find any Python files.")
        st.stop()
    return st.multiselect("Select changed files", options=files, default=files[:1], key=key)
