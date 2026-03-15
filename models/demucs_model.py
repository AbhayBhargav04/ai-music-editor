import subprocess
import os

def run_demucs(input_file):

    command = [
        "demucs",
        "-n",
        "htdemucs",
        input_file
    ]

    subprocess.run(command)

    filename = os.path.splitext(os.path.basename(input_file))[0]

    output_folder = f"separated/htdemucs/{filename}"

    return {
        "vocals": f"{output_folder}/vocals.wav",
        "drums": f"{output_folder}/drums.wav",
        "bass": f"{output_folder}/bass.wav",
        "other": f"{output_folder}/other.wav"
    }