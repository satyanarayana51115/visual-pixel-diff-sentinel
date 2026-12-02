import asyncio
import streamlit as st
from app.visual_engine import run_visual_audit

st.set_page_config(
    page_title="Visual Pixel-Diff Sentinel",
    page_icon="🎯",
    layout="wide",
)

st.markdown(
    """
    <style>
    .stApp { background-color: #050505; color: #ffffff; }
    .block-container { padding-top: 2.3rem !important; padding-bottom: 0.7rem; max-width: 1260px; }
    h1 { color: #00ff88 !important; font-size: 2.15rem !important; margin-bottom: 0.2rem !important; line-height: 1.2 !important; }
    .subtitle { color: #e2e8f0; font-size: 1.05rem; margin-bottom: 1rem; }

    /* Exact Equal Height (48px) for Left Selectbox & Right Yellow Button */
    div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
        min-height: 48px !important;
        height: 48px !important;
        background-color: #1e293b !important;
        border: 2px solid #64748b !important;
        border-radius: 8px !important;
        display: flex !important;
        align-items: center !important;
        font-size: 1.08rem !important;
        font-weight: 700 !important;
        color: #ffffff !important;
    }
    div[data-testid="stButton"] > button {
        background-color: #facc15 !important;
        color: #000000 !important;
        font-weight: 900 !important;
        font-size: 1.15rem !important;
        height: 48px !important;
        min-height: 48px !important;
        padding: 0 1.2rem !important;
        border-radius: 8px !important;
        border: 2px solid #ffffff !important;
        width: 100% !important;
        margin-top: 0px !important;
    }
    div[data-testid="stButton"] > button p {
        color: #000000 !important;
        font-weight: 900 !important;
        font-size: 1.15rem !important;
        margin: 0 !important;
    }

    .metric-box {
        background-color: #111827;
        border: 2px solid #00ff88;
        border-radius: 10px;
        padding: 12px;
        text-align: center;
    }
    .metric-box-fail {
        background-color: #1f1014;
        border: 2px solid #ff143c;
        border-radius: 10px;
        padding: 12px;
        text-align: center;
    }
    .metric-label {
        font-size: 1.2rem;
        color: #ffffff !important;
        font-weight: 800;
        letter-spacing: 0.5px;
    }
    .metric-val {
        font-size: 2rem;
        font-weight: 900;
        color: #ffffff;
        margin-top: 4px;
    }
    .card-header-bar {
        background-color: #111827;
        border: 2px solid #00ff88;
        border-radius: 8px;
        padding: 8px 10px;
        font-size: 1.2rem;
        font-weight: 800;
        color: #00ff88;
        text-align: center;
        margin-bottom: 8px;
        width: 100%;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🎯 Visual Pixel-Diff Sentinel")
st.markdown(
    '<div class="subtitle">Zero-LLM Deterministic Visual Regression Engine (Playwright + NumPy + Pillow)</div>',
    unsafe_allow_html=True,
)

col_sel, col_btn = st.columns([2, 1])
with col_sel:
    target_mode = st.selectbox(
        "Select Target Candidate Build:",
        [
            "v2.0 Regressed UI (/ui-v2) - CSS Drift & Broken CTA",
            "v1.0 Clean UI (/ui-v1) - Zero Regression Check",
        ],
        label_visibility="collapsed",
    )

with col_btn:
    run_clicked = st.button("⚡ Run Pixel-Diff Audit")

if run_clicked:
    candidate_endpoint = "/ui-v2" if "v2.0" in target_mode else "/ui-v1"
    with st.spinner("Capturing headless browser snapshots & computing pixel matrix..."):
        report = asyncio.run(
            run_visual_audit(
                baseline_url="http://127.0.0.1:8000/ui-v1",
                candidate_url=f"http://127.0.0.1:8000{candidate_endpoint}",
                threshold_percent=0.1,
            )
        )

    is_pass = report["status"] == "PASS"
    box_class = "metric-box" if is_pass else "metric-box-fail"
    status_color = "#00ff88" if is_pass else "#ff143c"

    m1, m2, m3 = st.columns(3)
    with m1:
        st.markdown(
            f'<div class="{box_class}"><div class="metric-label">AUDIT VERDICT</div>'
            f'<div class="metric-val" style="color:{status_color};">{report["status"]}</div></div>',
            unsafe_allow_html=True,
        )
    with m2:
        st.markdown(
            f'<div class="{box_class}"><div class="metric-label">PIXEL DRIFT %</div>'
            f'<div class="metric-val">{report["mismatch_percent"]}%</div></div>',
            unsafe_allow_html=True,
        )
    with m3:
        st.markdown(
            f'<div class="{box_class}"><div class="metric-label">CHANGED PIXELS</div>'
            f'<div class="metric-val">{report["mismatched_pixels"]:,}</div></div>',
            unsafe_allow_html=True,
        )

    st.markdown("<div style='height:12px;'></div>", unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown('<div class="card-header-bar">1. Baseline (v1.0 Golden)</div>', unsafe_allow_html=True)
        st.image(report["baseline_path"], use_container_width=True)
    with c2:
        st.markdown(f'<div class="card-header-bar">2. Candidate ({candidate_endpoint})</div>', unsafe_allow_html=True)
        st.image(report["candidate_path"], use_container_width=True)
    with c3:
        st.markdown('<div class="card-header-bar">3. Pixel-Diff Heatmap</div>', unsafe_allow_html=True)
        st.image(report["diff_path"], use_container_width=True)