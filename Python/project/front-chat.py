import os
import streamlit as st
from dotenv import load_dotenv
from google import genai
from Chatbot import conversation

load_dotenv()

st.set_page_config(
    page_title="Gemini Chatbot",
    page_icon="💬"
)

st.title("Gemini Chatbot")

# Initialize visible messages
if "messages" not in st.session_state:
    st.session_state.messages = []

# Initialize hidden conversation from Chatbot.py
if "conversation" not in st.session_state:
    st.session_state.conversation = [
        {
            "role": item["role"],
            "parts": [dict(part) for part in item["parts"]]
        }
        for item in conversation
    ]

# Display only visible messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["text"])

# Get user input
if prompt := st.chat_input("Type your message..."):

    st.session_state.messages.append({
        "role": "user",
        "text": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        st.error("GEMINI_API_KEY is missing.")
    else:

        user_message = {
            "role": "user",
            "parts": [{"text": prompt}]
        }

        contents = st.session_state.conversation + [user_message]

        try:
            client = genai.Client(api_key=api_key)

            with st.chat_message("assistant"):
                with st.spinner("Thinking..."):

                    response = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=contents
                    )

                answer = response.text or "I couldn't generate a response."

                st.markdown(answer)

            # Save hidden conversation history
            st.session_state.conversation.append(user_message)
            st.session_state.conversation.append({
                "role": "model",
                "parts": [{"text": answer}]
            })

            # Save visible assistant response
            st.session_state.messages.append({
                "role": "assistant",
                "text": answer
            })

        except Exception as error:
            st.error(f"Gemini request failed: {error}")