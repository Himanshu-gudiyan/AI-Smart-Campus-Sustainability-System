import streamlit as st

def navbar(title):

    st.markdown(
        f"""
        <div style="
            background:white;
            padding:20px;
            border-radius:15px;
            margin-bottom:20px;
            box-shadow:0 2px 10px rgba(0,0,0,.08);
        ">
            <h1 style="
                color:#0F766E;
                margin:0;
            ">
                {title}
            </h1>
        </div>
        """,
        unsafe_allow_html=True
    )