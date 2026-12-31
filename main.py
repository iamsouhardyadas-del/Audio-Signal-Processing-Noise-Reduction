
from audio_player import play_audio, stop_audio

from audio_loader import load_audio

from noise_generator import generate_white_noise

from digital_filters import (
    low_pass_filter,
    high_pass_filter,
    band_pass_filter
)

from visualisation import plot_all_waveforms

from signal_analysis import (
    calculate_peak_amplitude,
    calculate_peak_to_peak,
    calculate_rms,
    calculate_signal_energy,
    calculate_snr,
    calculate_output_snr,
    calculate_snr_improvement
)


# ==========================================
# 1. LOAD AUDIO FILE
# ==========================================

audio, sample_rate, duration = load_audio(
    "audio/test_audio.wav"
)


# ==========================================
# 2. AUDIO INFORMATION
# ==========================================

print("\n========== AUDIO INFORMATION ==========")

print("Audio Loaded Successfully!")
print("---------------------------------------")

print("Sampling Rate:", sample_rate, "Hz")
print("Duration:", round(duration, 2), "seconds")
print("Total Samples:", len(audio))
print("Audio Shape:", audio.shape)

print("Maximum Amplitude:",
      round(calculate_peak_amplitude(audio), 4))

print("Minimum Amplitude:",
      round(float(audio.min()), 4))

print("=======================================")


# ==========================================
# 3. SIGNAL ANALYSIS
# ==========================================

print("\n========== SIGNAL ANALYSIS ==========")

print("Peak Amplitude:",
      round(calculate_peak_amplitude(audio), 4))

print("Peak-to-Peak Amplitude:",
      round(calculate_peak_to_peak(audio), 4))

print("RMS Amplitude:",
      round(calculate_rms(audio), 4))

print("Signal Energy:",
      round(calculate_signal_energy(audio), 4))

print("=====================================")


# ==========================================
# 4. NOISE GENERATION
# ==========================================

noisy_audio, noise = generate_white_noise(
    audio,
    noise_level=0.05
)

print("\n========== NOISE GENERATION ==========")

print("Noise Generated Successfully!")
print("Noise Level: 0.05")

print("Original Audio Samples:", len(audio))
print("Noisy Audio Samples:", len(noisy_audio))

print("======================================")


# ==========================================
# 5. INPUT SNR ANALYSIS
# ==========================================

input_snr = calculate_snr(
    audio,
    noise
)

print("\n========== INPUT SNR ANALYSIS ==========")

print("Input SNR:", round(input_snr, 2), "dB")

print("========================================")


# ==========================================
# 6. DIGITAL FILTERING
# ==========================================

# LOW-PASS FILTER

low_pass_audio = low_pass_filter(
    noisy_audio,
    sample_rate,
    cutoff=3000
)


# HIGH-PASS FILTER

high_pass_audio = high_pass_filter(
    noisy_audio,
    sample_rate,
    cutoff=3000
)


# BAND-PASS FILTER

band_pass_audio = band_pass_filter(
    noisy_audio,
    sample_rate,
    low_cutoff=300,
    high_cutoff=3000
)


print("\n========== DIGITAL FILTERING ==========")

print("Low-Pass Filter: Applied Successfully!")
print("High-Pass Filter: Applied Successfully!")
print("Band-Pass Filter: Applied Successfully!")

print("=======================================")


# ==========================================
# 7. OUTPUT SNR ANALYSIS
# ==========================================

low_pass_snr = calculate_output_snr(
    audio,
    low_pass_audio
)

high_pass_snr = calculate_output_snr(
    audio,
    high_pass_audio
)

band_pass_snr = calculate_output_snr(
    audio,
    band_pass_audio
)


# ==========================================
# 8. SNR IMPROVEMENT
# ==========================================

low_pass_improvement = calculate_snr_improvement(
    input_snr,
    low_pass_snr
)

high_pass_improvement = calculate_snr_improvement(
    input_snr,
    high_pass_snr
)

band_pass_improvement = calculate_snr_improvement(
    input_snr,
    band_pass_snr
)


# ==========================================
# 9. FILTER PERFORMANCE
# ==========================================

print("\n========== FILTER PERFORMANCE ==========")

print("Input SNR:",
      round(input_snr, 2), "dB")

print("----------------------------------------")

print("Low-Pass Output SNR:",
      round(low_pass_snr, 2), "dB")

print("Low-Pass SNR Improvement:",
      round(low_pass_improvement, 2), "dB")

print("----------------------------------------")

print("High-Pass Output SNR:",
      round(high_pass_snr, 2), "dB")

print("High-Pass SNR Improvement:",
      round(high_pass_improvement, 2), "dB")

print("----------------------------------------")

print("Band-Pass Output SNR:",
      round(band_pass_snr, 2), "dB")

print("Band-Pass SNR Improvement:",
      round(band_pass_improvement, 2), "dB")

print("========================================")


# ==========================================
# 10. COMPLETE WAVEFORM VISUALISATION
# ==========================================

print("\nDisplaying All Waveforms Together...")

plot_all_waveforms(
    audio,
    noisy_audio,
    low_pass_audio,
    high_pass_audio,
    band_pass_audio,
    sample_rate
)


# ==========================================
# 11. AUDIO PLAYBACK
# ==========================================

print("\n========== AUDIO PLAYBACK ==========")

while True:

    print("\n1. Original Audio")
    print("2. Noisy Audio")
    print("3. Low-Pass Filtered Audio")
    print("4. High-Pass Filtered Audio")
    print("5. Band-Pass Filtered Audio")
    print("6. Stop Playback")
    print("7. Exit Playback Menu")

    choice = input("\nSelect an option (1-7): ").strip()

    if choice == "1":

        print("\nPlaying Original Audio...")

        play_audio(audio, sample_rate)

    elif choice == "2":

        print("\nPlaying Noisy Audio...")

        play_audio(noisy_audio, sample_rate)

    elif choice == "3":

        print("\nPlaying Low-Pass Filtered Audio...")

        play_audio(low_pass_audio, sample_rate)

    elif choice == "4":

        print("\nPlaying High-Pass Filtered Audio...")

        play_audio(high_pass_audio, sample_rate)

    elif choice == "5":

        print("\nPlaying Band-Pass Filtered Audio...")

        play_audio(band_pass_audio, sample_rate)

    elif choice == "6":

        stop_audio()

        print("\nAudio Playback Stopped!")

    elif choice == "7":

        stop_audio()

        print("\nExiting Audio Playback Menu...")

        break

    else:

        print("\nInvalid Choice! Please select between 1 and 7.")


print("====================================")


# ==========================================
# 12. PROJECT COMPLETION
# ==========================================

print("\n========== PROJECT STATUS ==========")

print("Audio Processing Completed Successfully!")

print("Original Audio: Available")
print("Noisy Audio: Available")

print("Low-Pass Filtered Audio: Available")
print("High-Pass Filtered Audio: Available")
print("Band-Pass Filtered Audio: Available")

print("Combined Waveform Comparison: Completed")
print("SNR Analysis: Completed")
print("Audio Playback: Completed")

print("====================================")
