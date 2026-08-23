import os
from groq import Groq
import tempfile

def process_meeting_audio(file_path: str, api_key: str) -> dict:
    """
    Transcribes the audio file and generates a summary with action items using Groq.
    """
    if not api_key:
        raise ValueError("Groq API key is missing.")

    # Initialize the Groq client
    client = Groq(api_key=api_key)
    
    # 1. Transcription (ASR) using Whisper-large-v3 on Groq
    try:
        with open(file_path, "rb") as audio_file:
            transcript_response = client.audio.transcriptions.create(
                file=(os.path.basename(file_path), audio_file.read()),
                model="whisper-large-v3",
            )
            transcript = transcript_response.text
    except Exception as e:
        raise Exception(f"Transcription failed: {str(e)}")

    # 2. Summarization and Action Items (LLM) using Llama 3 on Groq
    prompt = f"""
    Please analyze this meeting transcript and create a highly structured, professional document.
    Use Markdown formatting extensively: use H2 (##) for main sections, **bold** for key terms or names, and bullet points for lists.

    Transcript:
    {transcript}

    Required Structure:
    
    ## Executive Summary
    [A comprehensive paragraph summarizing the meeting core topics]

    ## Key Decisions
    - **[Decision Topic]**: [Detailed explanation of what was decided]
    - **[Decision Topic]**: [Detailed explanation of what was decided]

    ## Action Items
    - **[Person's Name]**: [Specific task they need to complete]
    - **[Person's Name]**: [Specific task they need to complete]
    """
    
    try:
        completion = client.chat.completions.create(
            model="openai/gpt-oss-20b", # Free and very powerful model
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
