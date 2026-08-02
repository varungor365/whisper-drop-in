from __future__ import annotations

import argparse
import os
import tempfile

import uvicorn
from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.responses import JSONResponse
from faster_whisper import WhisperModel

app = FastAPI(title="Whisper Drop-in API", version="1.0.0")

# Global model instance
model = None

@app.on_event("startup")
async def load_model():
    global model
    # Use base model by default, allows environment override
    model_size = os.environ.get("WHISPER_MODEL_SIZE", "base")
    print(f"Loading Whisper model '{model_size}'...")
    try:
        model = WhisperModel(model_size, device="cpu", compute_type="int8")
        print("Model loaded successfully.")
    except Exception as e:  # noqa: BLE001
        print(f"Failed to load model: {e}")

@app.post("/v1/audio/transcriptions")
async def create_transcription(
    file: UploadFile = File(...),  # noqa: B008
    model_name: str = Form(default="whisper-1", alias="model"),
    language: str | None = Form(None),
    prompt: str | None = Form(None),
    response_format: str | None = Form("json"),
    temperature: float | None = Form(0.0)
):
    """
    OpenAI compatible endpoint for audio transcriptions.
    """
    if not model:
        raise HTTPException(status_code=503, detail="Model is not loaded yet")
        
    if not file.filename:
        raise HTTPException(status_code=400, detail="No file uploaded")
        
    # Save uploaded file to temp file
    temp_dir = tempfile.gettempdir()
    temp_path = os.path.join(temp_dir, f"whisper_drop_in_{file.filename}")
    
    try:
        with open(temp_path, "wb") as buffer:  # noqa: ASYNC230
            buffer.write(await file.read())
            
        # Transcribe
        segments, _info = model.transcribe(
            temp_path,
            language=language,
            initial_prompt=prompt,
            temperature=temperature
        )
        
        text = "".join(segment.text for segment in segments)
        
        if response_format == "text":
            return text
            
        return JSONResponse(content={"text": text.strip()})
        
    except Exception as e:  # noqa: BLE001
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)

def start():
    parser = argparse.ArgumentParser(description="Start Whisper Drop-in Server")
    parser.add_argument("--host", default="127.0.0.1", help="Host IP")
    parser.add_argument("--port", type=int, default=8000, help="Port")
    parser.add_argument("--model", default="base", help="Whisper model size (tiny, base, small, medium, large-v3)")
    args = parser.parse_args()
    
    os.environ["WHISPER_MODEL_SIZE"] = args.model
    uvicorn.run("whisper_drop_in.main:app", host=args.host, port=args.port, reload=False)

if __name__ == "__main__":
    start()
