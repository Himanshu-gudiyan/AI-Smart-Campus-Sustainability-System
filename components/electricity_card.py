import streamlit as st

def electricity_card(title, value, icon):

    with st.container(border=True):
        st.markdown(
            f"""
<div style="text-align:center;font-size:42px;">
{icon}
</div>
""",
            unsafe_allow_html=True,
        )

        st.markdown(
            f"### {title}"
        )

        st.markdown(
            f"## {value}"
        )