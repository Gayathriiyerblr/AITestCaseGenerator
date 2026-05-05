import urllib.request
import json
import sys

def test_ollama():
    url = "http://localhost:11434/api/tags"
    print(f"Connecting to {url}...")
    try:
        req = urllib.request.Request(url)
        with urllib.request.urlopen(req) as response:
            if response.status == 200:
                data = json.loads(response.read().decode())
                models = [m['name'] for m in data.get('models', [])]
                print("[SUCCESS] Ollama is running.")
                print(f"Available models: {models}")
                
                # Check for llama3.2
                if any(m.startswith('llama3.2') for m in models):
                    print("[SUCCESS] llama3.2 is available!")
                else:
                    print("[FAILED] llama3.2 is NOT found! You may need to run: ollama run llama3.2")
            else:
                print(f"[FAILED] Received unexpected status code: {response.status}")
    except Exception as e:
        print(f"[FAILED] Failed to connect to Ollama. Is it running? Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    test_ollama()
