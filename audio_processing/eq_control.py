from audio_processing.loader import load_audio
import soundfile as sf
import numpy as np
import os


def apply_eq(input_file, output_name, low_gain=1.0, mid_gain=1.0, high_gain=1.0):

    os.makedirs("data/edited", exist_ok=True)

    output_file = f"data/edited/{output_name}"

    y, sr = load_audio(input_file)

    spectrum = np.fft.rfft(y)
    freqs = np.fft.rfftfreq(len(y), 1/sr)

    low = freqs < 200
    mid = (freqs >= 200) & (freqs < 2000)
    high = freqs >= 2000

    spectrum[low] *= low_gain
    spectrum[mid] *= mid_gain
    spectrum[high] *= high_gain

    processed = np.fft.irfft(spectrum)

    sf.write(output_file, processed, sr)

    return output_file