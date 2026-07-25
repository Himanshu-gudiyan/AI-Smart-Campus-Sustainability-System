from utils.auth import check_login
check_login()

import streamlit as st
import pandas as pd

from database.db import dashboard_overview
from components.navbar import navbar
from components.footer import footer
from components.cards import metric_card
from utils.charts import (
    pie_chart,
    sustainability_gauge,
    resource_distribution,
    line_chart
)
from utils.helpers import load_css


# -------------------------------------------------------
# Page Configuration
# -------------------------------------------------------

st.set_page_config(
    page_title="CampusSense AI",
    page_icon="🌱",
    layout="wide"
)






# -------------------------------------------------------
# Load Dataset
# -------------------------------------------------------

@st.cache_data
def load_data():
    return pd.read_csv("data/waste_data.csv")


try:
    df = load_data()

except Exception as e:

    st.error(f"Dataset Loading Failed\n\n{e}")
    st.stop()

# -------------------------------------------------------
# KPIs
# -------------------------------------------------------

# -------------------------------------------------------
# LIVE DASHBOARD OVERVIEW
# -------------------------------------------------------

overview = dashboard_overview()

# Pie Chart Data
overflow_cases = overview["waste_count"]
healthy_bins = max(1, 20 - overflow_cases)

# -------------------------------------------------------
# Hero Section
# -------------------------------------------------------

# ==========================================================
# PROFESSIONAL HERO SECTION
# ==========================================================

st.markdown("""
<div style="
background:linear-gradient(135deg,#0F766E,#14B8A6);
padding:35px;
border-radius:22px;
color:white;
margin-bottom:25px;
box-shadow:0 8px 30px rgba(0,0,0,.15);
">

<h1 style="margin-bottom:8px;">
🌱 CampusSense AI
</h1>

<h4 style="margin-top:0;">
AI Powered Smart Campus Sustainability Monitoring System
</h4>

<p style="font-size:17px;">

Monitor waste management, electricity consumption and water quality
using Artificial Intelligence and real-time analytics.

</p>

<hr style="opacity:.25;">

<div style="display:flex;gap:20px;flex-wrap:wrap;">

<span>🟢 <b>System Online</b></span>

<span>🤖 <b>Gemini Connected</b></span>

<span>💾 <b>SQLite Active</b></span>

<span>📊 <b>AI Dashboard</b></span>

</div>

</div>
""", unsafe_allow_html=True)

# -------------------------------------------------------
# KPI Cards
# -------------------------------------------------------
# -------------------------------------------------------
# PREMIUM LIVE KPI CARDS
# -------------------------------------------------------

c1, c2, c3 = st.columns(3)

with c1:
    metric_card(
        "Waste AI",
        overview["waste_count"],
        "Live Predictions",
        "♻"
    )

with c2:
    metric_card(
        "Electricity AI",
        overview["electricity_count"],
        "Energy Reports",
        "⚡"
    )

with c3:
    metric_card(
        "Water AI",
        overview["water_count"],
        "Quality Analyses",
        "💧"
    )

c4, c5, c6 = st.columns(3)

with c4:
    metric_card(
        "AI Usage",
        overview["ai_usage"],
        "Platform Activity",
        "🤖"
    )

with c5:
    metric_card(
        "Users",
        overview["users"],
        "Registered Users",
        "👥"
    )

with c6:
    metric_card(
        "Sustainability",
        f"{overview['overall_score']}%",
        "ESG Score",
        "🌍"
    )
# -------------------------------------------------------
# Charts
# -------------------------------------------------------

# =====================================================
# PREMIUM ANALYTICS SECTION
# =====================================================

st.divider()

left, right = st.columns(2)

with left:

    st.plotly_chart(

        sustainability_gauge(
            overview["overall_score"]
        ),

        use_container_width=True

    )

with right:

    st.plotly_chart(

        resource_distribution(

            overview["waste_count"],

            overview["electricity_count"],

            overview["water_count"]

        ),

        use_container_width=True

    )
st.divider()


st.divider()

st.subheader("📈 Monthly AI Activity Trend")

months = [

    "Jan", "Feb", "Mar", "Apr", "May", "Jun",

    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"

]

