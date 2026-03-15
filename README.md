# The Empathy Engine

An AI-powered emotion-aware speech synthesis system that dynamically modulates voice characteristics based on detected emotional intensity.

## Architecture

Text → Emotion Detection (VADER + Transformer)  
→ Emotion Mapping  
→ Voice Parameter Scaling  
→ TTS Generation  
→ WAV Output  

## Emotion Detection

- VADER for sentiment intensity
- DistilRoBERTa emotion model for classification
- Combined into core emotions:
  - Happy
  - Frustrated
  - Neutral

## Voice Mapping Logic

Emotion + Intensity → Scaled:
- Rate
- Pitch
- Volume

Intensity scaling is linear interpolation between min/max bounds.

## Run Locally

```bash
pip install -r requirements.txt
python main.py