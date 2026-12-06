import streamlit as st
from utils.api import api_post, require_scan, choose_changed_files

st.set_page_config(page_title="Test Prioritization | ImpactLens", page_icon="🧪", layout="wide")
st.title("🧪 Test Prioritization")
st.caption("Rank repository tests using changed-file names and static Python import relationships.")

scan = require_scan()
changed = choose_changed_files(scan, "test_priority_changed_files")

if st.button("Prioritize tests", type="primary", disabled=not changed):
    with st.spinner("Discovering and ranking tests..."):
        try:
            st.session_state["test_priority_result"] = api_post(
                "/test-prioritization/prioritize",
                {"repository_id": scan["repository_id"], "changed_files": changed},
            )
        except Exception as exc:
            st.error(str(exc))

result = st.session_state.get("test_priority_result")
if result:
    st.divider()
    a, b = st.columns(2)
    a.metric("Test files found", result.get("total_tests_found", 0))
    b.metric("Changed files", len(result.get("changed_files", [])))
    rows = result.get("recommendations", [])
    if rows:
        st.subheader("Recommended execution order")
        st.dataframe(
            [{"Order": i + 1, "Test file": r["test_file"], "Priority": r["priority"],
              "Score": r["score"], "Reason": " ".join(r["reasons"])}
             for i, r in enumerate(rows)],
            use_container_width=True,
            hide_index=True,
        )
        for priority in ("High", "Medium", "Low"):
            group = [r for r in rows if r["priority"] == priority]
            if group:
                with st.expander(f"{priority} priority · {len(group)} test(s)", expanded=(priority == "High")):
                    for item in group:
                        st.markdown(f"**{item['test_file']}** — score {item['score']}/100")
                        for reason in item["reasons"]:
                            st.write("•", reason)
    else:
        st.warning("No Python test files were found in this repository.")
    st.info(result.get("note", ""))
