import streamlit as st
from google import genai

st.set_page_config(
    page_title="Smart AI Agent",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Smart AI Agent")
st.caption("Your AI assistant for learning, research, summaries and planning.")

# Add GOOGLE_API_KEY in Streamlit Cloud -> App settings -> Secrets.
api_key = st.secrets.get("GOOGLE_API_KEY", "")

if not api_key:
    st.error("Gemini API key not found. Add GOOGLE_API_KEY in Streamlit Secrets.")
    st.stop()

client = genai.Client(api_key=api_key)

# Chat messages remain available in this Streamlit session.
if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.header("Chat History")
    st.caption("Previous messages from this session")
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
                    model="gemini-3.5-flash-lite",
                    contents=conversation
                )
                answer = response.text or "I couldn't generate a text response. Please try again."
                st.markdown(answer)
                st.session_state.messages.append(
                    {"role": "assistant", "content": answer}
                )
            except Exception as error:
                st.error(f"Could not generate a response: {error}")
