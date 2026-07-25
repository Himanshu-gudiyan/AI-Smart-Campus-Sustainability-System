import streamlit as st


def metric_card(title, value, delta, icon="📊"):

    with st.container(border=True):

        st.markdown(
            f"### {icon} {title}"
        )

        st.metric(
            label="",
            value=value,
            delta=delta
        )