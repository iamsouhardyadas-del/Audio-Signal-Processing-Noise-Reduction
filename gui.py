
import tkinter as tk
from tkinter import filedialog, messagebox
import os

from audio_loader import load_audio
from noise_generator import generate_white_noise

from digital_filters import (
    low_pass_filter,
    high_pass_filter,
    band_pass_filter
)

from signal_analysis import (
    calculate_snr,
    calculate_output_snr,
    calculate_snr_improvement
)

from visualisation import plot_all_waveforms
from audio_player import play_audio_async, stop_audio


# ==========================================
# COLOUR THEME
# ==========================================

BG = "#0B1120"
CARD = "#17243A"
ACCENT = "#2563EB"
GREEN = "#15803D"
PURPLE = "#6D28D9"
RED = "#B91C1C"
GREY = "#334155"

TEXT = "#FFFFFF"
MUTED = "#CBD5E1"
BORDER = "#334155"


# ==========================================
# AUDIO VARIABLES
# ==========================================

audio = None
sample_rate = None
duration = None

noisy_audio = None
noise = None

low_pass_audio = None
high_pass_audio = None
band_pass_audio = None


# ==========================================
# BUTTON CREATION
# ==========================================

def create_button(
    parent,
    text,
    command,
    state=tk.NORMAL,
    color=ACCENT,
    width=25
):

    button = tk.Button(
        parent,
        text=text,
        command=command,
        state=state,
        width=width,
        font=("Arial", 11, "bold"),
        bg=color,
        fg="#FFFFFF",
        activebackground="#1D4ED8",
        activeforeground="#FFFFFF",
        disabledforeground="#CBD5E1",
        relief=tk.FLAT,
        bd=0,
        padx=12,
        pady=12,
        cursor="hand2",
        takefocus=True
    )

    def on_enter(event):

        if button["state"] == tk.NORMAL:
            button.config(bg="#1D4ED8")

    def on_leave(event):

        if button["state"] == tk.NORMAL:
            button.config(bg=color)

    button.bind("<Enter>", on_enter)
    button.bind("<Leave>", on_leave)

    return button


# ==========================================
# SECTION HEADING
# ==========================================

def create_section_heading(parent, title, subtitle):

    tk.Label(
        parent,
        text=title,
        font=("Arial", 15, "bold"),
        bg=CARD,
        fg=TEXT
    ).pack(
        anchor="w",
        padx=20,
        pady=(18, 5)
    )

    tk.Label(
        parent,
        text=subtitle,
        font=("Arial", 10),
        bg=CARD,
        fg=MUTED
    ).pack(
        anchor="w",
        padx=20,
        pady=(0, 15)
    )


# ==========================================
# LOAD AUDIO
# ==========================================

def load_audio_file():

    global audio, sample_rate, duration
    global noisy_audio, noise
    global low_pass_audio, high_pass_audio, band_pass_audio

    file_path = filedialog.askopenfilename(
        title="Select Audio File",
        filetypes=[
            ("WAV Audio Files", "*.wav"),
            ("All Files", "*.*")
        ]
    )

    if not file_path:
        return

    try:

        stop_audio()

        audio, sample_rate, duration = load_audio(file_path)

        noisy_audio = None
        noise = None
        low_pass_audio = None
        high_pass_audio = None
        band_pass_audio = None

        file_name = os.path.basename(file_path)

        audio_info.config(
            text=(
                f"FILE NAME: {file_name}\n\n"
                f"SAMPLING RATE: {sample_rate} Hz\n\n"
                f"DURATION: {duration:.2f} seconds\n\n"
                f"TOTAL SAMPLES: {len(audio)}"
            )
        )

        results_info.config(
            text="Audio loaded successfully.\nReady for processing.",
            fg=MUTED
        )

        status_label.config(
            text="● AUDIO LOADED",
            fg="#4ADE80"
        )

        process_button.config(state=tk.NORMAL)
        visualise_button.config(state=tk.DISABLED)

        original_button.config(state=tk.NORMAL)

        noisy_button.config(state=tk.DISABLED)
        low_pass_button.config(state=tk.DISABLED)
        high_pass_button.config(state=tk.DISABLED)
        band_pass_button.config(state=tk.DISABLED)

        messagebox.showinfo(
            "Success",
            "Audio loaded successfully!"
        )

    except Exception as error:

        messagebox.showerror(
            "Loading Error",
            str(error)
        )


