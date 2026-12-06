import streamlit as st
from utils.api import api_post, require_scan, choose_changed_files

st.title("🤖 AI Insights")
scan = require_scan()
changed = choose_changed_files(scan, "ai_changed_files")
if st.button("Generate AI explanation", type="primary", disabled=not changed):
    with st.spinner("Generating explanation..."):
        try:
            st.session_state["ai_result"] = api_post("/ai-explanation/generate", {
                "repository_id": scan["repository_id"], "changed_files": changed
            })
        except Exception as exc:
            st.error(str(exc))
if "ai_result" in st.session_state:
    st.subheader("AI explanation")
    st.json(st.session_state["ai_result"])
