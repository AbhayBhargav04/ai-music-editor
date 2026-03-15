# 🎵 AI Music Editor

An AI-powered music editing tool that separates vocals and instrumentals from songs and allows basic audio editing such as pitch shifting, bass boost, equalization, mixing, and exporting audio.

The application provides an interactive web interface using **Streamlit** and uses **Demucs + MDX models** for high-quality source separation.

---

# 🚀 Features

## AI Audio Separation
- Vocal and instrumental separation
- Uses **Demucs + MDX ensemble**
- Produces cleaner vocals and better background music extraction

## Instrumental Generation
Creates instrumental tracks by combining:
- Drums
- Bass
- Other stems

## Audio Editing
Supports several audio processing features:

- 🎚 Pitch shifting
- 🔊 Bass boost
- 🎛 Equalizer (low / mid / high frequencies)
- 🎼 Multi-track mixing

## Waveform Visualization
Interactive waveform viewer built with **WaveSurfer.js**

Features:
- Zoom
- Seek
- Play / Pause
- Track visualization

## Audio Export
Export edited tracks as:

- MP3
- WAV
- FLAC

---

# 🧠 AI Models Used

| Model | Purpose |
|-----|-----|
| Demucs | High-quality instrumental separation |
| MDX Extra Q | Cleaner vocal extraction |

The system combines both models to improve separation quality.

---

# 🏗 Project Architecture

ai-music-editor
│
├── audio_processing # Audio effects and processing
├── models # AI separation models
├── ui # Streamlit UI
├── utils # Helper utilities
├── visualization # Waveform visualization
├── config # Settings
├── data # Generated audio
│ ├── input
│ ├── edited
│ └── separated
│
├── logs
├── app.py
├── requirements.txt
└── README.md

---

# ⚙️ Installation

Clone the repository:

git clone 

cd ai-music-editor

create virtual environment:

python3 -m venv .env
source .env/bin/activate

install dependencies:

---

# ▶️ Running the Application

Start the Streamlit UI:

streamlit run ui/interface.py

Then open:

http://localhost:8501

---

# 🎧 Workflow

1. Upload a music file
2. Run AI separation
3. Extract instrumental / vocals
4. Apply audio effects
5. Mix tracks
6. Export final audio

---

# 🛠 Tech Stack

- Python
- PyTorch
- Demucs
- Librosa
- Streamlit
- NumPy
- SoundFile
- Pydub
- WaveSurfer.js

---

# 📌 Future Improvements

- GPU acceleration detection
- Real-time audio effects
- Track region selection
- Multiple track layers
- Beat detection
- Tempo adjustment

---

# 📜 License

This project is for educational and research purposes.