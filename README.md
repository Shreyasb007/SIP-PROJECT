# TS3321 — Clip Playback and Spectrogram Viewing

## What this subtask delivers
- A simple browser-based viewer built with Python and Streamlit.
- Plays a synthetic demonstration clip or a permitted WAV sample.
- Displays the clip identifier, duration and sample rate.
- Generates and displays the audio spectrogram.
- Does not rebuild or run the classifier.
- Does not display recording file paths or confidential recording locations.

## Run the prototype
Python 3.9 or newer is recommended.

1. Install dependencies:
   `pip install -r requirements.txt`
2. Start the application:
   `streamlit run app.py`
3. Open the local URL printed in the terminal (normally http://localhost:8501).

## Use an approved sample
Select **Upload approved WAV** in the sidebar, upload only a WAV file approved by the CWS Research team, and enter its supplied clip identifier.

## Data and permission note
The included synthetic audio is only for demonstrating playback and spectrogram display. It is not research data. Do not use unapproved recordings. Confirm permitted sample inputs and any data-handling requirements with the CWS Research team before using real audio.

## Scope boundary
This package is specifically for subtask **proj/TS3321: Add clip playback and spectrogram viewing**. It does not implement label confirmation/correction or review-record saving, because those are separate subtasks.
