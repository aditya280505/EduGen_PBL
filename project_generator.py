import streamlit as st
from ai_config import model


def project_generator():

    st.title(
    "🚀 Project Generator"
    )

    domain=st.text_input(
    "Domain",
    "Machine Learning"
    )

    if st.button(
    "Generate Projects"
    ):

        try:

            prompt=f"""
Generate beginner to advanced
projects in {domain}
"""

            res=model.generate_content(
            prompt
            )

            st.markdown(
            res.text
            )

        except Exception as e:
            st.error(
            f"{e}"
            )