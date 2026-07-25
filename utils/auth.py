import streamlit as st

def check_login():

    if "logged_in" not in st.session_state:

        st.switch_page("pages/10_Login.py")

    elif st.session_state["logged_in"] == False:

        st.switch_page("pages/10_Login.py")