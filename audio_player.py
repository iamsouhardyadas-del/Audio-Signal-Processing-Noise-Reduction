
import sounddevice as sd


# ==========================================
# PLAY AUDIO (COMMAND LINE)
# ==========================================

def play_audio(audio, sample_rate):

    if len(audio) == 0:
        raise ValueError("Audio is empty.")

    sd.play(audio, sample_rate)
    sd.wait()


# ==========================================
# PLAY AUDIO (GUI)
# ==========================================

def play_audio_async(audio, sample_rate):

    if len(audio) == 0:
        raise ValueError("Audio is empty.")

    # Non-blocking playback for Tkinter
    sd.play(audio, sample_rate)


# ==========================================
# STOP AUDIO
# ==========================================

def stop_audio():

    sd.stop()
