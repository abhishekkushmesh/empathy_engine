"""
Maps detected emotion + intensity → voice parameters
"""

from app.config import VOICE_CONFIG

class VoiceMapper:

    @staticmethod
    def map_voice(emotion: str, intensity: float) -> dict:

        if emotion == "happy":
            config = VOICE_CONFIG["happy"]

            rate = config["rate_min"] + (
                (config["rate_max"] - config["rate_min"]) * intensity
            )

            pitch = config["pitch_min"] + (
                (config["pitch_max"] - config["pitch_min"]) * intensity
            )

            volume = config["volume"]

        elif emotion == "frustrated":
            config = VOICE_CONFIG["frustrated"]

            rate = config["rate_max"] - (
                (config["rate_max"] - config["rate_min"]) * intensity
            )

            pitch = config["pitch_max"] - (
                (config["pitch_max"] - config["pitch_min"]) * intensity
            )

            volume = config["volume"]

        else:
            config = VOICE_CONFIG["neutral"]
            rate = config["rate"]
            pitch = config["pitch_factor"]
            volume = config["volume"]

        return {
            "rate": int(rate),
            "pitch_factor": round(pitch, 3),
            "volume": volume
        }