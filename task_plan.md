# Task Plan

## Blueprint

### Discovery Questions Answered
1. **North Star**: Local LLM Testcase generator based on User input using a stored Template, powered by Ollama (`llama3.2`).
2. **Integrations**: Local Ollama API.
3. **Source of Truth**: User input via Chat UI.
4. **Delivery Payload**: A chat UI where the user enters requirements, and the UI displays generated test cases.
5. **Behavioral Rules**: The system takes user input, applies a stored prompt template, and utilizes the local LLM to generate output.

## Phases and Goals
- **Phase 1: B - Blueprint (Vision & Logic)**: Complete discovery, define data schema, update project plans.
- **Phase 2: L - Link (Infrastructure & Connections)**: Setup project structure, create UI chat skeleton, and backend API wrapper to connect with Ollama.
- **Phase 3: A - Architect (Core Logic)**: Implement the prompt template system and Ollama API integration.
- **Phase 4: S - Stylize (Refinement & UI)**: Enhance the Chat UI to look professional and dynamic (animations, markdown rendering).
- **Phase 5: T - Trigger (Testing & Delivery)**: Test the full flow from UI to Ollama and back.

## Checklists
- [x] Answer Discovery Questions
- [x] Define Data Schema in `gemini.md`
- [x] Approve Blueprint
- [ ] Share and insert Prompt Template into the code
- [ ] Setup backend application (FastAPI or Node.js)
- [ ] Build Chat UI
- [ ] Integrate Ollama API (`llama3.2`)
