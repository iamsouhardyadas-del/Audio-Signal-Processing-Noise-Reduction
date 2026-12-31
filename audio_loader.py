
import soundfile as sf
import numpy as np


def load_audio(file_path):

    audio_data, sample_rate = sf.read(file_path)

    if audio_data.size == 0:
        raise ValueError("The audio file is empty.")

    if audio_data.ndim == 2:
        audio_data = np.mean(audio_data, axis=1)

    duration = len(audio_data) / sample_rate

    return audio_data, sample_rate, duration
