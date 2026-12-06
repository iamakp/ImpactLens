import streamlit as st
from utils.api import api_post, require_scan

st.title("🔗 Dependency Graph")
scan = require_scan()
if st.button("Generate dependency graph", type="primary"):
    with st.spinner("Building dependency graph..."):
        try:
            st.session_state["dependency_graph"] = api_post(
                "/dependency-graph/generate", {"repository_id": scan["repository_id"]}
            )
        except Exception as exc:
            st.error(str(exc))

result = st.session_state.get("dependency_graph")
if result:
    a, b = st.columns(2)
    a.metric("Python files", result.get("total_files", 0))
    b.metric("Dependencies", result.get("total_dependencies", 0))
    edges = result.get("edges", [])
    if edges:
        dot = ["digraph ImpactLens {"]
        dot.extend(f'"{e["source"]}" -> "{e["target"]}";' for e in edges)
        dot.append("}")
        st.graphviz_chart("\n".join(dot), use_container_width=True)
    else:
        st.info("No internal Python dependencies were detected.")
    st.subheader("Dependency edges")
    st.dataframe(edges, use_container_width=True)
    with st.expander("Full API response"):
        st.json(result)
