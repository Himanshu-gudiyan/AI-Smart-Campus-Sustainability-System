import streamlit as st

from database.db import register_user
from authentication.hash_password import hash_password

st.set_page_config(
    page_title="Create Account",
    page_icon="📝",
    layout="centered"
)
#st.markdown("Create an account to access AI-powered campus sustainability features.")

# =====================================================
# PREMIUM SIGNUP HERO
# =====================================================

st.markdown(
    """
    <div style="
        background:linear-gradient(135deg,#0F172A,#0F766E,#14B8A6);
        padding:34px;
        border-radius:26px;
        color:white;
        margin-bottom:28px;
        box-shadow:0 14px 34px rgba(0,0,0,0.28);
    ">
        <h1 style="margin-bottom:10px;font-size:42px;">📝 Create Your CampusSense AI Account</h1>
        <p style="font-size:18px;opacity:.95;line-height:1.6;margin-bottom:18px;">
            Join the smart-campus sustainability platform powered by AI, ESG intelligence, carbon analytics and real-time operational monitoring.
        </p>
        <div style="display:flex;gap:18px;flex-wrap:wrap;font-size:14px;font-weight:600;margin-top:12px;">
            <span>🟢 Secure Registration</span>
            <span>🤖 AI Platform Access</span>
            <span>📊 ESG Dashboard Ready</span>
            <span>🌍 Smart Campus Network</span>
        </div>

    </div>
    """,
    unsafe_allow_html=True
)

with st.form("signup_form"):
    st.markdown(
        """
        <div style="
            background:#111827;
            border:1px solid #1F2937;
            padding:18px;
            border-radius:18px;
            margin-bottom:18px;
        ">
            <h3 style="color:white;margin:0 0 6px 0;">🔐 Secure Registration Console</h3>
            <p style="color:#9CA3AF;margin:0;">
                Create your account to access AI sustainability analytics, ESG reporting, SDG monitoring and smart-campus operational intelligence.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

        # =====================================================
    # ACCOUNT DETAILS
    # =====================================================

    st.markdown("### 👤 Account Information")

    col1, col2 = st.columns(2)

    with col1:
        full_name = st.text_input(
            "👤 Full Name",
            placeholder="Enter your full name"
        )

        college = st.text_input(
            "🏫 College / Institution",
            placeholder="Shri Ram Group of Colleges"
        )

    with col2:
        email = st.text_input(
            "📧 Email Address",
            placeholder="name@example.com"
        )

        role = st.selectbox(
            "🎓 Role",
            ["Student", "Faculty", "Administrator", "Researcher"]
        )

    st.divider()

    # =====================================================
    # SECURITY SETUP
    # =====================================================

    st.markdown("### 🔑 Security Setup")

    p1, p2 = st.columns(2)

    with p1:
        password = st.text_input(
            "🔒 Create Password",
            type="password",
            placeholder="Minimum 8 characters"
        )

    with p2:
        confirm_password = st.text_input(
            "🔐 Confirm Password",
            type="password",
            placeholder="Re-enter password"
        )

    st.divider()

    # =====================================================
    # PLATFORM ACCESS
    # =====================================================

    st.markdown("### 🌍 Platform Access & Compliance")

    agree = st.checkbox(
        "I agree to the CampusSense AI Terms, ESG data policy and responsible AI usage guidelines."
    )

    st.info(
        "Your account enables access to AI sustainability dashboards, ESG reporting, SDG monitoring, carbon analytics and smart-campus operational intelligence."
    )

    submit = st.form_submit_button(
        "🚀 Create Secure AI Account",
        use_container_width=True
    )

if submit:

    if not full_name or not email or not college or not password:

        st.warning("⚠ Please complete all required registration fields.")

    elif password != confirm_password:

        st.error("Passwords do not match.")

    elif len(password) < 8:

        st.warning("Password must be at least 8 characters.")

    else:

        hashed_password = hash_password(password)

        success = register_user(
            full_name,
            email,
            hashed_password,
            college
        )

        if success:

            st.success("🎉 Account created successfully!")

            st.info("Go to the Login page to sign in.")

        else:

            st.error("This email is already registered.")