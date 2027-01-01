import streamlit as st
from google import genai

st.set_page_config(page_title="Smart AI Agent", page_icon="🤖", layout="wide")
st.title("🤖 Smart AI Agent")
st.caption("Your AI assistant for learning, research, summaries and planning.")

try:
    api_key = st.secrets["GEMINI_API_KEY"]
except Exception:
    st.error("Gemini API key not found. Add GEMINI_API_KEY in Streamlit Cloud → App settings → Secrets.")
    st.stop()

client = genai.Client(api_key=api_key)

if "history" not in st.session_state:
    st.session_state.history = []

features = {
    "Study Helper": "Explain the topic in simple language, step by step, with examples when useful.\n\n",
    "Research Assistant": "Give a clear, structured research-style explanation. Separate facts from uncertainty.\n\n",
    "Summary Generator": "Create a short, clear summary using key points. Do not invent details.\n\n",
    "Planning Assistant": "Create a realistic step-by-step plan with clear actions.\n\n",
}

st.sidebar.title("🤖 AI Features")
feature = st.sidebar.selectbox("Choose Assistant", list(features.keys()))

if st.sidebar.button("Clear Chat History", use_container_width=True):
    st.session_state.history = []
    st.session_state.pop("latest_answer", None)
    st.rerun()

st.sidebar.divider()
st.sidebar.subheader("Chat History")
if st.session_state.history:
    for i, item in enumerate(reversed(st.session_state.history), start=1):
        with st.sidebar.expander(f"{i}. {item['feature']}"):
            st.write(item["question"])
else:
    st.sidebar.caption("Your conversations will appear here.")

st.subheader(feature)
question = st.text_area(
    "Enter your question or topic",
    placeholder="For example: Explain Python loops with a simple example.",
    height=120,
)

if st.button("Generate Answer", type="primary"):
    if not question.strip():
        st.warning("Please enter a question or topic first.")
    else:
        try:
            with st.spinner("Generating your answer..."):
                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=features[feature] + question.strip(),
                )
            answer = response.text or "The model returned an empty response."
            st.session_state.history.append({
                "feature": feature,
                "question": question.strip(),
                "answer": answer,
            })
            st.session_state.latest_answer = answer
        except Exception as error:
            st.error(f"Could not generate a response: {error}")

if "latest_answer" in st.session_state:
    st.divider()
    st.subheader("AI Response")
    st.markdown(st.session_state.latest_answer)

if st.session_state.history:
    st.divider()
    st.subheader("Previous Conversations")
    for item in reversed(st.session_state.history):
        with st.expander(f"{item['feature']}: {item['question'][:65]}"):
            st.markdown(item["answer"])

st.caption("Chat history is stored for the current Streamlit session and may reset when the session expires.")
