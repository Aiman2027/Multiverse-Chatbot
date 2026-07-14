import streamlit as st
from google import genai
from dotenv import load_dotenv
import os

st.set_page_config(page_title="AI Multiverse", page_icon="🌌")

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

st.title("AI Multiverse")
st.write("Chat with different AI personalities from across the multiverse.")

personality = st.sidebar.selectbox(
    "🎭 Choose a Personality",
    [
        "An Expert Hacker",
        "An HR",
        "A Crazy Tech Fresher"
    ]
)

st.sidebar.header("Multiverse Controls")

intensity = st.sidebar.slider(
    "Character Intensity",
    1,
    20,
    5,
    help="Higher intensity makes the AI stay more deeply in character."
)

if st.sidebar.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

if user_message := st.chat_input("Say something..."):

    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_message
        }
    )

    with st.chat_message("user"):
        st.write(user_message)

    ai_prompt = f"""
You are acting as {personality}.

Stay completely in character.

Character intensity level: {intensity}/20.

Respond naturally to the following message:

{user_message}
"""

    with st.spinner(" Connecting to the Multiverse..."):

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=ai_prompt
        )

    with st.chat_message("assistant"):
        st.write(response.text)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response.text
        }
    )