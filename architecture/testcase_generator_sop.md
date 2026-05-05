# SOP: Test Case Generator

## 1. Goal
Generate comprehensive software test cases based on user requirements using a local LLM via the Ollama API (model `llama3.2`). 

## 2. Inputs
- **User Input:** A string containing the feature description or requirements.
- **Model:** `llama3.2`
- **Prompt Template:**
    ```text
    You are an expert QA Automation Engineer. Based on the following user requirements, generate comprehensive test cases.
    Follow a structured format:
    1. Test Case ID
    2. Description
    3. Pre-conditions
    4. Steps
    5. Expected Result

    User Requirements:
    {user_input}
    ```

## 3. Tool Logic (`tools/generate_testcases.py`)
1. Receive `user_input` as an argument.
2. Format the `PROMPT_TEMPLATE` with the given `user_input`.
3. Construct the JSON payload for Ollama: `{"model": "llama3.2", "prompt": "<formatted_prompt>", "stream": false}`.
4. Send a POST request to `http://localhost:11434/api/generate`.
5. Parse the `response` field from the returned JSON.
6. Return the test cases in markdown format.

## 4. Edge Cases & Error Handling
- **Ollama Not Running:** The HTTP request will fail. Catch `ConnectionError` and return a user-friendly error message stating Ollama is offline.
- **Model Not Found:** Ollama returns an error if `llama3.2` is not installed. Return a message instructing the user to run `ollama run llama3.2`.
- **Empty Input:** If the user input is empty, return an error indicating input is required.
