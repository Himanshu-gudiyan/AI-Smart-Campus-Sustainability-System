import streamlit as st
import pandas as pd
from utils.auth import check_login
check_login()


from database.db import get_prediction_history
from ai.gemini import generate_ai_response

st.set_page_config(
    page_title="AI Report",
    page_icon="📄",
    layout="wide"
)



# =====================================================
# PROFESSIONAL REPORT HERO
# =====================================================

hero = st.container(border=True)

# =====================================================
# ENTERPRISE REPORT HERO
# =====================================================

# =====================================================
# ENTERPRISE REPORT HERO
# =====================================================
# Values for AI insights
# =====================================================
# ENTERPRISE REPORT HERO
# =====================================================

st.markdown(
    """
    <div style="
        background:linear-gradient(135deg,#4C1D95,#9A3412,#EA580C);
        padding:32px;
        border-radius:26px;
        color:white;
        margin-bottom:28px;
        box-shadow:0 16px 36px rgba(0,0,0,0.28);
    ">
        <h1 style="margin-bottom:10px;font-size:42px;">
            📄 AI Sustainability Intelligence Report
        </h1>
        <p style="font-size:18px;opacity:.95;line-height:1.6;">
            Executive ESG, carbon, water, energy and climate-action reporting engine powered by live CampusSense operational intelligence and AI analytics.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)


df = get_prediction_history()

if df.empty:
    st.warning("No prediction history available.")
    st.stop()

# =====================================================
# REPORT DATA STATUS
# =====================================================

s1, s2, s3 = st.columns(3)

with s1:
    st.metric("📄 Prediction Records", len(df))

with s2:
    overflow_count = len(df[df["prediction"] == "Overflow Expected"])
    st.metric("🚨 Overflow Alerts", overflow_count)

with s3:
    avg_conf = round(df["confidence"].mean(), 1) if len(df) else 0
    st.metric("🎯 Avg AI Confidence", f"{avg_conf}%")
# =====================================================
# EXECUTIVE INSIGHT SUMMARY
# =====================================================

insight_col1, insight_col2 = st.columns(2)

with insight_col1:

    st.info(
        f"""
### 📊 Live ESG Snapshot

- Total AI Records: **{len(df)}**
- Overflow Risk Events: **{overflow_count}**
- Average Model Confidence: **{avg_conf}%**
- Reporting Framework: **ESG + SDG**
"""
    )

with insight_col2:

    risk_level = "Low"
    if overflow_count > 10:
        risk_level = "High"
    elif overflow_count > 3:
        risk_level = "Medium"

    st.warning(
        f"""
### 🚨 Operational Risk Status

- Current Risk Level: **{risk_level}**
- Monitoring Status: **Active**
- AI Validation: **Enabled**
- Data Source: **Live SQLite Database**
"""
    )
st.divider()


# =====================================================
# REPORT CONFIGURATION
# =====================================================

st.subheader("⚙ Executive Report Configuration")

c1, c2 = st.columns(2)

with c1:

    report_type = st.selectbox(
        "📋 Report Type",
        [
            "ESG Executive Summary",
            "Carbon & Energy Report",
            "Water Sustainability Report",
            "Waste Operations Report",
            "SDG Impact Assessment",
            "Comprehensive Campus Report"
        ]
    )

with c2:

    reporting_period = st.selectbox(
        "📅 Reporting Period",
        [
            "Last 7 Days",
            "Last 30 Days",
            "Current Semester",
            "Academic Year"
        ]
    )

st.info(
    "The AI report uses live database records and generates a presentation-ready sustainability document suitable for internships, hackathons, ESG submissions and smart-campus demonstrations."
)

st.divider()

if st.button(
    "🚀 Generate Executive AI Sustainability Report",
    use_container_width=True,
    type="primary"
):

    # =====================================================
    # BUILD PROMPT
    # =====================================================

    prompt = f"""
You are CampusSense AI, an enterprise ESG and Sustainability Reporting Assistant.

Generate a professional executive sustainability report using the following live campus operational data.

Report Type: {report_type}
Reporting Period: {reporting_period}

Dataset Summary:
- Total AI Predictions: {len(df)}
- Overflow Alerts: {overflow_count}
- Average AI Confidence: {avg_conf}%

The report must include:

## 1. Executive Summary

## 2. Operational Findings
- Waste management performance
- Electricity and carbon observations
- Water sustainability observations

## 3. ESG Assessment
- Environmental
- Social
- Governance

## 4. SDG Alignment
- SDG 6
- SDG 7
- SDG 11
- SDG 13

## 5. Risk & Compliance Status

## 6. Recommended Actions
- Immediate (0–7 days)
- Short-term (30 days)
- Long-term (semester/year)

## 7. Expected Measurable Outcomes
Use realistic KPIs, percentages and operational indicators suitable for an Indian smart-campus implementation.

Keep the report concise, professional, presentation-ready and evidence-based.
"""

    with st.spinner("🤖 Gemini AI is generating executive sustainability report..."):

        report = generate_ai_response(prompt)

    # =====================================================
    # EXECUTIVE REPORT OUTPUT
    # =====================================================

    st.success("✅ Executive ESG report generated successfully")

    st.subheader("📑 AI Executive Sustainability Report")

    st.markdown(report)

    st.divider()

    # =====================================================
    # REPORT EXPORT
    # =====================================================

    st.download_button(
        label="📥 Download Executive Report (.txt)",
        data=report,
        file_name="CampusSense_Executive_Sustainability_Report.txt",
        mime="text/plain",
        use_container_width=True
    )
# ===============================
# LOGOUT BUTTON
# ===============================

st.sidebar.markdown("---")

if st.sidebar.button("🚪 Logout", use_container_width=True):

    st.session_state.clear()

    st.switch_page("pages/10_Login.py")