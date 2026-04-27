import streamlit as st

def quiz():

    st.subheader(
    "Quiz"
    )

    q=st.radio(
    "AI stands for?",
    [
    "Artificial Intelligence",
    "Operating System"
    ]
    )

    if st.button("Submit Quiz"):

        if q=="Artificial Intelligence":
            st.success(
            "Correct"
            )

        else:
            st.error(
            "Wrong"
            )