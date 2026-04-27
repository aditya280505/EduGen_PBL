import streamlit as st
from ai_config import model


def show_roadmap():

    st.title("🗺 Career Roadmap")

    goal=st.text_input(
        "Career Goal",
        "AI Engineer"
    )

    if st.button(
        "Generate Roadmap"
    ):

        try:
            prompt=f"""
Create roadmap to become
{goal}

Include:
skills
projects
timeline
internships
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