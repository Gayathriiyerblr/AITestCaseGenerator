# Local LLM Test Case Generator 🚀

An AI-powered web application that generates comprehensive software test cases based on user requirements. This project leverages the **Ollama API** running locally with the `llama3.2` model, ensuring complete data privacy and fast execution.

Built following the **B.L.A.S.T.** protocol and **A.N.T. 3-Layer Architecture**.

## Architecture & Workflow

The system is structured into three deterministic layers to maximize reliability when working with probabilistic LLMs:

1. **Layer 1: Architecture (SOPs):** Markdown documents defining exact goals, templates, and edge cases.
2. **Layer 2: Navigation (Router):** A FastAPI backend that safely routes inputs from the UI to the backend tools.
3. **Layer 3: Tools (Execution):** Isolated, atomic Python scripts that communicate with Ollama.

### Flow Diagram

```mermaid
sequenceDiagram
    participant User
    participant UI as Chat UI (HTML/CSS/JS)
    participant API as FastAPI Backend (Navigation Layer)
    participant Tool as generate_testcases.py (Tools Layer)
    participant Ollama as Local Ollama API (llama3.2)

    User->>UI: Enters Feature Requirements
    UI->>API: POST /api/generate {user_input}
    API->>Tool: Route data to generate_testcases()
    Tool->>Tool: Combine input with PROMPT_TEMPLATE
    Tool->>Ollama: HTTP POST /api/generate (JSON payload)
    Note over Ollama: LLM processes prompt locally
    Ollama-->>Tool: Return generated test cases (Markdown)
    Tool-->>API: Return success & structured data
    API-->>UI: Return JSON response
    UI-->>User: Render styled test cases in Chat UI
```

## Features
- **Local AI:** 100% offline text generation using Ollama, avoiding cloud API costs or data privacy concerns.
- **Glassmorphism UI:** A sleek, dark-themed, responsive web interface built with pure HTML/CSS/JS.
- **Deterministic Tools:** LLM interactions are isolated into robust Python scripts.

## Installation & Setup

### Prerequisites
1. Install [Ollama](https://ollama.com/) on your local machine.
2. Pull the required model:
   ```bash
   ollama run llama3.2
   ```
3. Install Python 3.9+.

### Running the Project

1. **Install Backend Dependencies:**
   ```bash
   pip install -r backend/requirements.txt
   ```
2. **Start the FastAPI Server:**
   ```bash
   python backend/main.py
   ```
   *(The server will run on `http://localhost:8000`)*

3. **Open the Web Interface:**
   Navigate to the `frontend/` directory and open `index.html` in your default web browser to start generating test cases!
