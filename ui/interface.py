import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st

from audio_processing.mixer import mix_tracks
from audio_processing.export_audio import export_audio
from audio_processing.eq_control import apply_eq
from audio_processing.bass_control import boost_bass
from audio_processing.pitch_control import change_pitch
from components.upload import upload_audio
from components.waveform_display import show_waveform

from models.separator import separate_audio
from audio_processing.instrumental_generator import generate_instrumental


st.title("AI Music Editor")

audio_file = upload_audio()

if audio_file:

    st.audio(audio_file)

    if "instrumental" not in st.session_state:
        st.session_state.instrumental = None

    if "result" not in st.session_state:
        st.session_state.result = None

    if st.button("Separate Vocals"):

        progress = st.progress(0)
        status = st.empty()

        status.text("Starting separation...")
        progress.progress(20)

        st.session_state.result = separate_audio(audio_file)

        progress.progress(70)
        status.text("Generating instrumental...")

        instrumental_path = generate_instrumental(
            st.session_state.result["drums"],
            st.session_state.result["bass"],
            st.session_state.result["other"],
            "instrumental.wav"
        )

        progress.progress(100)
        status.text("Done!")

        st.session_state.instrumental = instrumental_path

    if st.session_state.instrumental:

        st.subheader("Original Audio")
        show_waveform(audio_file)

        st.subheader("Vocals")
        show_waveform(st.session_state.result["vocals"])

        st.subheader("Instrumental")
        show_waveform(st.session_state.instrumental)

        st.subheader("Pitch Control")

        pitch = st.slider(
            "Adjust Pitch (Semitones)",
            -6,
            6,
            0
        )

        if st.button("Apply Pitch"):

            edited_file = change_pitch(
                st.session_state.instrumental,
                "pitch_shifted.wav",
                pitch
            )

            st.audio(edited_file)
            show_waveform(edited_file)

        st.subheader("Bass Control")

        bass_level = st.slider(
            "Bass Boost",
            1.0,
            3.0,
            1.0
        )

        if st.button("Apply Bass Boost"):

            bass_file = boost_bass(
                st.session_state.instrumental,
                "bass_boosted.wav",
                bass_level
            )

            st.audio(bass_file)
            show_waveform(bass_file)

        st.subheader("Equalizer")

        low_gain = st.slider("Low Frequencies (Bass)", 0.5, 2.0, 1.0)
        mid_gain = st.slider("Mid Frequencies", 0.5, 2.0, 1.0)
        high_gain = st.slider("High Frequencies", 0.5, 2.0, 1.0)

        if st.button("Apply EQ"):

            eq_file = apply_eq(
                st.session_state.instrumental,
                "eq_output.wav",
                low_gain,
                mid_gain,
                high_gain
            )

            st.audio(eq_file)
            show_waveform(eq_file)

        st.subheader("Export Audio")

        audio_choice = st.selectbox(
            "Select Audio to Export",
            [
                "Instrumental",
                "Vocals"
            ]
        )

        export_format = st.selectbox(
            "Choose Export Format",
            ["mp3", "wav", "flac"]
        )

        if st.button("Export Audio"):

            if audio_choice == "Instrumental":
                source_file = st.session_state.instrumental

            elif audio_choice == "Vocals":
                source_file = st.session_state.result["vocals"]

            export_file = f"exported_audio.{export_format}"

            exported = export_audio(
                source_file,
                export_file,
                export_format
            )

            with open(exported, "rb") as f:
                st.download_button(
                    label="Download File",
                    data=f,
                    file_name=export_file
                )
            
        st.subheader("Multi-Track Mixer")

        v_gain = st.slider("Vocals Volume", 0.0, 2.0, 1.0)
        d_gain = st.slider("Drums Volume", 0.0, 2.0, 1.0)
        b_gain = st.slider("Bass Volume", 0.0, 2.0, 1.0)
        o_gain = st.slider("Other Instruments Volume", 0.0, 2.0, 1.0)

        if st.button("Generate Custom Mix"):

            mix_file = mix_tracks(
                st.session_state.result["drums"],
                st.session_state.result["bass"],
                st.session_state.result["other"],
                "mixed_track.wav"
            )

            st.audio(mix_file)
            show_waveform(mix_file)