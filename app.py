import streamlit as st
from google import genai

st.set_page_config(
    page_title="Smart AI Agent",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Smart AI Agent")
st.caption("Your AI assistant for learning, research, summaries and planning.")

# Read the key from Streamlit Secrets if it has been configured.
try:
    saved_key = st.secrets.get("GOOGLE_API_KEY", "")
except Exception:
    saved_key = ""

# If Secrets are unavailable, the user can paste the AI Studio key here.
if "google_api_key" not in st.session_state:
    st.session_state.google_api_key = saved_key

with st.sidebar:
    st.header("🔑 Gemini API Setup")
    st.caption("Paste the API key you created in Google AI Studio.")
    entered_key = st.text_input(
        "Gemini API Key",
        type="password",
        value=st.session_state.google_api_key,
        help="Your key is used by this app for this session. Do not share it or upload it to GitHub."
    )
    if st.button("Save key for this session", use_container_width=True):
        st.session_state.google_api_key = entered_key.strip()
        st.rerun()

    st.divider()
    st.header("💬 Chat History")
    st.caption("Messages remain available during this app session.")
    if "messages" not in st.session_state:
        st.session_state.messages = []

    if st.button("New chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    if st.session_state.messages:
        for index, message in enumerate(st.session_state.messages, start=1):
            who = "You" if message["role"] == "user" else "AI"
            preview = message["content"].replace("\n", " ")[:60]
            st.write(f"{index}. **{who}:** {preview}")
    else:
        st.info("No messages yet. Start a chat!")

api_key = st.session_state.google_api_key.strip()

if not api_key:
    st.info(
        "👈 Sidebar mein **Gemini API Key** box mein Google AI Studio wali key paste karo, "
        "phir **Save key for this session** dabao."
    )
    st.stop()

try:
    client = genai.Client(api_key=api_key)
except Exception as error:
    st.error(f"Gemini client start nahi hua: {error}")
    st.stop()

# Show previous messages.
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Ask me anything...")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                conversation = [
                    {
                        "role": "user" if item["role"] == "user" else "model",
                        "parts": [{"text": item["content"]}]
                    }
                    for item in st.session_state.messages
                ]

                response = client.models.generate_content(
                    model="gemini-3.8-flash",
                    contents=conversation
                )

                answer = response.text or "I couldn't generate a text response. Please try again."
                st.markdown(answer)
                st.session_state.messages.append(
                    {"role": "assistant", "content": answer}
                )
            except Exception as error:
                st.error(
                    "Gemini se response nahi mila. API key check karo. "
                    f"Details: {error}"
                )

