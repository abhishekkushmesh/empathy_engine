from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

from app.emotion_detector import EmotionDetector
from app.voice_mapper import VoiceMapper
from app.tts_engine import TTSEngine

app = FastAPI()
templates = Jinja2Templates(directory="templates")

detector = EmotionDetector()
tts = TTSEngine()


# ✅ Create request model (THIS IS THE CHANGE)
class TextRequest(BaseModel):
    text: str


@app.post("/generate")
def generate(request: TextRequest):
    text = request.text

    result = detector.detect(text)

    voice_params = VoiceMapper.map_voice(
        result["emotion"],
        result["intensity"]
    )

    file = tts.generate(text, voice_params)

    return {
        "emotion": result["emotion"],
        "intensity": result["intensity"],
        "audio_file": file
    }


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})