import streamlit as st
from google import genai

st.set_page_config(page_title="Smart AI Agent", page_icon="🤖", layout="wide")

st.title("🤖 Smart AI Agent")
st.caption("Your AI assistant for learning, research, summaries and planning.")

# API key: session input first, then Streamlit Secrets if available.
try:
    secret_key = st.secrets.get("GOOGLE_API_KEY", "")
except Exception:
    secret_key = ""

if "google_api_key" not in st.session_state:
    st.session_state.google_api_key = secret_key

if "messages" not in st.session_state:
    st.session_state.messages = []

modes = {
    "💬 General Chat": "Answer clearly and helpfully.",
    "📚 Study Helper": "Act as a friendly study tutor. Explain concepts in simple words, step by step. Use examples and short revision points.",
    "🔎 Research Assistant": "Help research the topic. Separate established facts from uncertainty. Organize the answer with useful headings.",
    "📝 Text Summarizer": "Summarize the user's text clearly. Keep the important points, use simple language, and do not invent details.",
    "📅 Planner": "Help make a practical, organized plan with clear steps, priorities, and a realistic schedule."
}

with st.sidebar:
    st.header("🔑 Gemini API Setup")
    key_input = st.text_input(
        "Gemini API Key",
        value=st.session_state.google_api_key,
        type="password",
        help="Paste the key created in Google AI Studio. Never share it or upload it to GitHub."
    )
    if st.button("Save key for this session", use_container_width=True):
        st.session_state.google_api_key = key_input.strip()
        st.success("Key saved for this session.")

    st.divider()
    st.header("🧰 Assistant Options")
    selected_mode = st.selectbox("Choose a mode", list(modes.keys()))

    st.divider()
    st.header("💬 Chat History")
    st.caption("Messages in this current session")
    if st.button("New chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    if st.session_state.messages:
        for i, item in enumerate(st.session_state.messages, 1):
            who = "You" if item["role"] == "user" else "AI"
            preview = item["content"].replace("\n", " ")[:55]
            st.write(f"{i}. **{who}:** {preview}")
    else:
        st.info("No messages yet. Start a chat!")

api_key = st.session_state.google_api_key.strip()
if not api_key:
    st.info("Open the sidebar and paste your Google AI Studio Gemini API key.")
    st.stop()

try:
    client = genai.Client(api_key=api_key)
except Exception as err:
    st.error(f"Could not connect to Gemini: {err}")
    st.stop()

# Show existing conversation.
for item in st.session_state.messages:
    with st.chat_message(item["role"]):
        st.markdown(item["content"])

prompt = st.chat_input("Ask me anything...")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                instruction = modes[selected_mode]
                contents = [
                    {
                        "role": "user" if m["role"] == "user" else "model",
                        "parts": [{"text": m["content"]}]
                    }
                    for m in st.session_state.messages
                ]
                contents.insert(0, {
                    "role": "user",
                    "parts": [{"text": f"Assistant mode: {selected_mode}. Instructions: {instruction}"}]
                })

                response = client.models.generate_content(
                    model="gemini-3.8-flash",
                    contents=contents
                )
                answer = response.text or "No text response received. Please try again."
                st.markdown(answer)
                st.session_state.messages.append({"role": "assistant", "content": answer})
            except Exception as err:
                st.error(f"Could not generate a response: {err}")

st.caption("Tip: Choose a mode from the sidebar before sending your next message.")
