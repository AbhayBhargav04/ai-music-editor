import streamlit as st


def upload_audio():

    uploaded_file = st.file_uploader(
        "Upload a music file",
        type=["mp3", "wav"]
    )

    if uploaded_file:
        with open(uploaded_file.name, "wb") as f:
            f.write(uploaded_file.getbuffer())

        return uploaded_file.name

    return None