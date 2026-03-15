from models.separator import separate_audio
from audio_processing.instrumental_generator import generate_instrumental
from visualization.waveform import show_waveform


if __name__ == "__main__":

    song = "Machi-Open-The-Bottle.mp3"

    # Run separation using Demucs + MDX
    result = separate_audio(song)

    print("Separated files:")
    for k, v in result.items():
        print(k, "->", v)

    # Generate instrumental
    instrumental_path = generate_instrumental(
        result["drums"],
        result["bass"],
        result["other"],
        "instrumental.wav"
    )

    print("Generated instrumental ->", instrumental_path)

    show_waveform(instrumental_path)