# ==========================================
# PROCESS AUDIO
# ==========================================

def process_audio_file():

    global noisy_audio, noise
    global low_pass_audio, high_pass_audio, band_pass_audio

    if audio is None:

        messagebox.showwarning(
            "Warning",
            "Please load an audio file first."
        )

        return

    try:

        stop_audio()

        status_label.config(
            text="● PROCESSING AUDIO...",
            fg="#FACC15"
        )

        root.update_idletasks()

        noisy_audio, noise = generate_white_noise(
            audio,
            noise_level=0.05
        )

        low_pass_audio = low_pass_filter(
            noisy_audio,
            sample_rate,
            cutoff=3000
        )

        high_pass_audio = high_pass_filter(
            noisy_audio,
            sample_rate,
            cutoff=3000
        )

        band_pass_audio = band_pass_filter(
            noisy_audio,
            sample_rate,
            low_cutoff=300,
            high_cutoff=3000
        )

        input_snr = calculate_snr(
            audio,
            noise
        )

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

        results_info.config(
            text=(
                f"INPUT SNR: {input_snr:.2f} dB\n\n"

                f"LOW-PASS FILTER (3000 Hz)\n"
                f"Output SNR: {low_pass_snr:.2f} dB\n"
                f"SNR Improvement: {low_pass_improvement:+.2f} dB\n\n"

                f"HIGH-PASS FILTER (3000 Hz)\n"
                f"Output SNR: {high_pass_snr:.2f} dB\n"
                f"SNR Improvement: {high_pass_improvement:+.2f} dB\n\n"

                f"BAND-PASS FILTER (300-3000 Hz)\n"
                f"Output SNR: {band_pass_snr:.2f} dB\n"
                f"SNR Improvement: {band_pass_improvement:+.2f} dB"
            ),
            fg=TEXT
        )

        status_label.config(
            text="● PROCESSING COMPLETE",
            fg="#4ADE80"
        )

        visualise_button.config(state=tk.NORMAL)

        noisy_button.config(state=tk.NORMAL)
        low_pass_button.config(state=tk.NORMAL)
        high_pass_button.config(state=tk.NORMAL)
        band_pass_button.config(state=tk.NORMAL)

        messagebox.showinfo(
            "Processing Complete",
            "Audio processing completed successfully!"
        )

    except Exception as error:

        status_label.config(
            text="● PROCESSING ERROR",
            fg="#F87171"
        )

        messagebox.showerror(
            "Processing Error",
            str(error)
        )


# ==========================================
# VIEW WAVEFORMS
# ==========================================

def view_waveforms():

    if noisy_audio is None:

        messagebox.showwarning(
            "Warning",
            "Please process the audio first."
        )

        return

    try:

        plot_all_waveforms(
            audio,
            noisy_audio,
            low_pass_audio,
            high_pass_audio,
            band_pass_audio,
            sample_rate
        )

    except Exception as error:

        messagebox.showerror(
            "Visualisation Error",
            str(error)
        )


# ==========================================
# PLAY AUDIO
# ==========================================

def play_audio_file(selected_audio):

    if selected_audio is None:

        messagebox.showwarning(
            "Warning",
            "Please load or process audio first."
        )

        return

    try:

        play_audio_async(
            selected_audio,
            sample_rate
        )

    except Exception as error:

        messagebox.showerror(
            "Playback Error",
            str(error)
        )


# ==========================================
# STOP AUDIO
# ==========================================

def stop_audio_playback():

    try:

        stop_audio()

    except Exception as error:

        messagebox.showerror(
            "Playback Error",
            str(error)
        )


# ==========================================
# MAIN WINDOW
# ==========================================

root = tk.Tk()

root.title("Audio Signal Processing - Noise Reduction")
root.geometry("900x720")
root.configure(bg=BG)
root.resizable(False, False)


# ==========================================
# SCROLLABLE WINDOW
# ==========================================

container = tk.Frame(root, bg=BG)
container.pack(fill=tk.BOTH, expand=True)

canvas = tk.Canvas(
    container,
    bg=BG,
    highlightthickness=0
)

