import streamlit as st

# ------------------------------------
# Default Admin Credentials
# ------------------------------------

ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "campussense123"

# ------------------------------------
# Login Function
# ------------------------------------

def login():

    st.title("🔐 Admin Login")

    username = st.text_input("Username")

    password = st.text_input(
        "Password",
        type="password"
    )

    if st.button("Login"):

        if (
            username == ADMIN_USERNAME
            and password == ADMIN_PASSWORD
        ):

            st.session_state["admin"] = True

            st.success("Login Successful")

            st.rerun()

        else:

            st.error("Invalid Username or Password")

# ------------------------------------
# Logout Function
# ------------------------------------

def logout():

    if st.button("Logout"):

        st.session_state["admin"] = False

        st.rerun()

# ------------------------------------
# Authentication Check
# ------------------------------------

def check_login():

    return st.session_state.get("admin", False)