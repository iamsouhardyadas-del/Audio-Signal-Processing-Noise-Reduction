
import numpy as np


# ==========================================
# PEAK AMPLITUDE
# ==========================================

def calculate_peak_amplitude(audio):

    return float(np.max(np.abs(audio)))


# ==========================================
# PEAK-TO-PEAK AMPLITUDE
# ==========================================

def calculate_peak_to_peak(audio):

    return float(np.max(audio) - np.min(audio))


# ==========================================
# RMS AMPLITUDE
# ==========================================

def calculate_rms(audio):

    return float(np.sqrt(np.mean(np.square(audio))))


# ==========================================
# SIGNAL ENERGY
# ==========================================

def calculate_signal_energy(audio):

    return float(np.sum(np.square(audio)))


# ==========================================
# SIGNAL POWER
# ==========================================

def calculate_signal_power(audio):

    return float(np.mean(np.square(audio)))


# ==========================================
# SIGNAL-TO-NOISE RATIO
# ==========================================

def calculate_snr(original_audio, noise):

    signal_power = calculate_signal_power(original_audio)

    noise_power = calculate_signal_power(noise)

    if noise_power == 0:

        return float("inf")

    if signal_power == 0:

        return float("-inf")

    snr = 10 * np.log10(signal_power / noise_power)

    return float(snr)


# ==========================================
# OUTPUT SNR
# ==========================================

def calculate_output_snr(original_audio, processed_audio):

    noise = original_audio - processed_audio

    return calculate_snr(original_audio, noise)


# ==========================================
# SNR IMPROVEMENT
# ==========================================

def calculate_snr_improvement(input_snr, output_snr):

    return float(output_snr - input_snr)
