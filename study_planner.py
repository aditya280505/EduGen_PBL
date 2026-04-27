import streamlit as st
from ai_config import model


def study_planner():

    st.title("📅 AI Study Planner")

    exam=st.text_input(
        "Exam Name"
    )

    days=st.number_input(
        "Days Left",
        1,
        120
    )

    if st.button(
        "Generate Plan"
    ):

        try:

            prompt=f"""
Create {days} day study plan
for {exam}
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