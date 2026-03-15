"""
TTS Engine
Uses pyttsx3 for offline speech synthesis.
Pitch manipulation handled via audio post-processing.
"""

import pyttsx3
import os
import time
from app.config import OUTPUT_DIR
from app.utils import change_pitch
from app.logger import logger

class TTSEngine:

    def __init__(self):
        self.engine = pyttsx3.init()

    def generate(self, text: str, voice_params: dict) -> str:
        timestamp = time.strftime("%Y_%m_%d_%H%M%S")
        filename = f"output_{timestamp}.wav"
        filepath = os.path.join(OUTPUT_DIR, filename)

        self.engine.setProperty("rate", voice_params["rate"])
        self.engine.setProperty("volume", voice_params["volume"])

        temp_file = "temp.wav"
        self.engine.save_to_file(text, temp_file)
        self.engine.runAndWait()

        change_pitch(temp_file, filepath, voice_params["pitch_factor"])
        os.remove(temp_file)

        logger.info(f"Generated file: {filename}")

        return filename