import streamlit as st

def flashcards():

    st.subheader(
    "Revision Flashcards"
    )

    if st.button("Flip Card"):
        st.write(
        "Machine Learning learns from data."
        )