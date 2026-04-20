# AI Interview Chatbot

A modern, full-stack LLM conversational application tailored for interview presentations. Built using Python, FastAPI, LangGraph, and a sleek frontend powered by React and Vite.

## Features
- **LangGraph Integration:** Uses modern agentic workflows (ReAct architecture) enabling tool calling natively.
- **Fast Groq Inference:** Utilizes Groq's API for low-latency Llama-3 model interactions.
- **Tavily Web Search Tool:** Gives the chatbot real-time internet search capabilities for context-enriched knowledge.
- **Premium User Interface:** A highly polished "ChatGPT-style" dark-mode glassmorphism interface built with React.js.

## Project Structure
```text
Chatbot/
├── agent.py               # Configures the LangGraph agent
├── main.py                # FastAPI endpoints
├── models.py              # Pydantic schemas formatting API streams
├── prompts.py             # System behavior logic directives
├── tools.py               # External tools (Tavily Search wrapper)
├── requirements.txt       # Python backend dependencies
└── frontend/              # Node.js React SPA Workspace
    ├── index.html         # Base template
    └── src/
        ├── App.jsx        # Conversational React UI element
        ├── App.css        # Premium node layouts 
        └── index.css      # Core HTML styling overriding defaults
```

## Quick Start
To launch the full application locally, you will need two terminal tabs.

### 1. Backend Server (FastAPI)
Activate your Python environment and ensure `GROQ_API_KEY` and `TAVILY_API_KEY` exist in a `.env` file at the root level.
```bash
# Install dependencies
pip install -r requirements.txt

# Start the web server
python main.py
# (It will run on http://127.0.0.1:8000)
```

### 2. Frontend Development Server (React)
Open a new terminal window inside the `/frontend` directory. Ensure Node and npm are installed.
```bash
# Move into the folder
cd frontend

# Install package dependencies
npm install

# Start the interface
npm run dev
# (The interface typically boots at http://localhost:5173/)
```
