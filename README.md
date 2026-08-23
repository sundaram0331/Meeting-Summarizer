# Meeting Summarizer (Free & Fast)

This project is an AI-powered Meeting Summarizer built using **completely free APIs**. It takes meeting audio files, transcribes them using the Whisper model (ASR API), and generates action-oriented summaries including key decisions and action items using the Llama 3 LLM.

It utilizes the **Groq API** to provide blazing-fast, completely free inference for both speech-to-text (Whisper) and summarization (Llama 3).

## Features
- **Audio Transcription**: Highly accurate speech-to-text using Whisper (Large V3).
- **AI Summarization**: Extracts key decisions and action items using Llama-3-70b.
- **Frontend App**: Streamlit web interface for easy audio upload and viewing the summary.
- **Backend API**: FastAPI backend to process the audio and handle interactions with APIs.
- **100% Free**: Powered by Groq, requiring no credit cards.

## Prerequisites
- Python 3.9+
- A Free Groq API Key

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

1. Go to [console.groq.com/keys](https://console.groq.com/keys) to get a free API key (you only need to sign in with Google, no credit card required).
2. Open the Streamlit frontend in your browser.
3. Enter your Groq API Key in the sidebar.
4. Upload an audio file (mp3, wav, m4a, etc.).
5. Click "Generate Summary".
6. Wait for the processing to complete and view the summary, action items, and the full transcript in the respective tabs.

## Project Structure
- `backend/`: FastAPI application and logic for interacting with AI APIs.
- `frontend/`: Streamlit web application.
- `requirements.txt`: Python dependencies.