scrollbar = tk.Scrollbar(
    container,
    orient=tk.VERTICAL,
    command=canvas.yview,
    bg=CARD
)

scrollable_frame = tk.Frame(
    canvas,
    bg=BG
)

canvas_window = canvas.create_window(
    (0, 0),
    window=scrollable_frame,
    anchor="nw"
)

canvas.configure(
    yscrollcommand=scrollbar.set
)

canvas.pack(
    side=tk.LEFT,
    fill=tk.BOTH,
    expand=True
)

scrollbar.pack(
    side=tk.RIGHT,
    fill=tk.Y
)


def update_scroll_region(event):

    canvas.configure(
        scrollregion=canvas.bbox("all")
    )


def resize_scrollable_frame(event):

    canvas.itemconfig(
        canvas_window,
        width=event.width
    )


scrollable_frame.bind(
    "<Configure>",
    update_scroll_region
)

canvas.bind(
    "<Configure>",
    resize_scrollable_frame
)


# ==========================================
# MOUSE WHEEL
# ==========================================

def mouse_wheel(event):

    canvas.yview_scroll(
        int(-1 * (event.delta / 120)),
        "units"
    )


def bind_mouse_wheel(event):

    canvas.bind_all(
        "<MouseWheel>",
        mouse_wheel
    )


def unbind_mouse_wheel(event):

    canvas.unbind_all(
        "<MouseWheel>"
    )


canvas.bind("<Enter>", bind_mouse_wheel)
canvas.bind("<Leave>", unbind_mouse_wheel)


# ==========================================
# HEADER
# ==========================================

header = tk.Frame(
    scrollable_frame,
    bg=BG
)

header.pack(
    fill=tk.X,
    padx=35,
    pady=(25, 15)
)

tk.Label(
    header,
    text="AUDIO LAB",
    font=("Arial", 11, "bold"),
    bg=BG,
    fg="#60A5FA"
).pack(anchor="w")

tk.Label(
    header,
    text="Audio Signal Processing",
    font=("Arial", 25, "bold"),
    bg=BG,
    fg=TEXT
).pack(anchor="w", pady=(5, 3))

tk.Label(
    header,
    text="Noise Reduction and Digital Signal Analysis System",
    font=("Arial", 11),
    bg=BG,
    fg=MUTED
).pack(anchor="w")

status_label = tk.Label(
    header,
    text="● NO AUDIO LOADED",
    font=("Arial", 10, "bold"),
    bg=BG,
    fg=MUTED
)

status_label.pack(anchor="w", pady=(12, 0))


# ==========================================
# AUDIO INFORMATION CARD
# ==========================================

info_card = tk.Frame(
    scrollable_frame,
    bg=CARD,
    highlightbackground=BORDER,
    highlightthickness=1
)

info_card.pack(
    fill=tk.X,
    padx=35,
    pady=10
)

create_section_heading(
    info_card,
    "01  |  Audio Information",
    "Details of the loaded audio file."
)

audio_info = tk.Label(
    info_card,
    text="No audio file loaded yet.",
    font=("Arial", 11),
    bg=CARD,
    fg=MUTED,
    justify="left",
    anchor="w"
)

audio_info.pack(
    fill=tk.X,
    padx=20,
    pady=(0, 20)
)


# ==========================================
# PROCESSING CARD
# ==========================================

process_card = tk.Frame(
    scrollable_frame,
    bg=CARD,
    highlightbackground=BORDER,
    highlightthickness=1
)

process_card.pack(
    fill=tk.X,
    padx=35,
    pady=10
)

create_section_heading(
    process_card,
    "02  |  Signal Processing",
    "Load, process and visualise your audio."
)

process_buttons = tk.Frame(
    process_card,
    bg=CARD
)

process_buttons.pack(
    fill=tk.X,
    padx=20,
    pady=(0, 20)
)

load_button = create_button(
    process_buttons,
    "LOAD AUDIO",
    load_audio_file,
    color=ACCENT,
    width=30
)

load_button.pack(
    fill=tk.X,
    pady=6
)

process_button = create_button(
    process_buttons,
    "PROCESS AUDIO",
    process_audio_file,
    state=tk.DISABLED,
    color=GREEN,
    width=30
)

