import io
import numpy as np
import streamlit as st
import matplotlib.pyplot as plt
from scipy.io import wavfile
from scipy.signal import spectrogram

st.set_page_config(page_title="Clip Playback and Spectrogram", page_icon="🎧", layout="wide")
st.title("Clip Playback and Spectrogram Viewer")
st.caption("Subtask TS3321 — Add clip playback and spectrogram viewing")

st.warning(
    "The built-in clip is synthetic demonstration audio only. Use an uploaded recording "
    "only if the CWS Research team has explicitly approved it for this task."
)

def make_demo():
    sr = 22050
    t = np.arange(int(sr * 4.0)) / sr
    x = np.zeros_like(t)
    a = t < 1.3
    x[a] = 0.35 * np.sin(2 * np.pi * 440 * t[a])
    b = (t >= 1.3) & (t < 2.6)
    x[b] = 0.30 * np.sin(2 * np.pi * 660 * t[b])
    c = t >= 2.6
    x[c] = 0.25 * np.sin(2 * np.pi * 330 * t[c])
    out = io.BytesIO()
    wavfile.write(out, sr, (x * 32767).astype(np.int16))
    return out.getvalue(), sr, x

def load_wav(file):
    file.seek(0)
    sr, raw = wavfile.read(file)
    if raw.size == 0:
        raise ValueError("The WAV file is empty.")
    if raw.ndim == 2:
        raw = raw.astype(np.float32).mean(axis=1)
    if np.issubdtype(raw.dtype, np.integer):
        info = np.iinfo(raw.dtype)
        audio = raw.astype(np.float32) / max(abs(info.min), info.max)
    else:
        audio = raw.astype(np.float32)
        peak = np.max(np.abs(audio))
        if peak > 1:
            audio /= peak
    return sr, audio

with st.sidebar:
    st.header("Clip selection")
    mode = st.radio("Source", ["Synthetic demo clip", "Upload approved WAV"])
    if mode == "Upload approved WAV":
        uploaded = st.file_uploader("Select permitted WAV file", type=["wav"])
        clip_id = st.text_input("Clip identifier", "APPROVED_SAMPLE_001")
    else:
        uploaded = None
        clip_id = "SYNTHETIC_DEMO_001"

try:
    if mode == "Synthetic demo clip":
        audio_bytes, sr, audio = make_demo()
        st.info("Synthetic demo loaded. This is not CWS research data.")
    elif uploaded is not None:
        sr, audio = load_wav(uploaded)
        uploaded.seek(0)
        audio_bytes = uploaded.read()
        st.success("Audio loaded. Ensure this sample is approved for use.")
    else:
        st.info("Upload a permitted WAV file from the sidebar.")
        st.stop()

    st.subheader(f"Clip ID: {clip_id}")
    st.audio(audio_bytes, format="audio/wav")
    st.write(f"**Duration:** {len(audio) / sr:.2f} seconds")
    st.write(f"**Sample rate:** {sr:,} Hz")

    st.subheader("Spectrogram")
    n = min(1024, len(audio))
    f, times, power = spectrogram(
        audio, fs=sr, nperseg=n, noverlap=min(768, n - 1)
    )
    fig, ax = plt.subplots(figsize=(10, 4))
    plot = ax.pcolormesh(
        times, f, 10 * np.log10(power + 1e-12),
        shading="auto", cmap="magma"
    )
    ax.set_xlabel("Time (seconds)")
    ax.set_ylabel("Frequency (Hz)")
    ax.set_title("Audio Spectrogram")
    fig.colorbar(plot, ax=ax, label="Power (dB)")
    st.pyplot(fig)
    plt.close(fig)

    st.caption(
        "This subtask viewer only plays the clip and displays its spectrogram. "
        "It does not display source file paths or confidential recording locations."
    )
except Exception as e:
    st.error(f"Could not process this WAV file: {e}")
    st.info("Please check that the file is a valid WAV and ask the team for the approved format.")
