import streamlit as st
from google import genai
from pathlib import Path

st.set_page_config(page_title="Smart AI Agent", page_icon="🤖", layout="wide")

st.title("🤖 Smart AI Agent")
st.caption("Your AI assistant for learning, research, summaries and planning.")

with st.sidebar:
    st.header("Settings")
    mode = st.selectbox(
        "Choose a task",
        ["General Assistant", "Study Helper", "Text Summarizer", "Project Planner", "Knowledge Base Q&A"],
    )
    st.markdown("---")
    st.caption("Powered by Google Gemini")

api_key = st.secrets.get("GEMINI_API_KEY", "")
if not api_key:
    st.warning("Add your Gemini API key in Streamlit Secrets to start.")
    st.code('GEMINI_API_KEY = "paste-your-key-here"', language="toml")
    st.stop()

client = genai.Client(api_key=api_key)

# Updated model name
MODEL = "gemini-3.5-flash-lite"

instructions = {
    "General Assistant": "You are a helpful AI assistant. Give clear, accurate, beginner-friendly answers.",
    "Study Helper": "You are a patient study tutor. Explain step by step in simple language and give a small example.",
    "Text Summarizer": "Summarize the user's text into key points. Keep important facts and avoid adding new facts.",
    "Project Planner": "Act as a project planning assistant. Give objectives, tools, steps, folder structure, testing and deployment guidance.",
    "Knowledge Base Q&A": "Answer using the supplied knowledge-base context when relevant. If the answer is not in the context, say so and then clearly label any general guidance.",
}

if "messages" not in st.session_state:
    st.session_state.messages = []

if st.button("Clear conversation"):
    st.session_state.messages = []
    st.rerun()

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

user_prompt = st.chat_input("Ask your AI agent anything...")
if user_prompt:
    st.session_state.messages.append({"role": "user", "content": user_prompt})
    with st.chat_message("user"):
        st.markdown(user_prompt)

    knowledge_context = ""
    if mode == "Knowledge Base Q&A":
        kb_path = Path("knowledge_base.txt")
        if kb_path.exists():
            knowledge_context = kb_path.read_text(encoding="utf-8")[:12000]

    conversation = []
    for item in st.session_state.messages[-10:]:
        conversation.append(f'{item["role"].upper()}: {item["content"]}')

    full_prompt = f"""
{instructions[mode]}

Knowledge base context (use only if relevant):
{knowledge_context if knowledge_context else "No knowledge-base file was found."}

Conversation:
{chr(10).join(conversation)}

Respond helpfully. Use headings or bullet points when useful.
"""

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = client.models.generate_content(
                    model=MODEL,
                    contents=full_prompt,
                )
                answer = response.text or "I couldn't generate a text response. Please try again."
                st.markdown(answer)
                st.session_state.messages.append({"role": "assistant", "content": answer})
            except Exception as exc:
                st.error(f"Request failed: {exc}")
                st.info("Check your API key, internet connection, and whether the configured Gemini model is available to your API account.")
