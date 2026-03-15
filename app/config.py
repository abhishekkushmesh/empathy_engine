"""
Configuration file for Empathy Engine
All tunable parameters are centralized here.
"""

VOICE_CONFIG = {
    "neutral": {
        "rate": 160,
        "pitch_factor": 1.0,
        "volume": 1.0
    },
    "happy": {
        "rate_min": 180,
        "rate_max": 220,
        "pitch_min": 1.10,
        "pitch_max": 1.25,
        "volume": 1.05
    },
    "frustrated": {
        "rate_min": 120,
        "rate_max": 150,
        "pitch_min": 0.80,
        "pitch_max": 0.90,
        "volume": 0.95
    }
}

OUTPUT_DIR = "static/audio"