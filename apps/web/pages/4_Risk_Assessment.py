import streamlit as st
from utils.api import api_post, require_scan, choose_changed_files

st.title("⚠️ Risk Assessment")
scan = require_scan()
changed = choose_changed_files(scan, "risk_changed_files")
if st.button("Calculate risk", type="primary", disabled=not changed):
    with st.spinner("Calculating repository risk..."):
        try:
            st.session_state["risk_result"] = api_post("/risk-scoring/calculate", {
                "repository_id": scan["repository_id"], "changed_files": changed
            })
        except Exception as exc:
            st.error(str(exc))
if "risk_result" in st.session_state:
    st.subheader("Risk scoring result")
    st.json(st.session_state["risk_result"])
