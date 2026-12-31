
from scipy.signal import butter, sosfiltfilt


# ==========================================
# LOW-PASS BUTTERWORTH FILTER
# ==========================================

def low_pass_filter(audio, sample_rate, cutoff=3000):

    if not 0 < cutoff < sample_rate / 2:
        raise ValueError(
            "Cutoff frequency must be between 0 and Nyquist frequency."
        )

    sos = butter(
        4,
        cutoff,
        btype="lowpass",
        fs=sample_rate,
        output="sos"
    )

    filtered_audio = sosfiltfilt(sos, audio)

    return filtered_audio


# ==========================================
# HIGH-PASS BUTTERWORTH FILTER
# ==========================================

def high_pass_filter(audio, sample_rate, cutoff=3000):

    if not 0 < cutoff < sample_rate / 2:
        raise ValueError(
            "Cutoff frequency must be between 0 and Nyquist frequency."
        )

    sos = butter(
        4,
        cutoff,
        btype="highpass",
        fs=sample_rate,
        output="sos"
    )

    filtered_audio = sosfiltfilt(sos, audio)

    return filtered_audio


# ==========================================
# BAND-PASS BUTTERWORTH FILTER
# ==========================================

def band_pass_filter(
    audio,
    sample_rate,
    low_cutoff=300,
    high_cutoff=3000
):

    nyquist = sample_rate / 2

    if not 0 < low_cutoff < high_cutoff < nyquist:
        raise ValueError(
            "Cutoff frequencies must satisfy: "
            "0 < low_cutoff < high_cutoff < Nyquist frequency."
        )

    sos = butter(
        4,
        [low_cutoff, high_cutoff],
        btype="bandpass",
        fs=sample_rate,
        output="sos"
    )

    filtered_audio = sosfiltfilt(sos, audio)

    return filtered_audio
