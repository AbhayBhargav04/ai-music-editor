import librosa
import librosa.display
import matplotlib.pyplot as plt

def show_waveform(audio_path):

    y, sr = librosa.load(audio_path, sr=None)

    plt.figure(figsize=(12,4))
    librosa.display.waveshow(y, sr=sr)

    plt.title(f"Waveform: {audio_path}")
    plt.xlabel("Time (seconds)")
    plt.ylabel("Amplitude")

    plt.show()