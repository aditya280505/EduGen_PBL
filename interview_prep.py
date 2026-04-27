import streamlit as st
from ai_config import model


def interview_prep():

    st.title(
    "💼 Mock Interview"
    )

    role=st.text_input(
        "Target Role",
        "Data Analyst"
    )

    if st.button(
    "Generate Questions"
    ):

        try:

            prompt=f"""
Generate interview questions
for {role}
with answers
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