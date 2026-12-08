# Coqui Speech API

A small Python/FastAPI endpoint that turns supplied text into WAV audio with a locally loaded Coqui TTS model. This is text-to-speech, not a local language model.

## What the source contains

`server.py` loads `tts_models/en/ljspeech/tacotron2-DDC` in CPU mode. `GET /` returns a basic status message. `GET /api/tts?text=...` synthesizes speech and responds with `audio/wav`; the code writes output at 22,050 Hz. Docker and Python dependency files are included.

## Try it locally

Install the dependencies listed in `requirements.txt` in a compatible Python environment. Run `python server.py`; the source binds to port 8000. Then request `http://localhost:8000/api/tts?text=Hello`. Model files may be downloaded by Coqui on first use. Confirm the model and dependency licenses before redistribution or public deployment.

## Status and limits

The endpoint and configuration were inspected, but runtime, voice quality, latency, concurrency, deployment, and resource requirements were not independently measured. The source currently exposes text through a GET query string, which can be recorded in URLs and logs; review that behavior before sending sensitive text. The former repository name was `wishplay-coqui-server`.
