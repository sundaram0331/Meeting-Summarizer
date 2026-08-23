import os
from openai import OpenAI
import tempfile

def process_meeting_audio(file_path: str, api_key: str) -> dict:
    """
    Transcribes the audio file and generates a summary with action items.
    """
    if not api_key:
        raise ValueError("OpenAI API key is missing.")

    client = OpenAI(api_key=api_key)
    
    # 1. Transcription (ASR)
    try:
        with open(file_path, "rb") as audio_file:
            transcript_response = client.audio.transcriptions.create(
                model="whisper-1",
                file=audio_file
            )
            transcript = transcript_response.text
    except Exception as e:
        raise Exception(f"Transcription failed: {str(e)}")

    # 2. Summarization and Action Items (LLM)
    prompt = f"""
    Summarize this meeting transcript into key decisions and action items.
    
    Transcript:
    {transcript}
    
    Provide the output in the following format:
    
    ### Summary
    [Paragraph summarizing the meeting]
    
    ### Key Decisions
    - [Decision 1]
    - [Decision 2]
    
    ### Action Items
    - [Action 1]
    - [Action 2]
    """
    
    try:
        completion = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful assistant that summarizes meetings."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.5
        )
        llm_output = completion.choices[0].message.content
    except Exception as e:
        raise Exception(f"Summarization failed: {str(e)}")

    return {
        "transcript": transcript,
        "summary_and_actions": llm_output
    }
