import subprocess
import os

def run_mdx(input_file):

    command = [
        "demucs",
        "-n",
        "mdx_extra_q",
        input_file
    ]

    subprocess.run(command)

    filename = os.path.splitext(os.path.basename(input_file))[0]

    output_folder = f"separated/mdx_extra_q/{filename}"

    return {
        "vocals": f"{output_folder}/vocals.wav",
        "drums": f"{output_folder}/drums.wav",
        "bass": f"{output_folder}/bass.wav",
        "other": f"{output_folder}/other.wav"
    }