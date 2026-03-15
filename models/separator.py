import os

from models.demucs_model import run_demucs
from models.mdx_model import run_mdx


def stems_exist(model_name, filename):

    path = f"data/separated/{model_name}/{filename}"

    return (
        os.path.exists(f"{path}/vocals.wav") and
        os.path.exists(f"{path}/drums.wav") and
        os.path.exists(f"{path}/bass.wav") and
        os.path.exists(f"{path}/other.wav")
    )


def separate_audio(input_file):

    filename = os.path.splitext(os.path.basename(input_file))[0]

    demucs_path = f"data/separated/htdemucs/{filename}"
    mdx_path = f"data/separated/mdx_extra_q/{filename}"

    # Run Demucs only if stems are missing
    if not stems_exist("htdemucs", filename):
        print("Running Demucs...")
        demucs_result = run_demucs(input_file)
    else:
        print("Using cached Demucs stems...")
        demucs_result = {
            "vocals": f"{demucs_path}/vocals.wav",
            "drums": f"{demucs_path}/drums.wav",
            "bass": f"{demucs_path}/bass.wav",
            "other": f"{demucs_path}/other.wav"
        }

    # Run MDX only if stems are missing
    if not stems_exist("mdx_extra_q", filename):
        print("Running MDX...")
        mdx_result = run_mdx(input_file)
    else:
        print("Using cached MDX stems...")
        mdx_result = {
            "vocals": f"{mdx_path}/vocals.wav",
            "drums": f"{mdx_path}/drums.wav",
            "bass": f"{mdx_path}/bass.wav",
            "other": f"{mdx_path}/other.wav"
        }

    # Ensemble strategy
    vocals = mdx_result["vocals"]      # MDX vocals are cleaner
    drums = demucs_result["drums"]
    bass = demucs_result["bass"]
    other = demucs_result["other"]

    return {
        "vocals": vocals,
        "drums": drums,
        "bass": bass,
        "other": other
    }
