from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from pydantic import BaseModel
import os
import tempfile
from backend.services import process_meeting_audio

app = FastAPI(title="Meeting Summarizer API")

class SummaryResponse(BaseModel):
    transcript: str
    summary_and_actions: str

@app.post("/api/summarize", response_model=SummaryResponse)
async def summarize_meeting(
    file: UploadFile = File(...), 
    openai_api_key: str = Form(...)
):
    if not file.filename.endswith(('.mp3', '.wav', '.m4a', '.mp4', '.mpeg', '.mpga', '.webm')):
        raise HTTPException(status_code=400, detail="Unsupported file format.")

    # Save the uploaded file temporarily
    try:
        # Create a temp file with the same extension
        suffix = os.path.splitext(file.filename)[1]
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix, dir="backend/uploads") as temp_audio:
            content = await file.read()
            temp_audio.write(content)
            temp_path = temp_audio.name
            
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Could not save file: {e}")

    try:
        # Process the audio file
        result = process_meeting_audio(temp_path, openai_api_key)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        # Clean up the temporary file
        if os.path.exists(temp_path):
            os.remove(temp_path)

@app.get("/health")
def health_check():
    return {"status": "ok"}
