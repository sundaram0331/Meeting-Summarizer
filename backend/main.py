from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import os
import tempfile
from backend.services import process_meeting_audio

app = FastAPI(title="Meeting Summarizer API")

# Serve static files from the frontend directory
app.mount("/static", StaticFiles(directory="frontend"), name="static")

class SummaryResponse(BaseModel):
    transcript: str
    summary_and_actions: str

@app.get("/")
async def read_index():
    return FileResponse("frontend/index.html")

@app.post("/api/summarize", response_model=SummaryResponse)
async def summarize_meeting(
    file: UploadFile = File(...), 
    api_key: str = Form(...)
):
    if not file.filename.endswith(('.mp3', '.wav', '.m4a', '.mp4', '.mpeg', '.mpga', '.webm')):
        raise HTTPException(status_code=400, detail="Unsupported file format.")

    try:
        suffix = os.path.splitext(file.filename)[1]
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix, dir="backend/uploads") as temp_audio:
            content = await file.read()
            temp_audio.write(content)
            temp_path = temp_audio.name
            
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Could not save file: {e}")

    try:
        result = process_meeting_audio(temp_path, api_key)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)

