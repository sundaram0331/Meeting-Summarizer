import streamlit as st
import requests
import os

st.set_page_config(page_title="Meeting Summarizer", layout="wide")

st.title("🎙️ Meeting Summarizer (Free Version)")
st.write("Upload your meeting audio and get a full transcript along with action-oriented summaries using Groq's lightning-fast AI.")

# Configuration
API_URL = "http://localhost:8000/api/summarize"

# Sidebar for API Key
st.sidebar.header("Configuration")
api_key = st.sidebar.text_input("Groq API Key (It's Free!)", type="password")

if not api_key:
    st.sidebar.warning("Please enter your free Groq API key to continue.")
    st.sidebar.markdown("[Get your free Groq API key here](https://console.groq.com/keys)")

st.markdown("### Upload Audio")
uploaded_file = st.file_uploader("Choose an audio file...", type=['mp3', 'wav', 'm4a', 'mp4', 'mpeg', 'webm'])

if uploaded_file is not None and api_key:
    st.audio(uploaded_file, format=f'audio/{uploaded_file.name.split(".")[-1]}')
    
    if st.button("Generate Summary"):
        with st.spinner("Processing... This is powered by Groq, so it should be very fast!"):
            try:
                # Prepare the files and data for the POST request
                files = {"file": (uploaded_file.name, uploaded_file, "audio/mpeg")}
                data = {"api_key": api_key}
                
                response = requests.post(API_URL, files=files, data=data)
                
                if response.status_code == 200:
                    result = response.json()
                    
                    st.success("Processing Complete!")
                    
                    tab1, tab2 = st.tabs(["Summary & Action Items", "Full Transcript"])
                    
                    with tab1:
                        st.markdown(result.get("summary_and_actions", "No summary generated."))
                        
                    with tab2:
                        with st.expander("Show Transcript", expanded=True):
                            st.text_area("Transcript", result.get("transcript", "No transcript generated."), height=400)
                else:
                    st.error(f"Error: {response.status_code} - {response.text}")
                    
            except requests.exceptions.ConnectionError:
                st.error("Failed to connect to the backend. Is the FastAPI server running on port 8000?")
            except Exception as e:
                st.error(f"An unexpected error occurred: {e}")
