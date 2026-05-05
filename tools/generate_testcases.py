import json
import urllib.request
import urllib.error
import sys

PROMPT_TEMPLATE = """
You are an expert QA Automation Engineer. Based on the following user requirements, generate comprehensive test cases.
Follow a structured format:
1. Test Case ID
2. Description
3. Pre-conditions
4. Steps
5. Expected Result

User Requirements:
{user_input}
"""

def generate_testcases(user_input: str) -> dict:
    if not user_input.strip():
        return {"status": "error", "error_message": "User input cannot be empty."}

    full_prompt = PROMPT_TEMPLATE.format(user_input=user_input)
    
    url = "http://localhost:11434/api/generate"
    payload = {
        "model": "llama3.2",
        "prompt": full_prompt,
        "stream": False
    }
    
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers={'Content-Type': 'application/json'})
    
    try:
        with urllib.request.urlopen(req, timeout=120) as response:
            result = json.loads(response.read().decode())
            return {"status": "success", "test_cases": result.get("response", "")}
    except urllib.error.URLError as e:
        return {"status": "error", "error_message": f"Connection to Ollama failed. Ensure it is running. Error: {e}"}
    except Exception as e:
        return {"status": "error", "error_message": f"An unexpected error occurred: {e}"}

if __name__ == "__main__":
    # Allow testing via CLI
    if len(sys.argv) > 1:
        user_in = " ".join(sys.argv[1:])
        res = generate_testcases(user_in)
        if res["status"] == "success":
            print(res["test_cases"])
        else:
            print(f"Error: {res['error_message']}")
    else:
        print("Please provide user requirements as arguments.")
