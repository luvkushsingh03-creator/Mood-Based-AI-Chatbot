import os
import streamlit as st
from dotenv import load_dotenv

from langchain_mistralai import ChatMistralAI
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage
)

# ==========================
# Load API Key
# ==========================

load_dotenv()

# ==========================
# Page Config
# ==========================

st.set_page_config(
    page_title="Mood Based AI Chatbot",
    page_icon="🤖",
    layout="wide"
)

# ==========================
# Header
# ==========================

st.markdown(
    """
    <h1 style='text-align:center;
               color:white;
               font-size:50px;
               font-weight:bold;'>
        🤖 Mood Based AI Chatbot
    </h1>
    """,
    unsafe_allow_html=True,
)

st.markdown("---")

# ==========================
# Sidebar
# ==========================

st.sidebar.title("⚙️ Settings")

mode = st.sidebar.selectbox(
    "Choose AI Personality",
    (
        "🙂 Normal",
        "😠 Angry",
        "😂 Funny",
        "😢 Sad",
    ),
)

st.sidebar.markdown("---")

st.sidebar.info(
    "Select an AI personality and start chatting."
)

# ==========================
# Personality Prompt
# ==========================

if mode == "😠 Angry":
    system_prompt = (
        "You are an angry AI assistant. "
        "Respond aggressively and impatiently."
    )

elif mode == "😂 Funny":
    system_prompt = (
        "You are a funny AI assistant. "
        "Respond with jokes and humorous replies."
    )

elif mode == "😢 Sad":
    system_prompt = (
        "You are a sad AI assistant. "
        "Respond emotionally and in a gloomy tone."
    )

else:
    system_prompt = (
        "You are a helpful, friendly and professional AI assistant."
    )

# ==========================
# Load Model
# ==========================

llm = ChatMistralAI(
    model="mistral-small-latest",
    api_key=os.getenv("MISTRAL_API_KEY"),
    temperature=0.7,
)

# ==========================
# Session State
# ==========================

if "messages" not in st.session_state:

    st.session_state.messages = [
        SystemMessage(content=system_prompt)
    ]

# Reset conversation when mood changes

if st.session_state.messages[0].content != system_prompt:

    st.session_state.messages = [
        SystemMessage(content=system_prompt)
    ]

# ==========================
# Display Chat
# ==========================

for message in st.session_state.messages[1:]:

    if isinstance(message, HumanMessage):

        with st.chat_message("user"):
            st.markdown(message.content)

    elif isinstance(message, AIMessage):

        with st.chat_message("assistant"):
            st.markdown(message.content)

# ==========================
# Chat Input
# ==========================

prompt = st.chat_input("Type your message...")

if prompt:

    st.session_state.messages.append(
        HumanMessage(content=prompt)
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            response = llm.invoke(st.session_state.messages)

            st.markdown(response.content)

    st.session_state.messages.append(
        AIMessage(content=response.content)
    )

# ==========================
# Footer
# ==========================

st.markdown("---")

st.caption("Made with ❤️ using LangChain • Mistral AI • Streamlit")