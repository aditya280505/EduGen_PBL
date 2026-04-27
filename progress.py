import streamlit as st

def show_progress():

    st.subheader(
    "My Progress"
    )

    st.progress(65)

    st.write(
    "Completed Modules: 3"
    )

    st.write(
    "Quiz Accuracy: 82%"
    )

    st.write(
    "Learning Hours: 12"
    )