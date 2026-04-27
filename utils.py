import streamlit as st


def dark_mode():

    dark=st.sidebar.toggle(
    "🌙 Dark Mode"
    )

    if dark:

        st.markdown("""
<style>
body{
background:#111827;
color:white;
}
</style>
""",
unsafe_allow_html=True)