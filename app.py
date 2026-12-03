import os

import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

st.set_page_config(
    page_title="Gemini AI Chat Assistant",
    page_icon="🤖",
    layout="centered",
)

st.markdown(
    """
    <style>
        [data-testid="stAppViewContainer"] {
            background: linear-gradient(135deg, #f8fafc 0%, #edf4ff 100%);
        }
        [data-testid="stChatMessage"] {
            border: 1px solid #dbe4f0;
            border-radius: 18px;
            padding: 14px 18px;
            margin: 8px 0;
            box-shadow: 0 4px 14px rgba(15, 23, 42, 0.08);
        }
        [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {
            background: #1d4ed8;
            color: #ffffff;
        }
        [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]) {
            background: #ffffff;
            color: #111827;
        }
        [data-testid="stChatMessage"] p,
        [data-testid="stChatMessage"] li,
        [data-testid="stChatMessage"] strong,
        [data-testid="stChatMessage"] span {
            color: inherit;
        }
        [data-testid="stChatInput"] {
            border-radius: 16px;
        }
        .project-header {
            text-align: center;
            padding: 0.75rem 0 1.25rem;
        }
        .project-header h1 {
            color: #111827;
            margin-bottom: 0.35rem;
        }
        .project-description {
            color: #475569;
            font-size: 1rem;
        }

        @media (prefers-color-scheme: dark) {
            [data-testid="stAppViewContainer"] {
                background: linear-gradient(135deg, #0b1220 0%, #111827 100%);
            }
            [data-testid="stSidebar"] {
                background: #111827;
                border-right: 1px solid #263449;
            }
            [data-testid="stSidebar"] * {
                color: #e5e7eb;
            }
            [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {
                background: #2563eb;
                border-color: #60a5fa;
                color: #ffffff;
            }
            [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]) {
                background: #1f2937;
                border-color: #3a4a62;
                color: #f8fafc;
            }
            [data-testid="stChatMessage"] p,
            [data-testid="stChatMessage"] li,
            [data-testid="stChatMessage"] strong,
            [data-testid="stChatMessage"] span {
                color: inherit;
            }
            .project-header h1 {
                color: #f8fafc;
            }
            .project-description {
                color: #cbd5e1;
            }
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="project-header">
        <h1>🤖 Gemini AI Chat Assistant</h1>
        <p class="project-description">
            A conversational AI assistant with memory, built with Google Gemini and Streamlit.
            <br>Generative AI Project 1 | DecodeLabs
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

if not API_KEY:
    st.error("API key not found. Add GEMINI_API_KEY to your .env file.")
    st.stop()

client = genai.Client(api_key=API_KEY)

if "messages" not in st.session_state:
    st.session_state.messages = []

if "chat_count" not in st.session_state:
    st.session_state.chat_count = 1

with st.sidebar:
    st.header("Chat Controls")

    if st.button("➕ New Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.chat_count += 1
        st.rerun()

    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.divider()
    st.subheader("Chat History")

    if st.session_state.messages:
        user_messages = [
            message["content"]
            for message in st.session_state.messages
            if message["role"] == "user"
        ]
        for index, message in enumerate(user_messages, start=1):
            preview = message if len(message) <= 48 else message[:45] + "..."
            st.markdown(f"**{index}.** {preview}")
    else:
        st.caption("No conversation yet")

    st.divider()
    st.caption(f"Session: Chat {st.session_state.chat_count}")
    st.caption(f"Model: `{MODEL}`")

for message in st.session_state.messages:
    avatar = "🧑" if message["role"] == "user" else "🤖"
    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"])

prompt = st.chat_input("Ask me anything...")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user", avatar="🧑"):
        st.markdown(prompt)

    try:
        history = st.session_state.messages[-10:]
        conversation = "\n".join(
            f'{message["role"]}: {message["content"]}'
            for message in history
        )

        with st.chat_message("assistant", avatar="🤖"):
            with st.spinner("Typing..."):
                response = client.models.generate_content(
                    model=MODEL,
                    contents=conversation,
                )
                answer = response.text

            st.markdown(answer)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer,
        })

    except Exception as error:
        st.error(f"Something went wrong: {error}")
