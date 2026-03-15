import streamlit as st


def show_controls():

    st.subheader("Audio Controls")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.button("Play")

    with col2:
        st.button("Pause")

    with col3:
        st.button("Stop")