process_button.pack(
    fill=tk.X,
    pady=6
)

visualise_button = create_button(
    process_buttons,
    "VIEW WAVEFORMS",
    view_waveforms,
    state=tk.DISABLED,
    color=PURPLE,
    width=30
)

visualise_button.pack(
    fill=tk.X,
    pady=6
)


# ==========================================
# RESULTS CARD
# ==========================================

results_card = tk.Frame(
    scrollable_frame,
    bg=CARD,
    highlightbackground=BORDER,
    highlightthickness=1
)

results_card.pack(
    fill=tk.X,
    padx=35,
    pady=10
)

create_section_heading(
    results_card,
    "03  |  Processing Results",
    "Signal-to-noise ratio and filter performance."
)

results_info = tk.Label(
    results_card,
    text="Load an audio file and click Process Audio.",
    font=("Consolas", 11),
    bg=CARD,
    fg=MUTED,
    justify="left",
    anchor="w"
)

results_info.pack(
    fill=tk.X,
    padx=20,
    pady=(0, 20)
)


# ==========================================
# PLAYBACK CARD
# ==========================================

playback_card = tk.Frame(
    scrollable_frame,
    bg=CARD,
    highlightbackground=BORDER,
    highlightthickness=1
)

playback_card.pack(
    fill=tk.X,
    padx=35,
    pady=10
)

create_section_heading(
    playback_card,
    "04  |  Audio Playback",
    "Listen to different stages of audio processing."
)

playback_frame = tk.Frame(
    playback_card,
    bg=CARD
)

playback_frame.pack(
    fill=tk.X,
    padx=15,
    pady=(0, 20)
)

playback_frame.grid_columnconfigure(0, weight=1)
playback_frame.grid_columnconfigure(1, weight=1)


original_button = create_button(
    playback_frame,
    "PLAY ORIGINAL",
    lambda: play_audio_file(audio),
    state=tk.DISABLED,
    color=ACCENT
)

original_button.grid(
    row=0,
    column=0,
    padx=6,
    pady=6,
    sticky="ew"
)


noisy_button = create_button(
    playback_frame,
    "PLAY NOISY",
    lambda: play_audio_file(noisy_audio),
    state=tk.DISABLED,
    color=ACCENT
)

noisy_button.grid(
    row=0,
    column=1,
    padx=6,
    pady=6,
    sticky="ew"
)


low_pass_button = create_button(
    playback_frame,
    "PLAY LOW-PASS",
    lambda: play_audio_file(low_pass_audio),
    state=tk.DISABLED,
    color=ACCENT
)

low_pass_button.grid(
    row=1,
    column=0,
    padx=6,
    pady=6,
    sticky="ew"
)


high_pass_button = create_button(
    playback_frame,
    "PLAY HIGH-PASS",
    lambda: play_audio_file(high_pass_audio),
    state=tk.DISABLED,
    color=ACCENT
)

high_pass_button.grid(
    row=1,
    column=1,
    padx=6,
    pady=6,
    sticky="ew"
)


band_pass_button = create_button(
    playback_frame,
    "PLAY BAND-PASS",
    lambda: play_audio_file(band_pass_audio),
    state=tk.DISABLED,
    color=ACCENT
)

band_pass_button.grid(
    row=2,
    column=0,
    padx=6,
    pady=6,
    sticky="ew"
)


stop_button = create_button(
    playback_frame,
    "STOP PLAYBACK",
    stop_audio_playback,
    color=RED
)

stop_button.grid(
    row=2,
    column=1,
    padx=6,
    pady=6,
    sticky="ew"
)


# ==========================================
# FOOTER
# ==========================================

footer = tk.Frame(
    scrollable_frame,
    bg=BG
)

footer.pack(
    fill=tk.X,
    pady=(15, 25)
)

exit_button = create_button(
    footer,
    "EXIT APPLICATION",
    root.destroy,
    color=GREY,
    width=25
)

exit_button.pack()

tk.Label(
    footer,
    text="AUDIO SIGNAL PROCESSING PROJECT",
    font=("Arial", 9),
    bg=BG,
    fg=MUTED
).pack(pady=12)


# ==========================================
# RUN APPLICATION
# ==========================================

root.mainloop()
