import soundfile as sf
import numpy as np
import os


def mix_tracks(drums, bass, other, output_name):

    os.makedirs("data/edited", exist_ok=True)

    output_file = f"data/edited/{output_name}"

    d, sr = sf.read(drums)
    b, _ = sf.read(bass)
    o, _ = sf.read(other)

    length = min(len(d), len(b), len(o))

    mix = d[:length] + b[:length] + o[:length]

    sf.write(output_file, mix, sr)

    return output_file