from utils.auth import check_login
check_login()

import streamlit as st
import pandas as pd
from database.db import (
    get_prediction_history,
    get_electricity_history
)

st.set_page_config(
    page_title="Prediction History",
    page_icon="📋",
    layout="wide"
)

# =====================================================
# PROFESSIONAL OPERATIONS HERO
# =====================================================

# =====================================================
# PROFESSIONAL OPERATIONS HERO
# =====================================================

st.markdown(
    """
    <div style="
        background:linear-gradient(135deg,#0F172A,#1D4ED8,#2563EB);
        padding:30px;
        border-radius:24px;
        color:white;
        margin-bottom:25px;
        box-shadow:0 12px 30px rgba(0,0,0,0.25);
    ">
        <h1 style="margin-bottom:8px;">📋 AI Operations Intelligence Center</h1>
        <p style="font-size:17px;opacity:.95;">
            Real-time monitoring of waste overflow predictions, electricity analyses, water intelligence records and AI sustainability audit trails from the CampusSense operational database.
        </p>
        <div style="display:flex;gap:18px;flex-wrap:wrap;font-size:14px;font-weight:600;margin-top:16px;">
            <span>🟢 Live Database Sync</span>
            <span>📊 Operations Audit Trail</span>
            <span>⚡ Real-Time Monitoring</span>
            <span>🌍 ESG Compliance Logs</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

st.divider()


tab1, tab2, tab3 = st.tabs([
    "♻ Waste Operations",
    "⚡ Energy Intelligence",
    "💧 Water Intelligence"
])

waste_df = get_prediction_history()

electricity_df = get_electricity_history()

# ----------------------------
# KPIs
# ----------------------------

with tab1:
    st.markdown(
        """
        <div style="
            background:#0F172A;
            border:1px solid #1E40AF;
            padding:18px;
            border-radius:18px;
            margin-bottom:18px;
        ">
            <h3 style="color:white;margin:0 0 6px 0;">♻ Waste Operations Intelligence</h3>
            <p style="color:#CBD5E1;margin:0;">
                Monitoring smart bin fill levels, footfall impact, weather influence and AI overflow prediction confidence across campus zones.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
    st.subheader("♻ Waste AI History")

    if waste_df.empty:

        st.info("No Waste AI history found.")

    else:

        # =====================================================
        # KPI CARDS
        # =====================================================

        col1, col2, col3 = st.columns(3)

        overflow_count = len(
            waste_df[waste_df["prediction"] == "Overflow Expected"]
        )

        avg_conf = round(waste_df["confidence"].mean(), 2) if len(waste_df) else 0

        with col1:
            st.metric("📄 Total Predictions", len(waste_df))

        with col2:
            st.metric("🚨 Overflow Alerts", overflow_count)

        with col3:
            st.metric("🎯 Avg AI Confidence", f"{avg_conf}%")


        # =====================================================
        # LIVE OPERATIONS LOG HEADER
        # =====================================================

        st.markdown(
            """
            <div style="
                background:#0B1220;
                border:1px solid #2563EB;
                padding:18px;
                border-radius:18px;
                margin-top:18px;
                margin-bottom:14px;
            ">
                <h3 style="color:white;margin:0 0 8px 0;">🧾 Live Operations Audit Log</h3>
                <p style="color:#CBD5E1;margin:0;font-size:14px;line-height:1.6;">
                    Time-stamped AI prediction records synchronized from the CampusSense SQLite operations database for waste overflow monitoring, footfall impact analysis, weather intelligence and ESG audit traceability.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )



overflow_count = len(
    waste_df[waste_df["prediction"] == "Overflow Expected"]
)

avg_conf = round(waste_df["confidence"].mean(), 2) if len(waste_df) else 0

st.dataframe(
            waste_df[[ 
                "footfall",
                "weather",
                "weekend",
                "prediction",
                "confidence",
                "created_at"
            ]],
            use_container_width=True,
            hide_index=True
        )

st.download_button(

            "⬇ Download Operations Audit Log (CSV)",

            waste_df.to_csv(index=False).encode(),

            "waste_history.csv"

        )
            # =====================================================
        # AI EXECUTIVE INSIGHTS
        # =====================================================

# =====================================================
# AI EXECUTIVE INSIGHTS
# =====================================================

# =====================================================
# AI EXECUTIVE INSIGHTS
# =====================================================

overflow_rate = round((overflow_count / len(waste_df)) * 100, 1) if len(waste_df) else 0

st.markdown(
    f"""
    <div style="background:linear-gradient(135deg,#111827,#0F172A);border:1px solid rgba(37,99,235,0.35);padding:22px;border-radius:20px;margin-top:18px;">
        <h3 style="color:white;margin-bottom:14px;">🧠 AI Executive Operations Insights</h3>
        <p style="color:#E5E7EB;font-size:15px;line-height:1.9;">
            Overflow alert rate: <b style="color:#F59E0B;">{overflow_rate}%</b><br>
            Average prediction confidence: <b style="color:#60A5FA;">{avg_conf}%</b><br>
            Operational records analyzed: <b style="color:#22C55E;">{len(waste_df)}</b><br>
            ESG monitoring status: <b style="color:#14B8A6;">ACTIVE</b>
        </p>
        <hr style="border-color:rgba(59,130,246,0.25);margin:18px 0;">
        <p style="color:#CBD5E1;font-size:14px;line-height:1.7;margin:0;">
            These insights are generated from live CampusSense operational records and provide practical evidence for smart-campus ESG monitoring, waste collection optimization, carbon reporting and climate action audit readiness.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

with tab2:

    st.subheader("⚡ Electricity AI History")

    st.markdown(
        """
        <div style="
            background:#0F172A;
            border:1px solid #2563EB;
            padding:18px;
            border-radius:18px;
            margin-bottom:18px;
        ">
            <h3 style="color:white;margin:0 0 6px 0;">⚡ Energy Intelligence Operations</h3>
            <p style="color:#CBD5E1;margin:0;">
                Monitoring AI-based electricity consumption analysis, carbon footprint estimation, appliance efficiency assessment and energy optimization recommendations across campus facilities.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    if electricity_df.empty:

        st.info("No Electricity Analysis Found.")

    else:

        st.metric(

            "Total Analysis",

            len(electricity_df)

        )

        st.dataframe(

            electricity_df,

            use_container_width=True,

            hide_index=True

        )

        st.download_button(

            "⬇ Download Electricity History",

            electricity_df.to_csv(index=False).encode(),

            "electricity_history.csv"

        )


# =====================================================
# WATER TAB
# =====================================================

with tab3:

    st.markdown(
        """
        <div style="
            background:#0F172A;
            border:1px solid #2563EB;
            padding:18px;
            border-radius:18px;
            margin-bottom:18px;
        ">
            <h3 style="color:white;margin:0 0 6px 0;">💧 Water Intelligence Operations</h3>
            <p style="color:#CBD5E1;margin:0;">
                Water quality analysis records, pollution risk assessments, safety compliance status and Gemini Vision monitoring history will appear here.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.info("💧 Water Intelligence history integration is ready for live database synchronization.")

# ===============================
# LOGOUT BUTTON
# ===============================

st.sidebar.markdown("---")

if st.sidebar.button("🚪 Logout", use_container_width=True):

    st.session_state.clear()

    st.switch_page("pages/10_Login.py")