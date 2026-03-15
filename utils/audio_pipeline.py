st.subheader("Multi-Track Mixer")

v_gain = st.slider("Vocals Volume", 0.0, 2.0, 1.0)
d_gain = st.slider("Drums Volume", 0.0, 2.0, 1.0)
b_gain = st.slider("Bass Volume", 0.0, 2.0, 1.0)
o_gain = st.slider("Other Instruments Volume", 0.0, 2.0, 1.0)

if st.button("Generate Custom Mix"):

    mix_file = mix_tracks(
        st.session_state.result["vocals"],
        st.session_state.result["drums"],
        st.session_state.result["bass"],
        st.session_state.result["other"],
        v_gain,
        d_gain,
        b_gain,
        o_gain,
        "custom_mix.wav"
    )

    st.audio(mix_file)
    show_waveform(mix_file)