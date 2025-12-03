
import uvicorn
from fastapi import FastAPI, Query
from fastapi.responses import Response
from TTS.api import TTS

app = FastAPI()

# Load TTS model (CPU mode)
model = TTS(model_name="tts_models/en/ljspeech/tacotron2-DDC", progress_bar=False, gpu=False)

@app.get("/api/tts")
def tts_endpoint(text: str = Query(...)):
    wav = model.tts(text)

    import numpy as np
    import scipy.io.wavfile as wavfile
    from io import BytesIO

    buffer = BytesIO()
    wavfile.write(buffer, 22050, np.array(wav))
    audio_bytes = buffer.getvalue()

    return Response(content=audio_bytes, media_type="audio/wav")

@app.get("/")
def root():
    return {"status": "ok", "message": "Coqui TTS server running"}

if __name__ == "__main__":
    uvicorn.run("server:app", host="0.0.0.0", port=8000)
