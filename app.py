import streamlit as st
import re
import json

from ai_config import model

from quiz_engine import quiz
from progress import show_progress
from chatbot import chatbot

from roadmap import show_roadmap
from voice_tutor import voice_tutor
from interview_prep import interview_prep
from project_generator import project_generator
from pdf_export import pdf_export
from leaderboard import leaderboard
from study_planner import study_planner
from utils import dark_mode


# ---------------- PAGE ----------------
st.set_page_config(
page_title="EduGen 2.0",
layout="wide"
)

dark_mode()


# ---------------- SESSION ----------------
if "syllabus" not in st.session_state:
    st.session_state.syllabus=None

if "lesson" not in st.session_state:
    st.session_state.lesson=""

if "subtopic" not in st.session_state:
    st.session_state.subtopic=""

if "plan" not in st.session_state:
    st.session_state.plan="Free"

if "xp" not in st.session_state:
    st.session_state.xp=0



# ---------------- UI ----------------
st.markdown("""
<style>

.main{
background:#f8fafc;
}

h1,h2,h3{
color:#1e3a8a;
}

.stButton>button{
background:#2563eb;
color:white;
border:none;
border-radius:14px;
height:48px;
font-weight:bold;
}

</style>
""",
unsafe_allow_html=True)



# ---------------- FUNCTIONS ----------------
def generate_syllabus(topic,difficulty):

    try:

        prompt=f"""
Generate JSON syllabus for {topic}
difficulty {difficulty}

Return:
{{
"course_title":"",
"modules":[
{{
"title":"",
"subtopics":["","",""]
}}
]
}}
"""

        response=model.generate_content(
        prompt
        )

        match=re.search(
        r"\{.*\}",
        response.text,
        re.DOTALL
        )

        if match:
            return json.loads(
            match.group(0)
            )

    except:
        pass


    return {
    "course_title":topic,
    "modules":[

{
"title":"Fundamentals",
"subtopics":[
"Introduction",
"Core Concepts",
"Applications"
]
},

{
"title":"Advanced Topics",
"subtopics":[
"Models",
"Implementation",
"Projects"
]
}

]
}



def generate_lesson(sub):

    try:

        prompt=f"""
Teach {sub}
with:
Explanation
Examples
Python code
3 MCQs
"""

        response=model.generate_content(
        prompt
        )

        return response.text

    except:

        return f"""
## {sub}

Concept Explanation

Examples

Mini Quiz
"""



# ---------------- SIDEBAR ----------------
st.sidebar.title(
"🎓 EduGen 2.0"
)

st.sidebar.markdown(
f"### 💳 {st.session_state.plan}"
)

st.sidebar.markdown(
f"### ⭐ XP {st.session_state.xp}"
)


page=st.sidebar.radio(
"",
[
"Home",
"My Course",
"Quiz",
"Progress",
"AI Mentor",
"Roadmap",
"Voice Tutor",
"Interview Prep",
"Project Generator",
"PDF Notes",
"Leaderboard",
"Study Planner",
"Subscription"
]
)



# ================= HOME =================
if page=="Home":

    st.title(
    "🚀 Learn Anything with EduGen"
    )

    topic=st.text_input(
    "What do you want to learn?",
    "Machine Learning"
    )

    difficulty=st.selectbox(
    "Difficulty",
    [
    "Beginner",
    "Intermediate",
    "Advanced"
    ]
    )


    if st.button(
    "Generate Course"
    ):

        st.session_state.syllabus=generate_syllabus(
        topic,
        difficulty
        )

        st.session_state.xp+=10

        st.success(
        "Course Generated"
        )



    a,b,c=st.columns(3)

    with a:
        st.info("📚 Courses")

    with b:
        st.info("🤖 Mentor")

    with c:
        st.info("🏆 Gamified Learning")



# ================= COURSE =================
elif page=="My Course":

    st.title(
    "📚 My Course"
    )

    if not st.session_state.syllabus:

        st.warning(
        "Generate course first"
        )

    else:

        left,right=st.columns(
        [1,2]
        )


        with left:

            for mod in st.session_state.syllabus[
            "modules"
            ]:

                with st.expander(
                mod["title"]
                ):

                    for sub in mod[
                    "subtopics"
                    ]:

                        if st.button(
                        sub,
                        key=sub
                        ):

                            st.session_state.subtopic=sub

                            st.session_state.lesson=generate_lesson(
                            sub
                            )

                            st.session_state.xp+=5


        with right:

            if st.session_state.lesson:

                st.markdown(
                st.session_state.lesson
                )

                search=(
                st.session_state.syllabus[
                "course_title"
                ]
                +" "+
                st.session_state.subtopic
                ).replace(
                " ",
                "+"
                )

                yt=f"https://youtube.com/results?search_query={search}"

                st.link_button(
                "▶ Video Resource",
                yt
                )

            else:

                st.info(
                "Choose lesson"
                )



# ================= QUIZ =================
elif page=="Quiz":

    quiz()



# ================= PROGRESS =================
elif page=="Progress":

    show_progress()



# ================= AI MENTOR =================
elif page=="AI Mentor":

    if st.session_state.plan!="Pro":

        st.warning(
        "Upgrade to Pro for AI Mentor"
        )

    else:

        chatbot()



# ================= ROADMAP =================
elif page=="Roadmap":

    show_roadmap()



# ================= REAL VOICE TUTOR =================
elif page=="Voice Tutor":

    voice_tutor()



# ================= INTERVIEW =================
elif page=="Interview Prep":

    interview_prep()



# ================= PROJECTS =================
elif page=="Project Generator":

    project_generator()



# ================= PDF =================
elif page=="PDF Notes":

    pdf_export()



# ================= LEADERBOARD =================
elif page=="Leaderboard":

    leaderboard()



# ================= STUDY PLANNER =================
elif page=="Study Planner":

    study_planner()



# ================= SUBSCRIPTION =================
elif page=="Subscription":

    st.title(
    "💳 Plans"
    )

    c1,c2=st.columns(2)


    with c1:

        st.subheader(
        "Free"
        )

        if st.button(
        "Use Free"
        ):
            st.session_state.plan="Free"



    with c2:

        st.subheader(
        "Pro 💎"
        )

        if st.button(
        "Upgrade"
        ):
            st.session_state.plan="Pro"
            st.balloons()



st.write("---")
st.caption(
"EduGen 2.0"
)