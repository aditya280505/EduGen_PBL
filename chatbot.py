import streamlit as st
from ai_config import model


def chatbot():

    st.title(
    "🤖 AI Mentor"
    )

    q=st.text_input(
    "Ask anything"
    )

    if st.button("Ask"):

        try:
            res=model.generate_content(
            q
            )

            st.write(
            res.text
            )

        except Exception as e:
            st.error(
            f"{e}"
            )