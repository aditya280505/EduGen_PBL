import google.generativeai as genai

genai.configure(
    api_key="AIzaSyC3yRkRsw4OVQBYhPetFfPovNTJmD_dwmU"
)

model = genai.GenerativeModel(
    "gemini-2.0-flash"
)