from pydub import AudioSegment
import os


def export_audio(input_file, output_name, format):

    os.makedirs("data/edited", exist_ok=True)

    output_path = f"data/edited/{output_name}"

    audio = AudioSegment.from_file(input_file)

    audio.export(output_path, format=format)

    return output_path