# Meeting Summarizer

This project is an AI-powered Meeting Summarizer. It takes meeting audio files, transcribes them using OpenAI's Whisper model (ASR API), and generates action-oriented summaries including key decisions and action items using OpenAI's LLM (`gpt-4o-mini`).

## Features
- **Audio Transcription**: Highly accurate speech-to-text using OpenAI Whisper.
- **AI Summarization**: Extracts key decisions and action items from the meeting transcript.
- **Frontend App**: Streamlit web interface for easy audio upload and viewing the summary.
- **Backend API**: FastAPI backend to process the audio and handle interactions with OpenAI APIs.

## Prerequisites
- Python 3.9+
- OpenAI API Key

## Setup and Installation

1. **Clone the repository (if applicable)**
   ```bash
   git clone <your-repo-link>
   cd untitled2
   ```

2. **Create a virtual environment (Recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

This application requires both the FastAPI backend and the Streamlit frontend to be running simultaneously.

### 1. Start the Backend (FastAPI)
Open a terminal, activate your virtual environment, and run:
```bash
uvicorn backend.main:app --reload --port 8000
```
The backend API will be available at `http://localhost:8000`.

### 2. Start the Frontend (Streamlit)
Open a **new** terminal, activate your virtual environment, and run:
```bash
streamlit run frontend/app.py
```
This will automatically open the frontend interface in your default web browser (usually at `http://localhost:8501`).

## Usage

1. Open the Streamlit frontend in your browser.
2. Enter your OpenAI API Key in the sidebar.
3. Upload an audio file (mp3, wav, m4a, etc.).
4. Click "Generate Summary".
5. Wait for the processing to complete and view the summary, action items, and the full transcript in the respective tabs.

## Project Structure
- `backend/`: FastAPI application and logic for interacting with OpenAI.
- `frontend/`: Streamlit web application.
- `requirements.txt`: Python dependencies.

## Note for Evaluators
- Make sure to provide a valid OpenAI API key in the UI for the application to function.
- The `gpt-4o-mini` model is used for fast and cost-effective summarization.
