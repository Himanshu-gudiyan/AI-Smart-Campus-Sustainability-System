import streamlit as st


def show_sidebar():
    """
    Professional Sidebar for CampusSense AI
    """

    with st.sidebar:

        # ---------------------------------------
        # Logo & Branding
        # ---------------------------------------

        st.markdown(
            """
            <div style="
                text-align:center;
                padding:12px;
                border-radius:12px;
                background:linear-gradient(135deg,#0F766E,#14B8A6);
                color:white;
                margin-bottom:20px;
            ">
                <h2 style="margin-bottom:0;">
                    🌱 CampusSense AI
                </h2>

                <p style="margin-top:5px;font-size:13px;">
                    Smart Campus Sustainability Platform
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

        # ---------------------------------------
        # User Profile
        # ---------------------------------------

        if st.session_state.get("logged_in", False):

            st.markdown("### 👤 User")

            st.info(
                f"""
**Name:** {st.session_state.get('name','-')}

**Role:** {st.session_state.get('role','Student')}
"""
            )

        st.divider()

        # ---------------------------------------
        # Navigation
        # ---------------------------------------

        st.markdown("### 🧭 Navigation")

# -------------------------------
# Navigation
# -------------------------------

        st.page_link(
    "app.py",
    label="🏠 Home"
)

        st.page_link(
    "pages/01_Dashboard.py",
    label="📊 Dashboard"
)

        st.page_link(
    "pages/02_Water_AI.py",
    label="💧 Water AI"
)

        st.page_link(
    "pages/03_Electricity_AI.py",
    label="⚡ Electricity AI"
)

        st.page_link(
    "pages/04_Waste_AI.py",
    label="♻ Waste AI"
)

        st.page_link(
    "pages/05_AI_Assistant.py",
    label="🤖 AI Assistant"
)

        st.page_link(
    "pages/06_AI_Report.py",
    label="📄 AI Report"
)

        st.page_link(
    "pages/07_Analytics.py",
    label="📈 Analytics"
)

        st.page_link(
    "pages/08_History.py",
    label="📜 History"
)

        st.page_link(
    "pages/09_Admin.py",
    label="👨 Admin"
)

        st.divider()

        # ---------------------------------------
        # Logout
        # ---------------------------------------

        if st.session_state.get("logged_in", False):

            if st.button(
                "🚪 Logout",
                use_container_width=True,
                key="logout_sidebar_btn"
            ):

                st.session_state.clear()

                st.switch_page("pages/Login.py")

        st.divider()

        # ---------------------------------------
        # Footer
        # ---------------------------------------

        st.caption("CampusSense AI v2.0")

        st.caption("Built with ❤️ using Streamlit + Gemini AI")