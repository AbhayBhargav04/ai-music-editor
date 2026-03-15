from audio_processing.loader import load_audio
import librosa
import soundfile as sf
import os

def change_pitch(input_file, output_name, semitones):

    os.makedirs("data/edited", exist_ok=True)

    output_file = f"data/edited/{output_name}"

    y, sr = load_audio(input_file)

    shifted = librosa.effects.pitch_shift(
        y,
        sr=sr,
        n_steps=semitones
    )

    sf.write(output_file, shifted, sr)

    return output_file