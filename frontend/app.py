import streamlit as st
import requests
import os
from fpdf import FPDF

st.set_page_config(page_title="AI Meeting Summarizer", page_icon="🎙️", layout="centered")

st.markdown("""
<style>
    .step-header { font-size: 1.5rem; font-weight: 600; color: #1E3A8A; margin-top: 30px; margin-bottom: 10px; border-bottom: 2px solid #E5E7EB; padding-bottom: 5px;}
    .main-title { font-size: 2.8rem; font-weight: 800; color: #111827; text-align: center; margin-top: 20px;}
    .sub-title { font-size: 1.2rem; color: #6B7280; text-align: center; margin-bottom: 30px; }
    div.stButton > button { width: 100%; border-radius: 6px; font-weight: bold; }
</style>
""", unsafe_allow_html=True)

# Helper function to generate PDF properly with fpdf2
def create_pdf(text, title="Document"):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(200, 10, txt=title, ln=1, align='C')
    pdf.ln(10)
    pdf.set_font("Arial", size=12)
    # clean up dashes and newlines for PDF compatibility
    safe_text = text.replace('—', '-').replace('–', '-').replace('•', '-')
    safe_text = safe_text.encode('latin-1', 'replace').decode('latin-1')
    pdf.multi_cell(0, 7, txt=safe_text)
    
    # fpdf2 output() returns a bytearray directly, just cast to bytes
    return bytes(pdf.output())

st.markdown('<div class="main-title">🎙️ AI Meeting Summarizer</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Transcribe and summarize your meetings effortlessly</div>', unsafe_allow_html=True)

API_URL = "http://localhost:8000/api/summarize"

# Step 1
st.markdown('<div class="step-header">Step 1: Enter API Key</div>', unsafe_allow_html=True)
api_key = st.text_input("Enter your free Groq API Key to begin:", type="password")

if not api_key:
    st.info("👆 Please enter your API key to unlock the file uploader.")

if api_key:
    st.success("✅ API Key accepted! You can now proceed to Step 2.")
    
    # Step 2
    st.markdown('<div class="step-header">Step 2: Upload Meeting Audio</div>', unsafe_allow_html=True)
    uploaded_file = st.file_uploader("Upload an MP3 or WAV file", type=['mp3', 'wav', 'm4a'])
    
    if uploaded_file:
        st.audio(uploaded_file)
        
        if st.button("🚀 Generate Summary & Transcript", type="primary"):
            with st.spinner("Analyzing audio with Groq AI..."):
                try:
                    files = {"file": (uploaded_file.name, uploaded_file, "audio/mpeg")}
                    data = {"api_key": api_key}
                    
                    response = requests.post(API_URL, files=files, data=data)
                    
                    if response.status_code == 200:
                        st.session_state['result'] = response.json()
                    else:
                        st.error(f"Error: {response.status_code} - {response.text}")
                except Exception as e:
                    st.error(f"Connection Error: {e}")

# Step 3: Results and Downloads
if 'result' in st.session_state:
    st.markdown('<div class="step-header">Step 3: Results & Downloads</div>', unsafe_allow_html=True)
    
    result = st.session_state['result']
    summary_text = result.get("summary_and_actions", "")
    transcript_text = result.get("transcript", "")
    
    tab1, tab2 = st.tabs(["📑 Summary & Action Items", "📝 Full Transcript"])
    
    with tab1:
        st.markdown(summary_text)
        st.markdown("---")
        st.markdown("**Download Summary**")
        col1, col2 = st.columns(2)
        with col1:
            st.download_button("📥 Download as TXT", data=summary_text, file_name="summary.txt", mime="text/plain", use_container_width=True)
        with col2:
            st.download_button("📥 Download as PDF", data=create_pdf(summary_text, "Meeting Summary"), file_name="summary.pdf", mime="application/pdf", use_container_width=True)
            
    with tab2:
        st.text_area("Transcript", transcript_text, height=300)
        st.markdown("---")
        st.markdown("**Download Transcript**")
        col1, col2 = st.columns(2)
        with col1:
            st.download_button("📥 Download as TXT", data=transcript_text, file_name="transcript.txt", mime="text/plain", use_container_width=True)
        with col2:
            st.download_button("📥 Download as PDF", data=create_pdf(transcript_text, "Meeting Transcript"), file_name="transcript.pdf", mime="application/pdf", use_container_width=True)
