
import os
import streamlit as st
from groq import Groq

# EASY SETTINGS: Change these whenever you want
APP_TITLE = "My AI Helper"
MODEL = "openai/gpt-oss-20b"

st.set_page_config(
    page_title=APP_TITLE,
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 " + APP_TITLE)
st.write("Your simple AI assistant. Choose a task and enter your text.")

# Available tasks
task = st.selectbox(
    "Choose your task",
    ["Summarize", "Translate", "Write"]
)

# Language selection for translation
languages = [
    "Tamil",
    "Hindi",
    "Telugu",
    "Malayalam",
    "Kannada",
    "English",
    "French",
    "German",
    "Spanish",
    "Arabic",
    "Chinese (Simplified)",
    "Japanese",
    "Korean",
    "Portuguese",
    "Russian",
    "Italian",
    "Bengali",
    "Marathi",
    "Gujarati",
    "Punjabi",
    "Urdu"
]

target_language = None

if task == "Translate":
    target_language = st.selectbox(
        "Select the language you want to translate into",
        languages
    )

# Text input
user_text = st.text_area(
    "Enter your text here",
    placeholder="Type or paste your text here...",
    height=180
)

# Go button
if st.button("Go", type="primary", use_container_width=True):

    if not user_text.strip():
        st.warning("Please enter some text before clicking Go.")

    else:
        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            st.error(
                "Groq API key is missing. "
                "Please add GROQ_API_KEY in your Render environment settings."
            )

        else:
            if task == "Summarize":
                instruction = (
                    "Summarize the following text in simple English. "
                    "Keep the important points."
                )

            elif task == "Translate":
                instruction = (
                    f"Translate the following text into {target_language}. "
                    "Preserve the original meaning, tone and context. "
                    "Do not summarize or add unnecessary explanations. "
                    "Return only the translated text."
                )

            else:
                instruction = (
                    "Write a short, professional email based on "
                    "the following instructions."
                )

            try:
                client = Groq(api_key=api_key)

                with st.spinner("AI is working. Please wait..."):
                    response = client.chat.completions.create(
                        model=MODEL,
                        messages=[
                            {
                                "role": "system",
                                "content": "You are a helpful AI assistant."
                            },
                            {
                                "role": "user",
                                "content": instruction + "\n\n" + user_text
                            }
                        ],
                        temperature=0.7
                    )

                answer = response.choices[0].message.content

                st.subheader("AI Answer")
                st.write(answer)

            except Exception:
                st.error(
                    "Sorry, something went wrong while contacting AI. "
                    "Please try again later."
                )
