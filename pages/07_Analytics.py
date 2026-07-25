from utils.auth import check_login
check_login()

import streamlit as st
import pandas as pd
import plotly.express as px

from database.db import (
    get_prediction_history,
    get_water_history,
    get_electricity_history,
    dashboard_overview
)

st.set_page_config(
    page_title="Analytics",
    page_icon="📊",
    layout="wide"
)


# =====================================================
# PROFESSIONAL ANALYTICS HEADER
# =====================================================

st.markdown(
    """
    <div style="
        background:linear-gradient(135deg,#0F172A,#7C3AED,#2563EB);
        padding:32px;
        border-radius:24px;
        color:white;
        margin-bottom:28px;
        box-shadow:0 12px 30px rgba(0,0,0,0.25);
    ">
        <h1 style="margin-bottom:10px;">📈 AI Sustainability Analytics Center</h1>
        <p style="font-size:17px;opacity:.95;">
            Real-time ESG analytics for waste, electricity, water and climate intelligence monitoring
        </p>
        <div style="display:flex;gap:18px;flex-wrap:wrap;font-size:14px;font-weight:600;margin-top:16px;">
            <span>🟢 Analytics Engine Active</span>
            <span>📊 Live Database Insights</span>
            <span>🌍 ESG Reporting</span>
            <span>🤖 AI Trend Analysis</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

overview = dashboard_overview()

# =====================================================
# LOAD REAL DATABASE DATA
# =====================================================

waste_df = get_prediction_history()
water_df = get_water_history()
electricity_df = get_electricity_history()

# Main dataframe for compatibility
df = waste_df

if waste_df.empty and water_df.empty and electricity_df.empty:
    st.info("No sustainability data available yet.")
    st.stop()

# -------------------------------------------------
# KPI Cards
# -------------------------------------------------

# =====================================================
# REAL ESG KPI OVERVIEW
# =====================================================

k1, k2, k3, k4 = st.columns(4)

with k1:
    st.metric(
        "♻ Waste Analyses",
        overview["waste_count"]
    )

with k2:
    st.metric(
        "💧 Water Tests",
        overview["water_count"]
    )

with k3:
    st.metric(
        "⚡ Energy Reports",
        overview["electricity_count"]
    )

with k4:
    st.metric(
        "🌍 ESG Score",
        f"{overview['overall_score']}%"
    )

st.divider()
# -------------------------------------------------
# Prediction Distribution
# -------------------------------------------------

# =====================================================
# REAL WASTE DISTRIBUTION
# =====================================================

st.subheader("♻ Real Waste Prediction Distribution")

fig = px.pie(
    waste_df,
    names="prediction",
    hole=0.55,
    title="Live Overflow Prediction Breakdown"
)

fig.update_layout(template="plotly_dark")

st.plotly_chart(fig, use_container_width=True)

# -------------------------------------------------
# Weather Analysis
# -------------------------------------------------

# =====================================================
# WEATHER IMPACT ANALYSIS
# =====================================================

st.subheader("🌦 Weather Impact on Waste Risk")

weather_chart = px.histogram(
    waste_df,
    x="weather",
    color="prediction",
    barmode="group",
    title="How weather conditions affect overflow predictions"
)

weather_chart.update_layout(template="plotly_dark")

st.plotly_chart(weather_chart, use_container_width=True)

# -------------------------------------------------
# Confidence Trend
# -------------------------------------------------

# =====================================================
# AI CONFIDENCE TREND
# =====================================================

st.subheader("🤖 AI Confidence Trend")

trend_df = waste_df.copy()
trend_df["created_at"] = pd.to_datetime(trend_df["created_at"])

trend = px.line(
    trend_df,
    x="created_at",
    y="confidence",
    markers=True,
    title="Prediction confidence over time"
)

trend.update_layout(template="plotly_dark")

st.plotly_chart(trend, use_container_width=True)

# -------------------------------------------------
# Raw Data
# -------------------------------------------------

# =====================================================
# REAL CARBON ANALYTICS
# =====================================================

if not electricity_df.empty:

    st.divider()
    st.subheader("⚡ Real Carbon Emission Analytics")

    elec_trend = electricity_df.copy()
    elec_trend["created_at"] = pd.to_datetime(elec_trend["created_at"])

    carbon_fig = px.line(
        elec_trend,
        x="created_at",
        y="carbon",
        markers=True,
        title="Carbon footprint from electricity usage"
    )

    carbon_fig.update_layout(template="plotly_dark")

    st.plotly_chart(carbon_fig, use_container_width=True)

st.subheader("Prediction Records")

st.dataframe(
    df,
    use_container_width=True,
    hide_index=True
)


st.divider()

# =====================================================
# AI EXECUTIVE INSIGHTS
# =====================================================

# =====================================================
# AI EXECUTIVE INSIGHTS
# =====================================================

overflow_count = len(
    waste_df[waste_df["prediction"] == "Overflow Expected"]
)

if len(waste_df) > 0:
    overflow_rate = round((overflow_count / len(waste_df)) * 100, 1)
else:
    overflow_rate = 0

safe_water = len(
    water_df[
        water_df["safety_status"]
        .astype(str)
        .str.contains("safe", case=False, na=False)
    ]
)

if len(water_df) > 0:
    water_safety_rate = round((safe_water / len(water_df)) * 100, 1)
else:
    water_safety_rate = 0


st.subheader("🧠 AI Executive Sustainability Insights")

st.markdown(
    f"""
    <div style="background:#0F172A;border:1px solid #2563EB;padding:24px;border-radius:20px;">
        <h3 style="color:white;">📋 Live AI Assessment</h3>
        <p style="color:#E5E7EB;">Waste overflow rate: <b style="color:#F59E0B;">{overflow_rate}%</b></p>
        <p style="color:#E5E7EB;">Water safety compliance: <b style="color:#22C55E;">{water_safety_rate}%</b></p>
        <p style="color:#E5E7EB;">Total AI analyses: <b style="color:#60A5FA;">{overview['ai_usage']}</b></p>
        <p style="color:#E5E7EB;">Carbon tracked: <b style="color:#F97316;">{overview['carbon']} kg</b></p>
        <p style="color:#E5E7EB;">ESG readiness score: <b style="color:#14B8A6;">{overview['overall_score']}%</b></p>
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
