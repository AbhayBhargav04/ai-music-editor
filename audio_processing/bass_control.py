from audio_processing.loader import load_audio
import librosa
import soundfile as sf
import numpy as np
import os


def boost_bass(input_file, output_name, gain=6):

    os.makedirs("data/edited", exist_ok=True)

    output_file = f"data/edited/{output_name}"

    y, sr = load_audio(input_file)

    # FFT
    spectrum = np.fft.rfft(y)

    freqs = np.fft.rfftfreq(len(y), 1/sr)

    # Boost frequencies below ~200Hz
    bass_mask = freqs < 200
    spectrum[bass_mask] *= (1 + gain/10)

    enhanced = np.fft.irfft(spectrum)

    sf.write(output_file, enhanced, sr)

    return output_file