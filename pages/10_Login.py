import streamlit as st

from database.db import get_user
from authentication.hash_password import verify_password

st.set_page_config(
    page_title="Login",
    page_icon="🔐",
    layout="centered"
)



st.markdown(
"""
<div style=" background:linear-gradient(135deg,#0F172A,#1D4ED8,#2563EB); padding:34px; border-radius:26px; color:white; margin-bottom:28px; box-shadow:0 14px 34px rgba(0,0,0,0.28); ">
    <h1 style="margin-bottom:10px;font-size:42px;">🔐 Access CampusSense AI Platform,</h1>
    <p style="font-size:18px;opacity:.95;line-height:1.6;margin-bottom:18px;">
        Secure sign-in for AI sustainability dashboards, ESG reporting, carbon intelligence, SDG monitoring and smart-campus operational analytics.
    </p>
    <div style="display:flex;gap:18px;flex-wrap:wrap;font-size:14px;font-weight:600;margin-top:12px;">
        <span>🟢 AI Platform Online</span>
        <span>📊 ESG Dashboard Access</span>
        <span>⚡ Real-Time Analytics</span>
        <span>🌍 Climate Intelligence</span>
    </div>
</div>
""",
unsafe_allow_html=True
)
st.divider()

st.markdown(
    "Sign in to access your AI Sustainability Dashboard."
)

with st.form("login_form"):

    email = st.text_input(
        "📧 Email"
    )

    password = st.text_input(
        "🔒 Password",
        type="password"
    )

    login = st.form_submit_button("Login")

if login:

    user = get_user(email)

    if user is None:

        st.error("Account not found.")

    else:

        stored_password = user[3]

        if verify_password(password, stored_password):

            st.session_state["logged_in"] = True

            st.session_state["user_id"] = user[0]

            st.session_state["name"] = user[1]

            st.session_state["email"] = user[2]

            st.session_state["college"] = user[4]

            st.session_state["role"] = user[5]

            st.success(
                f"Welcome {user[1]} 👋"
            )

            st.switch_page("app.py")

        else:

            st.error("Incorrect Password")

st.divider()

st.markdown(
"""
<div style=" background:#0B1220; border:1px solid #1E293B; padding:16px; border-radius:16px; margin-top:10px; ">
<div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px;color:#CBD5E1;font-size:14px;">
<span>🔐 End-to-End Secure Authentication</span>
<span>📊 ESG & SDG Intelligence Platform</span>
<span>🌍 Smart Campus Sustainability Network</span>
</div>
</div>
""",
unsafe_allow_html=True
)