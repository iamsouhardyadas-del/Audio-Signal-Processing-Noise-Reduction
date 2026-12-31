
import numpy as np
import matplotlib.pyplot as plt


# ==========================================
# 1. FIND LOUDEST AUDIO SECTION
# ==========================================

def find_loudest_section(audio, sample_rate, duration=0.1):

    if len(audio) == 0:
        raise ValueError("Audio is empty.")

    if sample_rate <= 0:
        raise ValueError("Sampling rate must be positive.")

    samples = min(
        max(1, int(duration * sample_rate)),
        len(audio)
    )

    squared_audio = np.square(audio)

    cumulative_energy = np.concatenate((
        [0],
        np.cumsum(squared_audio)
    ))

    window_energy = (
        cumulative_energy[samples:]
        - cumulative_energy[:-samples]
    )

    start = int(np.argmax(window_energy))

    end = start + samples

    return start, end


# ==========================================
# 2. COMPLETE WAVEFORM VISUALISATION
# ==========================================

def plot_all_waveforms(
    original,
    noisy,
    low_pass,
    high_pass,
    band_pass,
    sample_rate
):

    # Store all signals with their titles
    signals = [
        ("Original Audio", original),
        ("Noisy Audio", noisy),
        ("Low-Pass Filtered Audio", low_pass),
        ("High-Pass Filtered Audio", high_pass),
        ("Band-Pass Filtered Audio", band_pass)
    ]

    # Check whether all signals have equal lengths
    if not all(
        len(signal) == len(original)
        for _, signal in signals
    ):
        raise ValueError(
            "All audio signals must have equal lengths."
        )

    # Find the loudest section of original audio
    start, end = find_loudest_section(
        original,
        sample_rate,
        duration=0.1
    )

    # Generate time values using the actual audio position
    time = np.arange(start, end) / sample_rate

    # Create five vertically arranged graphs
    fig, axes = plt.subplots(
        nrows=5,
        ncols=1,
        figsize=(14, 12),
        sharex=True
    )

    # Main figure title
    fig.suptitle(
        "Audio Signal Processing - Waveform Comparison",
        fontsize=17,
        fontweight="bold"
    )

    # Plot each audio signal
    for ax, (title, signal) in zip(axes, signals):

        # Extract the same audio section
        segment = signal[start:end]

        ax.plot(
            time,
            segment,
            linewidth=0.9
        )

        # Individual graph title
        ax.set_title(
            title,
            fontsize=12,
            fontweight="bold",
            pad=7
        )

        ax.set_ylabel(
            "Amplitude",
            fontsize=10
        )

        # Grid settings
        ax.grid(
            True,
            linestyle="--",
            alpha=0.6
        )

        ax.tick_params(
            axis="both",
            labelsize=9
        )

    # Common X-axis label
    axes[-1].set_xlabel(
        "Time (Seconds)",
        fontsize=11
    )

    # Display selected audio section
    print(
        "\nComparing audio section:",
        round(start / sample_rate, 3),
        "to",
        round(end / sample_rate, 3),
        "seconds"
    )

    # Organise spacing and prevent overlapping titles
    fig.tight_layout(
        rect=[0, 0, 1, 0.975],
        h_pad=1.5
    )

    # Display all graphs together
    plt.show()
