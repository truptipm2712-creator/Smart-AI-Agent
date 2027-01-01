# Smart AI Agent – Research & Task Assistant

A beginner-friendly AI agent built with Python, Streamlit and the Google Gemini API.

## Features
- General AI assistant
- Study helper
- Text summarizer
- Project planner
- Simple knowledge-base Q&A
- Session conversation history

🚀 Live Demo

Try the application here:

"Smart AI Agent – Live App" (https://aq5u4.streamlit.app/)

🛠️ Technologies Used

- Python
- Streamlit
- Google Gemini API
- Generative AI

👩‍💻 Project Purpose

An AI-powered assistant designed to help users with studying, research, summarization and planning.

## Tech stack
Python, Streamlit, Google Gen AI SDK, Gemini API

## Run locally
1. Install Python.
2. Download or clone this repository.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create `.streamlit/secrets.toml` and add:

   ```toml
   GEMINI_API_KEY = "your-api-key"
   ```

5. Start the app:

   ```bash
   streamlit run app.py
   ```

## Deploy on Streamlit Community Cloud
1. Push all project files to a public GitHub repository.
2. Open Streamlit Community Cloud and connect the repository.
3. Set the main file path to `app.py`.
4. In app settings, open Secrets and add:

   ```toml
   GEMINI_API_KEY = "your-api-key"
   ```

5. Deploy.

## Security
- Never commit `.streamlit/secrets.toml`, `.env`, or API keys.
- If a key is accidentally exposed, revoke it and create a new one.

## Custom knowledge base
Edit `knowledge_base.txt` with your own notes. Choose **Knowledge Base Q&A** in the sidebar to ask questions about it.

## Project limitations
The knowledge-base feature uses simple context injection, not a full vector database or production RAG pipeline. The assistant can make mistakes, so verify important information.
