import json
import streamlit as st
from utils.api import api_post, API_BASE

st.title("📁 Repository Analysis")
st.caption("Scan a public GitHub repository using the ImpactLens backend.")
st.caption(f"Backend: {API_BASE}")
url = st.text_input("GitHub repository URL", placeholder="https://github.com/owner/repository")

if st.button("Scan repository", type="primary"):
    if not url.strip():
        st.warning("Enter a GitHub repository URL.")
    else:
        with st.spinner("Cloning and scanning repository..."):
            try:
                result = api_post("/repositories/scan", {"url": url.strip()})
                st.session_state["repository_scan"] = result
                st.session_state["repository_url"] = url.strip()
                st.success("Repository scanned successfully.")
            except Exception as exc:
                st.error(str(exc))

scan = st.session_state.get("repository_scan")
if scan:
    st.divider()
    st.subheader(scan.get("repository_name", "Scan result"))
    c1, c2 = st.columns(2)
    c1.metric("Python files", scan.get("total_files", 0))
    c2.metric("Commit", str(scan.get("commit_sha", ""))[:10])
    st.caption(f"Repository ID: {scan.get('repository_id', '')}")
    st.dataframe([{"Python file": f} for f in scan.get("python_files", [])], use_container_width=True)
    st.download_button("Download scan result (JSON)", json.dumps(scan, indent=2), "impactlens_scan.json", "application/json")
