import streamlit as st
from utils.api import api_post, require_scan, choose_changed_files

st.title("💥 Impact Analysis")
scan = require_scan()
changed = choose_changed_files(scan, "impact_changed_files")
if st.button("Analyze impact", type="primary", disabled=not changed):
    with st.spinner("Analyzing affected files..."):
        try:
            st.session_state["impact_result"] = api_post("/impact-analysis/analyze", {
                "repository_id": scan["repository_id"], "changed_files": changed
            })
        except Exception as exc:
            st.error(str(exc))
if "impact_result" in st.session_state:
    st.subheader("Impact analysis result")
    st.json(st.session_state["impact_result"])