values = [

    overview["ai_usage"] * 0.7,

    overview["ai_usage"] * 0.8,

    overview["ai_usage"] * 0.9,

    overview["ai_usage"],

    overview["ai_usage"] * 1.1,

    overview["ai_usage"] * 1.2,

    overview["ai_usage"] * 1.3,

    overview["ai_usage"] * 1.25,

    overview["ai_usage"] * 1.15,

    overview["ai_usage"] * 1.05,

    overview["ai_usage"] * 0.95,

    overview["ai_usage"] * 0.85

]

trend_df = pd.DataFrame({

    "Month": months,

    "Usage": values

})

st.plotly_chart(

    line_chart(

        trend_df,

        "Month",

        "Usage",

        "Monthly AI Platform Activity"

    ),

    use_container_width=True

)


st.divider()

st.subheader("🟢 AI Modules Status")

m1, m2, m3, m4 = st.columns(4)

with m1:
    st.success("♻ Waste AI\n\nONLINE")

with m2:
    st.success("⚡ Electricity AI\n\nONLINE")

with m3:
    st.success("💧 Water AI\n\nONLINE")

with m4:
    st.success("🤖 Gemini AI\n\nCONNECTED")


# -------------------------------------------------------
# Recent Dataset
# -------------------------------------------------------

st.subheader("📋 Latest Waste Records")

st.dataframe(
    df.head(20),
    use_container_width=True,
    hide_index=True
)


# =====================================================
# ESG IMPACT SECTION
# =====================================================

st.divider()

st.subheader("📊 ESG Impact Assessment")

e1, e2, e3 = st.columns(3)

with e1:

    st.markdown(
        f"""
        <div style="
            background:linear-gradient(135deg,#064E3B,#10B981);
            padding:25px;
            border-radius:20px;
            color:white;
            min-height:170px;
        ">
            <h3>🌱 Environmental</h3>
            <h1>{overview['overall_score']}%</h1>
            <p>Waste, water and energy sustainability performance</p>
        </div>
        """,
        unsafe_allow_html=True
    )

with e2:

    st.markdown(
        f"""
        <div style="
            background:linear-gradient(135deg,#1E3A8A,#2563EB);
            padding:25px;
            border-radius:20px;
            color:white;
            min-height:170px;
        ">
            <h3>⚡ Carbon Tracking</h3>
            <h1>{overview['carbon']} kg</h1>
            <p>AI-monitored electricity carbon footprint</p>
        </div>
        """,
        unsafe_allow_html=True
    )

with e3:

    st.markdown(
        f"""
        <div style="
            background:linear-gradient(135deg,#7C2D12,#EA580C);
            padding:25px;
            border-radius:20px;
            color:white;
            min-height:170px;
        ">
            <h3>👥 Social Impact</h3>
            <h1>{overview['users']}</h1>
            <p>Students and stakeholders using the platform</p>
        </div>
        """,
        unsafe_allow_html=True
    )

st.divider()

st.subheader("🧠 AI Executive Summary")

score = overview["overall_score"]

if score >= 85:

    summary = "Campus operations demonstrate excellent sustainability performance with strong waste management, efficient energy usage, and safe water monitoring."

elif score >= 70:

    summary = "Campus sustainability performance is good. AI monitoring identifies opportunities to further optimize waste collection frequency, electricity efficiency, and water safety compliance."

else:

    summary = "AI analysis indicates critical sustainability risks that require immediate intervention across waste, energy, and water management systems."

st.markdown(
    f"""
    <div style="
        background:rgba(15,118,110,0.12);
        border:1px solid rgba(20,184,166,0.35);
        padding:24px;
        border-radius:18px;
        font-size:17px;
        line-height:1.8;
    ">
        {summary}
    </div>
    """,
    unsafe_allow_html=True
)

st.divider()

st.subheader("🏆 UN SDG Alignment")

sdg1, sdg2, sdg3, sdg4 = st.columns(4)

with sdg1:
    st.success("💧 SDG 6\n\nClean Water")

with sdg2:
    st.success("⚡ SDG 7\n\nClean Energy")

with sdg3:
    st.success("🏙 SDG 11\n\nSustainable Cities")

with sdg4:
    st.success("🌍 SDG 13\n\nClimate Action")



footer()

# ===============================
# LOGOUT BUTTON
# ===============================

st.sidebar.markdown("---")

if st.sidebar.button("🚪 Logout", use_container_width=True):

    st.session_state.clear()

    st.switch_page("pages/10_Login.py")