import streamlit as st
from utils.theme import apply_theme
from utils.api import api_get

apply_theme()
st.set_page_config(page_title="ImpactLens", page_icon="🔎", layout="wide")

st.markdown("""
<style>
.stApp {background: radial-gradient(circle at 12% 0%, #172b4d 0, #0b1220 42%, #080d18 100%); color:#e8eef8;}
section[data-testid="stSidebar"] {background:#0d1728; border-right:1px solid #24344d;}
.block-container {padding-top:2.2rem; max-width:1400px;}
h1,h2,h3 {color:#f2f6ff;}
div[data-testid="stMetric"] {background:linear-gradient(145deg,#17263c,#101b2d); border:1px solid #2a3c57; padding:18px; border-radius:14px;}
div[data-testid="stMetricLabel"] {color:#9eb2ce;}
div[data-testid="stMetricValue"] {color:#f4f8ff;}
.stButton>button {border-radius:9px; border:1px solid #3b82f6; background:#2563eb; color:white; font-weight:600;}
div[data-testid="stAlert"] {border-radius:12px;}
</style>
""", unsafe_allow_html=True)

st.title("🔎 ImpactLens")
st.markdown("#### Code change intelligence · Dependency analysis · Risk-aware testing")
st.caption("A developer workspace for understanding what a code change may affect.")

connected = False
health = {}
try:
    health = api_get("/health")
    connected = True
except Exception as exc:
    st.error(f"Backend connection failed: {exc}")

if connected:
    st.success(f"● Backend connected — {health.get('service', 'ImpactLens API')}")
else:
    st.warning("Start the FastAPI backend in a separate terminal.")

scan = st.session_state.get("repository_scan")
st.markdown("### Workspace overview")
if scan:
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Repository", scan.get("repository_name", "—"))
    c2.metric("Python files", scan.get("total_files", 0))
    c3.metric("Commit", str(scan.get("commit_sha", "—"))[:9])
    c4.metric("Analysis status", "Scanned")
    st.caption(f"Repository ID: `{scan.get('repository_id', '')}`")
else:
    st.info("No repository selected yet. Open **Repository Analysis** in the sidebar to scan a public GitHub repository.")

st.markdown("### Analysis workflow")
cards = st.columns(4)
for col, title, desc in zip(cards,
    ["01 · Scan", "02 · Map", "03 · Assess", "04 · Prioritize"],
    ["Discover Python source files.", "Build internal dependencies.", "Estimate change impact and risk.", "Rank relevant tests to run first."]):
    with col:
        st.markdown(f"""<div style="background:#111e31;border:1px solid #2a3c57;border-radius:14px;padding:18px;min-height:145px">
        <div style="color:#60a5fa;font-weight:700">{title}</div>
        <p style="color:#c3d1e4;margin-top:12px">{desc}</p></div>""", unsafe_allow_html=True)

st.markdown("### Quick navigation")
st.write("Use the sidebar to open Repository Analysis, Dependency Graph, Impact Analysis, Risk Assessment, AI Insights, or Test Prioritization.")
