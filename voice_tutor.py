import streamlit as st
import speech_recognition as sr
import pyttsx3

from ai_config import model


def speak(text):

    engine=pyttsx3.init()
    engine.say(text)
    engine.runAndWait()



def listen():

    r=sr.Recognizer()

    with sr.Microphone() as source:

        st.info("🎙 Speak now...")

        audio=r.listen(source)

        try:
            text=r.recognize_google(audio)
            return text

        except:
            return None



def voice_tutor():

    st.title("🎤 Real Voice Tutor")

    if st.button("Start Voice Tutor"):

        q=listen()

        if q:

            st.success(f"You said: {q}")

            try:
                res=model.generate_content(q)

                answer=res.text

                st.write(answer)

                speak(answer)

            except:

                # fallback answers
                q=q.lower()

                if "hello" in q:
                    ans="Hello Aditya, I am your AI voice tutor."
                
                elif "full form of ai" in q:
                    ans="AI stands for Artificial Intelligence."

                elif "where are you" in q:
                    ans="I am inside your EduGen application."

                else:
                    ans="Gemini quota exceeded. Please try again later."

                st.write(ans)

                speak(ans)

        else:
            st.error("Could not detect voice")