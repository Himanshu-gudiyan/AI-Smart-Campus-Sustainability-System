import streamlit as st
from utils.auth import check_login

check_login()
from admin.auth import (
    login,
    logout,
    check_login
)

from admin.admin_utils import (
    total_predictions,
    delete_all_predictions,
    get_all_predictions
)

st.set_page_config(
    page_title="Admin Panel",
    page_icon="🛠️",
    layout="wide"
)

# =====================================================
# PREMIUM ADMIN HERO
# =====================================================

# =====================================================
# PREMIUM ADMIN HERO
# =====================================================

st.markdown(
    """
    <div style="
        background:linear-gradient(135deg,#111827,#7C2D12,#EA580C);
        padding:30px;
        border-radius:24px;
        color:white;
        margin-bottom:25px;
        box-shadow:0 12px 30px rgba(0,0,0,0.25);
    ">
        <h1 style="margin-bottom:8px;">🛡️ AI Administration Center</h1>
        <p style="font-size:17px;opacity:.95;">
            Secure administrator portal for monitoring CampusSense AI operations,
            managing platform access, reviewing AI intelligence and supervising
            sustainability monitoring services.
        </p>
        <div style="display:flex;gap:18px;flex-wrap:wrap;font-size:14px;font-weight:600;margin-top:16px;">
            <span>🟢 Admin Console</span>
            <span>🔐 Secure Access</span>
            <span>🤖 AI Platform</span>
            <span>📊 System Monitoring</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)


st.markdown(
    """
    <div style="
        background:#111827;
        border:1px solid #1F2937;
        padding:18px;
        border-radius:18px;
        margin-bottom:18px;
    ">
        <h3 style="color:white;margin:0 0 6px 0;">🔐 Administrator Authentication</h3>
        <p style="color:#9CA3AF;margin:0;">
            Only authorized administrators can access the CampusSense AI
            management console and operational dashboard.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

if not check_login():

    login()

    st.stop()

st.title("🛠️ CampusSense Admin Panel")

st.success("Administrator Access")

logout()

st.divider()

st.metric(
    "Total Predictions",
    total_predictions()
)

st.divider()

st.subheader("Prediction Database")

df = get_all_predictions()

st.dataframe(
    df,
    use_container_width=True,
    hide_index=True
)

st.divider()

if st.button("🗑 Delete All Predictions"):

    delete_all_predictions()

    st.success("Database Cleared Successfully")

    st.rerun()

# =====================================================
# FOOTER
# =====================================================

st.divider()

st.markdown(
    """
    <div style="
        text-align:center;
        padding:20px;
        color:#94A3B8;
        font-size:14px;
        line-height:1.8;
    ">
        🛡️ <b>CampusSense AI Admin Portal</b><br>
        Secure Authentication • AI Platform Management • ESG Operations • Smart Campus Intelligence
        <br><br>
        <span style="font-size:13px;color:#64748B;">
            © 2026 CampusSense AI | Enterprise Sustainability Monitoring System
        </span>
    </div>
    """,
    unsafe_allow_html=True
)


# ===============================
# LOGOUT BUTTON
# ===============================

st.sidebar.markdown("---")

if st.sidebar.button("🚪 Logout", use_container_width=True):

    st.session_state.clear()

    st.switch_page("pages/10_Login.py")