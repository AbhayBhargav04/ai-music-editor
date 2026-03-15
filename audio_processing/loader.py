import librosa


def load_audio(file_path):

    audio, sr = librosa.load(file_path, sr=None, mono=True)

    return audio, sr