import os
from fastapi import FastAPI, HTTPException
from dotenv import load_dotenv
import google.generativeai as genai
from model import ChatRequest
from fastapi.middleware.cors import CORSMiddleware

# Load environment variables
load_dotenv()

# Get API key
API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise RuntimeError("Gemini API key is missing")

# Configure Gemini
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel("gemini-flash-latest")

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

chat_session = model.start_chat(history=[])

@app.post("/chat")
async def chatbox(req: ChatRequest):
    try:
        response = chat_session.send_message(req.message)

        if not response or not response.text:
            raise ValueError("Empty response from Gemini")

        return {"reply": response.text}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))