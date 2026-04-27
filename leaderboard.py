import streamlit as st


def leaderboard():

    st.title(
    "🏆 Leaderboard"
    )

    scores=[
    ("Aditya",95),
    ("Riya",90),
    ("Sam",85)
    ]

    for n,s in scores:
        st.write(
        f"{n} - {s} XP"
        )