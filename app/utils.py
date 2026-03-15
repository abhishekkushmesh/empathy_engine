"""
Utility functions
"""

from pydub import AudioSegment
import numpy as np

def change_pitch(input_path, output_path, pitch_factor):
    sound = AudioSegment.from_file(input_path)
    new_sample_rate = int(sound.frame_rate * pitch_factor)

    pitched = sound._spawn(sound.raw_data, overrides={
        "frame_rate": new_sample_rate
    }).set_frame_rate(sound.frame_rate)

    pitched.export(output_path, format="wav")