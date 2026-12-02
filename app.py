import streamlit as st

from agent import run_agent

st.set_page_config(page_title="My Local AI Agent", page_icon="🤖", layout="wide")

st.title("🤖 My Local Intelligent AI Agent")

st.caption(
    "Powered by Python, Ollama and Qwen3 | "
    "Runs locally without external API keys"
)

# Initialise conversation memory
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous conversations
for message in st.session_state.messages:
    if isinstance(message, dict):
        if message["role"] not in ["user", "assistant"]:
            continue
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

# User input
user_input = st.chat_input("Ask your AI agent anything...")

if user_input:

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("AI agent is thinking..."):
            try:
                answer = run_agent(user_input, st.session_state.messages)
                st.markdown(answer)
            except Exception as error:
                st.error(f"Agent error: {error}")

# Sidebar
with st.sidebar:

    st.header("Agent Controls")

    st.write("Model: qwen3:4b")
    st.write("Runtime: Ollama")
    st.write("Mode: Local")

    if st.button("Clear Conversation"):
        st.session_state.messages = []
        st.rerun()

    st.divider()

    st.subheader("Available Tools")

    st.write("✓ Current date and time")
    st.write("✓ Save notes")
    st.write("✓ Read saved notes")