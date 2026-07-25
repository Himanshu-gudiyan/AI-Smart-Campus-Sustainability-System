from utils.auth import check_login
check_login()

import streamlit as st
import joblib
import pandas as pd
from database.db import save_prediction
from ai.gemini import generate_ai_response
from ai.prompts import waste_analysis_prompt
from components.sidebar import show_sidebar

st.set_page_config(
    page_title="Waste AI",
    page_icon="♻",
    layout="wide"
)



# =====================================================
# PROFESSIONAL OPERATIONS HEADER
# =====================================================

st.markdown(
    """
    <div style="
        background:linear-gradient(135deg,#0F172A,#065F46,#14B8A6);
        padding:30px;
        border-radius:24px;
        color:white;
        margin-bottom:25px;
        box-shadow:0 12px 30px rgba(0,0,0,0.25);
    ">
        <h1 style="margin-bottom:8px;">♻ AI Waste Operations Center</h1>
        <p style="font-size:17px;opacity:.95;">
            Real-time campus waste overflow prediction using Machine Learning + Gemini AI decision support
        </p>
        <div style="display:flex;gap:18px;flex-wrap:wrap;font-size:14px;font-weight:600;margin-top:16px;">
            <span>🟢 ML Engine Active</span>
            <span>🤖 Gemini Connected</span>
            <span>📍 Campus Monitoring</span>
            <span>⚡ Real-Time Prediction</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

# ----------------------------------------------------
# Load Model
# ----------------------------------------------------

@st.cache_resource
def load_resources():
    model = joblib.load("models/waste_model.pkl")
    weather_encoder = joblib.load("models/weather_encoder.pkl")
    weekend_encoder = joblib.load("models/weekend_encoder.pkl")
    return model, weather_encoder, weekend_encoder


model, weather_encoder, weekend_encoder = load_resources()

st.divider()

# =====================================================
# CAMPUS ZONE SELECTION
# =====================================================

zone_col1, zone_col2 = st.columns([2,1])

with zone_col1:

    campus_zone = st.selectbox(
        "📍 Campus Zone",
        [
            "Academic Block A",
            "Academic Block B",
            "Hostel Area",
            "Cafeteria Zone",
            "Library Complex",
            "Sports Ground"
        ]
    )

with zone_col2:

    st.metric(
        "Zone Status",
        "MONITORED"
    )

st.divider()



# ----------------------------------------------------
# Input Section
# ----------------------------------------------------

col1, col2 = st.columns(2)

with col1:
    fill_level = st.slider(
        "Bin Fill Level (%)",
        0,
        100,
        65
    )

    footfall = st.number_input(
    "👥 Daily Students & Visitors",
    min_value=0,
    value=450,
    step=50,
    help="Approximate number of students, staff and visitors passing through this zone today"
)

with col2:

    weather = st.selectbox(
        "Weather",
        ["Sunny", "Cloudy", "Rainy"]
    )

    weekend = st.selectbox(
        "Weekend",
        ["No", "Yes"]
    )

# =====================================================
# LIVE RISK DASHBOARD
# =====================================================

risk_col1, risk_col2, risk_col3 = st.columns(3)

# Dynamic risk calculation
if fill_level >= 85:
    risk_level = "CRITICAL"
    risk_color = "#DC2626"
    risk_score = 95
elif fill_level >= 70:
    risk_level = "HIGH"
    risk_color = "#EA580C"
    risk_score = 78
elif fill_level >= 50:
    risk_level = "MEDIUM"
    risk_color = "#D97706"
    risk_score = 58
else:
    risk_level = "LOW"
    risk_color = "#16A34A"
    risk_score = 32

with risk_col1:
    st.metric("🚨 Risk Level", risk_level)

with risk_col2:
    st.metric("📊 Fill Level", f"{fill_level}%")

with risk_col3:
    st.metric("🎯 AI Risk Score", f"{risk_score}/100")

st.markdown(
    f"""
    <div style="
        background:{risk_color}22;
        border:1px solid {risk_color};
        padding:16px;
        border-radius:16px;
        margin-top:10px;
    ">
        <b>AI Monitoring Alert:</b> {campus_zone} is currently classified as <b>{risk_level}</b> risk for waste overflow.
    </div>
    """,
    unsafe_allow_html=True
)

st.divider()

# ----------------------------------------------------
# Prediction
# ----------------------------------------------------

predict = st.button(
    "🧠 Run AI Overflow Assessment",
    use_container_width=True,
    type="primary"
)

if predict:

    weather_value = weather_encoder.transform([weather])[0]
    weekend_value = weekend_encoder.transform([weekend])[0]

    X = pd.DataFrame(
        [[
            fill_level,
            footfall,
            weather_value,
            weekend_value
        ]],
        columns=[
            "Fill_Level",
            "Footfall",
            "Weather",
            "Weekend"
        ]
    )

    prediction = model.predict(X)[0]
    probability = model.predict_proba(X)[0]

    overflow_probability = probability[1] * 100

    st.subheader("Prediction Result")

    if prediction == 1:

        st.error("🚨 Overflow Expected")

        result = "Overflow Expected"

    else:

        st.success("✅ No Overflow Expected")

        result = "No Overflow"

    st.metric(
        "Confidence",
        f"{overflow_probability:.2f}%"
    )

    st.divider()

    st.subheader("🤖 Gemini AI Analysis")

    prompt = waste_analysis_prompt(
        fill_level,
        footfall,
        weather,
        weekend,
        result
    )

    with st.spinner("Analyzing..."):

        response = generate_ai_response(prompt)

    st.write(response)

    # ------------------------------------------
# Save Prediction to Database
# ------------------------------------------
    save_prediction(
        fill_level=fill_level,
        footfall=footfall,
        weather=weather,
        weekend=weekend,
        prediction=result,
        confidence=round(overflow_probability, 2),
        ai_report=response
    )

st.markdown(
    f"""
    <div style="
        background:linear-gradient(135deg,#052E16,#14532D);
        border:1px solid #22C55E;
        padding:22px;
        border-radius:18px;
        margin-top:18px;
    ">
        <h3 style="color:#86EFAC;margin-bottom:10px;">✅ AI Assessment Completed</h3>
        <p style="color:white;margin:0;">
            Prediction for <b>{campus_zone}</b> has been stored in the sustainability database and forwarded to the operations analytics layer for ESG reporting.
        </p>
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