import streamlit as st
from database.db import create_tables
from database.db import create_users_table
from authentication.session import is_logged_in
from components.sidebar import show_sidebar
from database.db import create_electricity_table

from database.db import create_water_table
from database.db import create_ai_usage_table

# -------------------------------------------------
# Page Configuration
# -------------------------------------------------

st.set_page_config(
    page_title="CampusSense AI",
    page_icon="🌱",
    layout="wide"
)


# -------------------------------------------------
# Create Database Tables
# -------------------------------------------------

# -------------------------------------------------
# Create Database Tables
# -------------------------------------------------

create_tables()
create_users_table()
create_electricity_table()
create_water_table()
create_ai_usage_table()

# if not is_logged_in():

#     st.switch_page("pages/10_Login.py")

# -------------------------------------------------
# Home Page
# -------------------------------------------------

# =====================================================
# PROFESSIONAL HOME PAGE
# =====================================================

from database.db import dashboard_overview

overview = dashboard_overview()

# =====================================================
# HERO SECTION
# =====================================================
# =====================================================
# USER NAME (Guest or Logged In User)
# =====================================================

user_name = st.session_state.get("name", "Guest")
st.markdown(
    f"""
    <div style="
        background:linear-gradient(135deg,#0F172A,#065F46,#14B8A6);
        padding:40px;
        border-radius:28px;
        color:white;
        margin-bottom:28px;
        box-shadow:0 20px 40px rgba(0,0,0,0.25);
    ">
        <h1 style="font-size:48px;margin-bottom:10px;">
            🌱 Welcome, {user_name}
        </h1>
        <p style="font-size:20px;opacity:.95;margin-bottom:8px;">
            AI Powered Smart Campus Sustainability Platform
        </p>
        <p style="font-size:16px;opacity:.85;margin-bottom:24px;">
            Integrated Waste, Electricity and Water Intelligence System for Climate Action, ESG Monitoring and Sustainable Campus Operations
        </p>
        <div style="display:flex;gap:18px;flex-wrap:wrap;font-size:15px;font-weight:600;">
            <span>🟢 System Online</span>
            <span>🤖 Gemini Connected</span>
            <span>💾 SQLite Active</span>
            <span>📊 Real-Time Analytics</span>
            <span>🌍 ESG Monitoring</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

# =====================================================
# LIVE SYSTEM OVERVIEW
# =====================================================

st.subheader("📊 Live Sustainability Overview")

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric("♻ Waste AI", overview["waste_count"])

with c2:
    st.metric("⚡ Electricity AI", overview["electricity_count"])

with c3:
    st.metric("💧 Water AI", overview["water_count"])

with c4:
    st.metric("🌍 ESG Score", f"{overview['overall_score']}%")

st.divider()

# =====================================================
# AI MODULES
# =====================================================

st.subheader("🚀 AI Sustainability Modules")

m1, m2, m3 = st.columns(3)

with m1:
    st.markdown(
        """
        <div style="background:#111827;padding:24px;border-radius:20px;border:1px solid #1F2937;min-height:220px;">
            <h2>♻ Waste AI</h2>
            <p>Predict waste overflow risk using machine learning, footfall analysis, weather patterns and operational intelligence.</p>
            <p style="color:#10B981;font-weight:600;">SDG 11 • Climate Action</p>
        </div>
        """,
        unsafe_allow_html=True
    )

with m2:
    st.markdown(
        """
        <div style="background:#111827;padding:24px;border-radius:20px;border:1px solid #1F2937;min-height:220px;">
            <h2>⚡ Electricity AI</h2>
            <p>Analyze energy consumption, carbon emissions, efficiency scores and sustainability opportunities in real time.</p>
            <p style="color:#F59E0B;font-weight:600;">SDG 7 • Clean Energy</p>
        </div>
        """,
        unsafe_allow_html=True
    )

with m3:
    st.markdown(
        """
        <div style="background:#111827;padding:24px;border-radius:20px;border:1px solid #1F2937;min-height:220px;">
            <h2>💧 Water AI</h2>
            <p>Use Gemini Vision AI to assess water quality, pollution indicators, safety status and sustainability recommendations.</p>
            <p style="color:#2563EB;font-weight:600;">SDG 6 • Clean Water</p>
        </div>
        """,
        unsafe_allow_html=True
    )

st.divider()

# =====================================================
# ESG IMPACT SNAPSHOT
# =====================================================

st.subheader("🌍 ESG Impact Snapshot")

e1, e2, e3 = st.columns(3)

with e1:
    st.metric("⚡ Carbon Tracked", f"{overview['carbon']} kg")

with e2:
    st.metric("🤖 AI Analyses", overview["ai_usage"])

with e3:
    st.metric("👥 Platform Users", overview["users"])

st.divider()

# =====================================================
# SDG ALIGNMENT
# =====================================================

st.subheader("🏆 UN Sustainable Development Goals")

s1, s2, s3, s4 = st.columns(4)

with s1:
    st.success("💧 SDG 6\n\nClean Water")

with s2:
    st.success("⚡ SDG 7\n\nClean Energy")

with s3:
    st.success("🏙 SDG 11\n\nSustainable Cities")

with s4:
    st.success("🌍 SDG 13\n\nClimate Action")

st.divider()

# =====================================================
# AI CLIMATE MISSION
# =====================================================

st.subheader("🧠 AI Climate Mission")

st.markdown(
    """
    <div style="
        background:rgba(15,118,110,0.12);
        border:1px solid rgba(20,184,166,0.35);
        padding:26px;
        border-radius:20px;
        font-size:17px;
        line-height:1.8;
    ">
        <b>CampusSense AI</b> transforms traditional campus management into a predictive sustainability intelligence system.
        By combining machine learning, computer vision, environmental analytics and ESG reporting, the platform enables institutions to reduce waste overflow, optimize energy consumption, improve water safety and support evidence-based climate action decisions.
    </div>
    """,
    unsafe_allow_html=True
)

st.divider()

# =====================================================
# QUICK ACTIONS
# =====================================================

st.subheader("⚡ Quick Actions")

q1, q2, q3 = st.columns(3)

with q1:
    st.page_link(
        "pages/04_Waste_AI.py",
        label="♻ Run Waste Assessment"
    )

with q2:
    st.page_link(
        "pages/03_Electricity_AI.py",
        label="⚡ Analyze Energy Report"
    )

with q3:
    st.page_link(
        "pages/02_Water_AI.py",
        label="💧 Analyze Water Quality"
    )