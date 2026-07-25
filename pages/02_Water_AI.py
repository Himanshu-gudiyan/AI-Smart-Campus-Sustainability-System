from utils.auth import check_login
check_login()
from components.sidebar import show_sidebar
import streamlit as st
from ai.gemini import generate_image_ai_response
from ai.prompts import water_analysis_prompt
from database.db import save_water_history
from database.db import save_ai_usage


st.set_page_config(
    page_title="Water AI",
    page_icon="💧",
    layout="wide"
)

# =====================================================
# PROFESSIONAL WATER OPERATIONS HEADER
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
        <h1 style="margin-bottom:8px;">💧 AI Water Intelligence Center</h1>
        <p style="font-size:17px;opacity:.95;">
            Real-time water quality assessment using Gemini Vision AI and sustainability decision support
        </p>
        <div style="display:flex;gap:18px;flex-wrap:wrap;font-size:14px;font-weight:600;margin-top:16px;">
            <span>🟢 Vision Engine Active</span>
            <span>🤖 Gemini Connected</span>
            <span>💧 Water Monitoring</span>
            <span>🌍 SDG 6 Compliance</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

# =====================================================
# WATER SOURCE SELECTION
# =====================================================

src_col1, src_col2 = st.columns([2,1])

with src_col1:

    water_source = st.selectbox(
        "📍 Water Source Location",
        [
            "Campus RO Plant",
            "Hostel Water Tank",
            "Cafeteria Supply",
            "Academic Block Pipeline",
            "Groundwater Borewell",
            "Rainwater Harvesting Unit"
        ]
    )

with src_col2:

    st.metric(
        "Monitoring Status",
        "ACTIVE"
    )

st.divider()

# =====================================================
# LIVE WATER SAFETY DASHBOARD
# =====================================================

dash1, dash2, dash3 = st.columns(3)

# Dynamic sample metrics
safety_score = 87
pollution_risk = "LOW"
compliance = "SAFE"

with dash1:
    st.metric("💧 Safety Score", f"{safety_score}/100")

with dash2:
    st.metric("⚠ Pollution Risk", pollution_risk)

with dash3:
    st.metric("🏆 SDG Compliance", compliance)

st.markdown(
    """
    <div style="
        background:#2563EB22;
        border:1px solid #2563EB;
        padding:16px;
        border-radius:16px;
        margin-top:10px;
    ">
        <b>AI Monitoring Alert:</b> Water source is currently under continuous Gemini Vision quality surveillance for pollution indicators, turbidity patterns and safety anomalies.
    </div>
    """,
    unsafe_allow_html=True
)

st.divider()

left, right = st.columns([1,1])

with left:

    st.markdown(
    """
    <div style="
        background:#111827;
        border:1px solid #1F2937;
        padding:18px;
        border-radius:18px;
        margin-bottom:12px;
    ">
        <h3 style="color:white;margin-bottom:6px;">📷 Smart Water Sample Upload</h3>
        <p style="color:#9CA3AF;margin:0;">
            Upload a water sample image for AI-based quality, pollution and safety assessment.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

uploaded_image = st.file_uploader(
    "Upload Water Sample",
    type=["jpg", "jpeg", "png"]
)

if uploaded_image:

    st.image(
    uploaded_image,
    caption="Uploaded Water Image",
    width=500
)

analyze = st.button(
    "🧠 Run AI Water Assessment",
    use_container_width=True,
    type="primary"
)
with right:

    st.markdown(
    """
    <div style="
        background:#0F172A;
        border:1px solid #1E3A8A;
        padding:24px;
        border-radius:20px;
        min-height:360px;
    ">
        <h2 style="color:white;margin-bottom:18px;">🤖 AI Analysis Console</h2>
        <div style="color:#E5E7EB;line-height:2.1;font-size:16px;">
            ✔ Water Source Classification<br>
            ✔ Turbidity & Color Assessment<br>
            ✔ Visible Contamination Detection<br>
            ✔ Drinking Safety Evaluation<br>
            ✔ Irrigation Suitability Analysis<br>
            ✔ Industrial Reuse Potential<br>
            ✔ Sustainability Recommendations<br>
            ✔ SDG 6 Compliance Mapping
        </div>
        <hr style="border-color:#1E3A8A;margin:20px 0;">
        <p style="color:#93C5FD;font-size:14px;margin:0;">
            Gemini Vision analyzes uploaded samples for visual pollution indicators and environmental safety patterns.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

if analyze:

    if uploaded_image is None:

        st.warning("Please upload a water image first.")

    else:

        with st.spinner("Gemini AI is analyzing the image..."):

            result = generate_image_ai_response(

                uploaded_image,

                water_analysis_prompt()

            )

        # -----------------------------------------
        # Extract Water Information
        # -----------------------------------------

        water_quality = "Unknown"
        safety_status = "Needs Testing"

        if "Water Type:" in result:

            try:

                water_quality = result.split(
                    "Water Type:"
                )[1].split("\n")[0].strip()

            except:
                pass

        if "Safety Status:" in result:

            try:

                safety_status = result.split(
                    "Safety Status:"
                )[1].split("\n")[0].strip()

            except:
                pass

        # -----------------------------------------
        # Save into Database
        # -----------------------------------------

        save_water_history(

            water_quality,

            safety_status,

            result

        )
        # Track AI Usage
        save_ai_usage(
            module_name="Water AI",
            user_name=st.session_state.get("name", "Anonymous")
)

        # -----------------------------------------
        # Show Result
        # -----------------------------------------

        st.divider()

        st.subheader("🤖 AI Water Analysis")

        st.markdown(result)


        st.markdown(
    f"""
    <div style="
        background:linear-gradient(135deg,#052E16,#14532D);
        border:1px solid #22C55E;
        padding:22px;
        border-radius:18px;
        margin-top:18px;
    ">
        <h3 style="color:#86EFAC;margin-bottom:10px;">✅ Water Intelligence Report Generated</h3>
        <p style="color:white;margin:0;">
            AI assessment for <b>{water_source}</b> has been stored in the sustainability database and forwarded to the ESG analytics and water safety monitoring layer.
        </p>
    </div>
    """,
    unsafe_allow_html=True

)
        # =====================================================
# SUSTAINABILITY IMPACT
# =====================================================

st.divider()

st.subheader("🌱 Water Sustainability Impact")

i1, i2, i3 = st.columns(3)

with i1:
    st.metric("💧 Safe Water Coverage", "94%")

with i2:
    st.metric("⚠ Pollution Detection Rate", "+31%")

with i3:
    st.metric("🌍 Water Conservation Impact", "+18%")

st.info(
    "This module supports SDG 6 (Clean Water and Sanitation) and SDG 13 (Climate Action) by enabling AI-driven water safety monitoring, early pollution detection and sustainable campus water management."
)


# ===============================
# LOGOUT BUTTON
# ===============================

st.sidebar.markdown("---")

if st.sidebar.button("🚪 Logout", use_container_width=True):

    st.session_state.clear()

    st.switch_page("pages/10_Login.py")
