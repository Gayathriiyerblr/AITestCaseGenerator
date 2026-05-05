# Project Constitution

## Data Schemas

### 1. UI to Backend Request (Input Shape)
```json
{
  "user_input": "string" // The feature or requirements described by the user
}
```

### 2. Backend to UI Response (Output Shape)
```json
{
  "test_cases": "string", // The generated test cases in markdown format
  "status": "success | error",
  "error_message": "string" // Optional, present only if status is error
}
```

## Behavioral Rules
- Prioritize reliability over speed.
- Never guess at business logic.
- Follow B.L.A.S.T. protocol and A.N.T. 3-layer architecture.
- **Model:** Must use `llama3.2` locally via Ollama.
- **Tone/Action:** Output testcases strictly based on user input and the predefined template.

## Architectural Invariants
- **Frontend:** A Web UI Chat interface.
- **Backend:** Middleware that stores the prompt template, receives user input, constructs the full prompt, and communicates with the local Ollama API.
- **External API:** Ollama Local API running on `http://localhost:11434`.

## Maintenance Log
- **2026-05-05:** Project generated and aligned with B.L.A.S.T protocol.
- **2026-05-05:** 3-Layer Architecture enforced. `tools/` handle deterministic logic.
- **2026-05-05:** Phase 5 (Trigger) executed. Dockerized the backend for cloud transfer, created `start.bat` for automation, and finalized this log for long-term stability.
