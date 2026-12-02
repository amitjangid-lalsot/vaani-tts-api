from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
import edge_tts
import uuid
import os

app = FastAPI()

# Aapki website se request allow karne ke liye CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class TTSRequest(BaseModel):
    text: str
    voice: str = "hi-IN-SwaraNeural"
    rate: str = "+0%"  # Example: "+10%", "-10%"

@app.get("/")
def home():
    return {"status": "Vaani TTS API is running!"}

@app.get("/voices")
def get_voices():
    return [
        {"id": "hi-IN-SwaraNeural", "name": "Swara (Hindi Female)"},
        {"id": "hi-IN-MadhurNeural", "name": "Madhur (Hindi Male)"},
        {"id": "en-IN-NeerjaNeural", "name": "Neerja (Indian English Female)"},
        {"id": "en-IN-PrabhatNeural", "name": "Prabhat (Indian English Male)"},
    ]

@app.post("/tts")
async def generate_tts(req: TTSRequest):
    if not req.text.strip():
        raise HTTPException(status_code=400, detail="Text khali nahi ho sakta")
    
    filename = f"/tmp/{uuid.uuid4()}.mp3"
    try:
        communicate = edge_tts.Communicate(req.text, req.voice, rate=req.rate)
        await communicate.save(filename)
        return FileResponse(filename, media_type="audio/mpeg", filename="vaani-audio.mp3")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
