# AI Summarizer (Modern Web App)

This project is a high-performance, completely free AI Meeting Summarizer. It features a modern, reactive web UI and a FastAPI backend powered by Groq's blazing-fast inference APIs (Whisper for audio, Llama 3 for text).

## Features
- **Modern UI**: A sleek, step-by-step interactive interface built with HTML/CSS/JS.
- **Flawless Exports**: Instantly download summaries and transcripts as perfectly formatted PDFs (no markdown artifacts) or TXT files.
- **100% Free Backend**: Powered entirely by Groq APIs.

## Prerequisites
- Python 3.9+
- A Free Groq API Key

## Setup and Installation

1. **Create a virtual environment (Recommended)**
   ```bash
   python -m venv venv[requirements.txt](requirements.txt)
   source venv/bin/activate
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

Unlike previous versions, this application now runs entirely from a single FastAPI server that also hosts the frontend.

**Start the Server:**
Open a terminal, activate your virtual environment, and run:
```bash
uvicorn backend.main:app --reload --port 8000
```

**Open the App:**
Simply open your web browser and go to:
**http://localhost:8000**

## Usage
1. Open http://localhost:8000.
2. Step 01: Enter your Groq API Key.
3. Step 02: Upload your meeting audio and click Process.
4. Step 03: View the beautifully rendered results and download as PDF or TXT.
