
import numpy as np


def generate_white_noise(audio, noise_level=0.05):

    # Generate random Gaussian noise
    noise = np.random.normal(
        0,
        noise_level,
        len(audio)
    )

    # Add noise to original audio
    noisy_audio = audio + noise

    return noisy_audio, noise
