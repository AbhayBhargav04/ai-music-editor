import streamlit.components.v1 as components
import base64


def show_waveform(audio_file):

    with open(audio_file, "rb") as f:
        audio_bytes = f.read()

    b64 = base64.b64encode(audio_bytes).decode()

    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <script src="https://unpkg.com/wavesurfer.js@6.6.4/dist/wavesurfer.min.js"></script>

        <style>
        #waveform {{
            margin-top: 20px;
        }}
        </style>

    </head>

    <body>

    <button onclick="wavesurfer.playPause()">Play / Pause</button>
    <button onclick="wavesurfer.stop()">Stop</button>

    <br><br>

    Zoom:
    <input type="range" min="1" max="200" value="1"
        onchange="wavesurfer.zoom(Number(this.value))">

    <div id="waveform"></div>

    <script>

    const wavesurfer = WaveSurfer.create({{
        container: '#waveform',
        waveColor: 'violet',
        progressColor: 'purple',
        height: 120
    }});

    const audioData = "data:audio/wav;base64,{b64}";

    wavesurfer.load(audioData);

    </script>

    </body>
    </html>
    """

    components.html(html, height=300)