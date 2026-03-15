"""
Emotion Detection Module
Uses:
- VADER (sentiment intensity)
- HuggingFace Transformer for emotion classification
"""

from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from transformers import pipeline
import numpy as np

class EmotionDetector:
    def __init__(self):
        self.vader = SentimentIntensityAnalyzer()
        self.transformer = pipeline(
            "text-classification",
            model="j-hartmann/emotion-english-distilroberta-base",
            top_k=None
        )

    def detect(self, text: str) -> dict:
        vader_score = self.vader.polarity_scores(text)["compound"]
        transformer_output = self.transformer(text)[0]

        # Get dominant emotion
        dominant = max(transformer_output, key=lambda x: x["score"])
        emotion_label = dominant["label"]
        confidence = dominant["score"]

        intensity = min(abs(vader_score), 1.0)

        mapped_emotion = self._map_to_core_emotion(emotion_label)

        return {
            "emotion": mapped_emotion,
            "confidence": round(confidence, 3),
            "intensity": round(intensity, 3)
        }

    def _map_to_core_emotion(self, label: str) -> str:
        positive = ["joy", "love", "surprise"]
        negative = ["anger", "sadness", "fear"]

        if label.lower() in positive:
            return "happy"
        elif label.lower() in negative:
            return "frustrated"
        return "neutral"