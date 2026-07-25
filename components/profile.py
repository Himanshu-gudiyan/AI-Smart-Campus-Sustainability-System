import streamlit as st
from authentication.session import logout


def user_profile():

    with st.sidebar:

        st.divider()

        st.subheader("👤 User")

        st.write(f"**Name:** {st.session_state.get('name', '-')}")
        st.write(f"**Email:** {st.session_state.get('email', '-')}")
        st.write(f"**College:** {st.session_state.get('college', '-')}")
        st.write(f"**Role:** {st.session_state.get('role', '-')}")

        st.divider()

if st.button(
    "🚪 Logout",
    use_container_width=True,
    key="profile_logout"
):
    logout()