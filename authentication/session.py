import streamlit as st


def is_logged_in():

    return st.session_state.get(
        "logged_in",
        False
    )


def logout():

    st.session_state.clear()

    st.switch_page("pages/Login.py")