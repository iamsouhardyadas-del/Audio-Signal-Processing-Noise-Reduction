# Audio Signal Processing & Noise Reduction

A Python-based Digital Signal Processing (DSP) project that explores audio signal analysis, artificial noise generation, and noise reduction using Butterworth digital filters.

The application introduces Gaussian white noise into an input audio signal, processes the noisy signal using Low-Pass, High-Pass, and Band-Pass filters, and evaluates the results using signal analysis techniques and Signal-to-Noise Ratio (SNR) calculations.

The project also features a graphical user interface (GUI) developed using Tkinter, allowing users to load audio files, perform signal processing, visualise waveforms, analyse signal parameters, and listen to the original and processed audio.

---

## Table of Contents

- [Project Overview](#project-overview)
- [Objectives](#objectives)
- [Features](#features)
- [Technologies Used](#technologies-used)
- [Project Structure](#project-structure)
- [Digital Signal Processing Concepts](#digital-signal-processing-concepts)
- [System Workflow](#system-workflow)
- [Filtering Techniques](#filtering-techniques)
- [Signal Analysis Parameters](#signal-analysis-parameters)
- [Installation and Setup](#installation-and-setup)
- [How to Run](#how-to-run)
- [Results and Analysis](#results-and-analysis)
- [Applications](#applications)
- [Limitations](#limitations)
- [Future Improvements](#future-improvements)
- [Author](#author)

---

## Project Overview

Audio signals often contain unwanted noise that can affect their quality and intelligibility. Digital Signal Processing provides several techniques to analyse, modify, and improve audio signals.

This project demonstrates a basic audio noise reduction system using Python and its scientific computing libraries.

An input WAV audio file is first loaded and analysed. Artificial Gaussian white noise is then generated and added to the original signal to simulate a noisy audio environment.

The noisy signal is passed through three different Butterworth digital filters:

1. Low-Pass Filter
2. High-Pass Filter
3. Band-Pass Filter

The original, noisy, and filtered signals are then compared using waveform visualisation and numerical signal analysis. SNR calculations are also performed to estimate signal quality and evaluate the effect of filtering.

---

## Objectives

The primary objectives of this project are:

- To understand the fundamentals of digital audio signal processing.
- To load and analyse audio signals using Python.
- To generate Gaussian white noise and simulate noisy audio conditions.
- To implement Butterworth digital filters for frequency-based signal processing.
- To understand the behaviour of Low-Pass, High-Pass, and Band-Pass filters.
- To calculate important signal parameters such as RMS, peak amplitude, and signal energy.
- To evaluate signal quality using Signal-to-Noise Ratio (SNR).
- To compare audio waveforms before and after filtering.
- To develop an interactive desktop application for audio signal processing.

---

## Features

### 1. Audio Loading

- Load WAV audio files from the local system.
- Extract sampling frequency and audio duration.
- Convert stereo audio into mono for simplified processing.
- Display basic audio information.

### 2. Noise Generation

- Generate artificial Gaussian white noise.
- Control the noise level.
- Add generated noise to the original audio signal.
- Produce a noisy audio signal for further processing.

### 3. Digital Filtering

- Implement Butterworth Low-Pass filtering.
- Implement Butterworth High-Pass filtering.
- Implement Butterworth Band-Pass filtering.
- Process noisy audio using different frequency ranges.

### 4. Signal Analysis

- Calculate peak amplitude.
- Calculate peak-to-peak amplitude.
- Calculate Root Mean Square (RMS).
- Calculate signal energy and signal power.
- Calculate input and estimated output SNR.
- Calculate SNR improvement.

### 5. Waveform Visualisation

- Plot the original audio waveform.
- Plot the noisy audio waveform.
- Plot Low-Pass filtered audio.
- Plot High-Pass filtered audio.
- Plot Band-Pass filtered audio.
- Compare the signals over the same time interval.

### 6. Audio Playback

- Play the original audio.
- Play the noisy audio.
- Listen to Low-Pass filtered audio.
- Listen to High-Pass filtered audio.
- Listen to Band-Pass filtered audio.
- Stop audio playback.

### 7. Graphical User Interface

- Interactive desktop interface using Tkinter.
- Audio file selection through a file dialog.
- Dedicated controls for audio processing.
- Display of audio information and processing results.
- Integrated waveform visualisation and playback controls.

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| NumPy | Numerical operations and signal calculations |
| SciPy | Digital filter design and signal processing |
| Matplotlib | Waveform plotting and visualisation |
| SoundFile | Reading WAV audio files |
| SoundDevice | Audio playback |
| Tkinter | Graphical User Interface |

---

## Project Structure

```text
Audio-Signal-Processing-Noise-Reduction/
│
├── audio/
│
├── main.py
├── gui.py
├── audio_loader.py
├── audio_player.py
├── digital_filters.py
├── noise_generator.py
├── signal_analysis.py
├── visualisation.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

### Module Description

| File | Description |
|---|---|
| `main.py` | Command-line execution of the audio processing system |
| `gui.py` | Main graphical user interface |
| `audio_loader.py` | Loads audio files and extracts audio information |
| `audio_player.py` | Handles audio playback and stopping |
| `noise_generator.py` | Generates Gaussian white noise and adds it to the original signal |
| `digital_filters.py` | Implements Butterworth Low-Pass, High-Pass, and Band-Pass filters |
| `signal_analysis.py` | Calculates signal parameters and SNR |
| `visualisation.py` | Generates waveform comparisons |
| `requirements.txt` | Contains the required Python dependencies |

**Note:** The `audio` folder is used for storing local audio input files. Audio recordings are not included in the repository.

---

## Digital Signal Processing Concepts

### 1. Audio Signal Representation

An audio signal is represented as a discrete sequence of samples obtained by sampling a continuous-time signal.

The discrete-time signal can be represented as:

$$
x[n] = x(nT_s)
$$

Where:

- $x[n]$ = Discrete audio signal
- $T_s$ = Sampling period
- $n$ = Sample index

The sampling frequency is:

$$
f_s = \frac{1}{T_s}
$$

The relationship between sampling frequency and sampling period determines how frequently the continuous-time signal is sampled.

In this project, audio is processed digitally using its sampled amplitude values.

### 2. Gaussian White Noise

White noise is a random signal containing frequency components distributed across a broad frequency range.

Gaussian white noise is generated using a normal probability distribution:

$$
w[n] \sim \mathcal{N}(0,\sigma^2)
$$

Where:

- $w[n]$ = Noise sample
- $\sigma$ = Standard deviation
- $\mathcal{N}$ = Normal distribution

The noisy signal is obtained by adding noise to the original signal:

$$
y[n] = x[n] + w[n]
$$

Where:

- $x[n]$ = Original audio
- $w[n]$ = Generated noise
- $y[n]$ = Noisy audio

This allows the system to simulate noise contamination in an audio signal.

### 3. Digital Filtering

Digital filters modify the frequency components of a discrete-time signal.

They are used to attenuate unwanted frequency components while allowing selected frequency ranges to pass.

This project uses Butterworth filters because of their maximally flat magnitude response in the passband.

---

## System Workflow

The complete processing sequence is:

1. Load the input WAV audio file.
2. Extract sampling frequency, duration, and audio samples.
3. Analyse the original signal.
4. Generate Gaussian white noise.
5. Add noise to the original signal.
6. Calculate the input SNR.
7. Apply Low-Pass, High-Pass, and Band-Pass Butterworth filters.
8. Calculate output SNR estimates and SNR improvement.
9. Visualise the original, noisy, and filtered waveforms.
10. Play the different audio signals for comparison.

---

## Filtering Techniques

### 1. Low-Pass Filter

A Low-Pass Filter allows frequencies below a specified cutoff frequency to pass while attenuating frequencies above it.

**Implementation parameters:**

- Filter type: Butterworth
- Cutoff frequency: 3000 Hz

It is useful for reducing higher-frequency components in a noisy signal.

### 2. High-Pass Filter

A High-Pass Filter allows frequencies above a specified cutoff frequency to pass while attenuating frequencies below it.

**Implementation parameters:**

- Filter type: Butterworth
- Cutoff frequency: 3000 Hz

It is useful for examining higher-frequency components and reducing lower-frequency components.

### 3. Band-Pass Filter

A Band-Pass Filter allows frequencies within a specified frequency range to pass while attenuating frequencies outside that range.

**Implementation parameters:**

- Lower cutoff frequency: 300 Hz
- Upper cutoff frequency: 3000 Hz

It is useful for isolating a selected frequency band.

### Filtering Implementation

The filters are designed using SciPy's Butterworth filter design function.

Second-order sections (SOS) are used for numerical stability, and forward-backward filtering is performed using `sosfiltfilt`.

This approach avoids phase delay in the offline filtered output.

---

## Signal Analysis Parameters

The project calculates several important parameters to understand the behaviour of the audio signal.

Let:

- $x[n]$ = Input discrete-time signal
- $N$ = Total number of samples
- $n$ = Sample index

### 1. Peak Amplitude

Peak amplitude represents the maximum absolute amplitude of the signal.

$$
A_{\text{peak}} =
\max_{0 \leq n < N} |x[n]|
$$

### 2. Peak-to-Peak Amplitude

Peak-to-peak amplitude represents the difference between the maximum and minimum signal amplitudes.

$$
A_{\text{pp}} = x_{\max} - x_{\min}
$$

Where:

- $x_{\max}$ = Maximum signal amplitude
- $x_{\min}$ = Minimum signal amplitude

### 3. Root Mean Square (RMS)

RMS represents the effective amplitude of the signal and provides a measure of its average magnitude.

$$
x_{\text{RMS}} =
\sqrt{
\frac{1}{N}
\sum_{n=0}^{N-1} x[n]^2
}
$$

### 4. Signal Energy

Signal energy is calculated by summing the squared amplitude of all samples.

$$
E = \sum_{n=0}^{N-1} x[n]^2
$$

### 5. Signal Power

Average signal power is calculated as the mean of the squared sample amplitudes.

$$
P = \frac{1}{N}
\sum_{n=0}^{N-1} x[n]^2
$$

### 6. Signal-to-Noise Ratio (SNR)

SNR measures the ratio of signal power to noise power, expressed in decibels (dB).

$$
\text{SNR}_{\text{dB}} =
10\log_{10}
\left(
\frac{P_{\text{signal}}}
{P_{\text{noise}}}
\right)
$$

Where:

- $P_{\text{signal}}$ = Average signal power
- $P_{\text{noise}}$ = Average noise power

A higher SNR generally indicates a stronger signal relative to noise.

### 7. SNR Improvement

SNR improvement represents the change in SNR after processing.

$$
\Delta \text{SNR} =
\text{SNR}_{\text{output}}
-
\text{SNR}_{\text{input}}
$$

A positive value indicates an increase in the estimated SNR, whereas a negative value indicates a decrease.

In this project, the output SNR is estimated using the difference between the original and processed signals.

The residual error is calculated as:

$$
e[n] = x[n] - x_{\text{processed}}[n]
$$

The estimated output SNR is:

$$
\text{SNR}_{\text{output}} =
10\log_{10}
\left(
\frac{
\displaystyle\sum_{n=0}^{N-1}x[n]^2
}{
\displaystyle\sum_{n=0}^{N-1}e[n]^2
}
\right)
$$

**Note:** This estimation treats all differences between the original and processed signals, including filter-induced signal distortion, as residual error. Therefore, it is a comparative metric rather than a perfect measurement of noise removal.

---

## Installation and Setup

### Prerequisites

- Python 3.10 or later recommended.
- Git.
- VS Code or another Python IDE.

### Step 1: Clone the Repository

```bash
git clone https://github.com/iamsouhardyadas-del/Audio-Signal-Processing-Noise-Reduction.git
```

### Step 2: Navigate to the Project Directory

```bash
cd Audio-Signal-Processing-Noise-Reduction
```

### Step 3: Create a Virtual Environment (Optional)

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

---

## How to Run

### Graphical User Interface

Run the following command:

```bash
python gui.py
```

The application window will open.

1. Click **Load Audio**.
2. Select a WAV audio file.
3. View the audio information.
4. Click **Process Audio**.
5. Review the processing results and SNR values.
6. Click **View Waveforms** to compare the signals.
7. Use the playback controls to listen to the original, noisy, and filtered audio.

### Command-Line Version

The command-line implementation can also be executed using:

```bash
python main.py
```

### Audio Input

Place your own WAV audio file inside the `audio` folder, or select an audio file directly through the GUI.

---

## Results and Analysis

The system produces five signals for comparison:

1. Original Audio
2. Noisy Audio
3. Low-Pass Filtered Audio
4. High-Pass Filtered Audio
5. Band-Pass Filtered Audio

The generated waveforms allow visual comparison of amplitude variations before and after filtering.

The audio playback functionality provides an additional way to evaluate the differences between the processed signals.

SNR calculations provide numerical estimates of signal quality and help compare the effects of the different filtering techniques.

Actual results may vary depending on the input audio, generated noise, and selected filter parameters.

---

## Applications

The concepts demonstrated in this project are relevant to:

- Digital audio processing.
- Speech signal processing.
- Noise reduction and audio enhancement.
- Communication systems.
- Biomedical signal processing.
- Audio analysis and filtering applications.

---

## Limitations

- Noise is artificially generated using Gaussian white noise.
- The current implementation uses offline audio processing rather than real-time filtering.
- The output SNR calculation includes both residual noise and signal distortion.
- Filter performance depends on the selected cutoff frequencies and input audio characteristics.
- The current audio loader is primarily designed for WAV input.

---

## Future Improvements

- Implement real-time audio noise reduction.
- Introduce adaptive filtering techniques such as LMS and RLS.
- Explore FIR and IIR filter comparisons.
- Implement frequency-domain noise reduction using FFT.
- Add spectrogram visualisation.
- Support additional audio formats.
- Introduce adjustable filter parameters through the GUI.
- Improve noise estimation and output SNR evaluation.

---

## Author

Souhardya Das

B.Tech – Electronics and Communication Engineering

GitHub: [@iamsouhardyadas-del](https://github.com/iamsouhardyadas-del)

---

## Acknowledgement

This project was developed as a practical exploration of Digital Signal Processing, audio signal analysis, and digital filtering using Python.
