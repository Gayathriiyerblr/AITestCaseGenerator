from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import sys
import os

# Add tools dir to path so we can import the atomic tool
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from tools.generate_testcases import generate_testcases

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class PromptRequest(BaseModel):
    user_input: str

@app.post("/api/generate")
async def api_generate_testcases(request: PromptRequest):
    # Layer 2 Navigation: Route the data to the Layer 3 Tool
    result = generate_testcases(request.user_input)
    return result

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
