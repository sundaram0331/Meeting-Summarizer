import streamlit as st
import requests
import os
from fpdf import FPDF

st.set_page_config(page_title="AI Meeting Summarizer", page_icon="🎙️", layout="wide")

# Custom CSS for a beautiful, modern UI
st.markdown("""
<style>
    .main-header {
        font-size: 3.5rem;
        font-weight: 800;
        color: #1E3A8A;
        text-align: center;
        margin-bottom: 0px;
        padding-top: 20px;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #4B5563;
        text-align: center;
        margin-bottom: 40px;
    }
    div.stButton > button {
        background-color: #2563EB;
        color: white;
        border-radius: 8px;
        padding: 12px 24px;
        font-weight: 600;
        font-size: 1.1rem;
        border: none;
        width: 100%;
        transition: all 0.3s;
    }
    div.stButton > button:hover {
        background-color: #1D4ED8;
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(37, 99, 235, 0.2);
    }
    .download-btn {
        margin-top: 15px;
    }
    .css-1d391kg {
        background-color: #F8FAFC;
    }
</style>
""", unsafe_allow_html=True)

# Helper function to generate PDF
def create_pdf(text, title="Document"):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    # Add title
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(200, 10, txt=title, ln=1, align='C')
    pdf.ln(10)
    # Add body (encode to handle special chars like quotes/emojis safely in basic FPDF)
    pdf.set_font("Arial", size=12)
    # Replace unicode dashes or bullets with standard ones
    safe_text = text.replace('—', '-').replace('–', '-').replace('•', '-')
    # FPDF handles latin-1 best by default without custom fonts, so encode/decode to clean it
    safe_text = safe_text.encode('latin-1', 'replace').decode('latin-1')
    pdf.multi_cell(0, 7, txt=safe_text)
    return pdf.output(dest='S').encode('latin-1')

st.markdown('<div class="main-header">🎙️ AI Meeting Summarizer</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Upload your meeting recording and let Groq AI instantly generate a transcript and action-oriented summary.</div>', unsafe_allow_html=True)

API_URL = "http://localhost:8000/api/summarize"

# Sidebar Configuration
with st.sidebar:
    st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/4/4d/Groq_logo.svg/1024px-Groq_logo.svg.png", width=100)
    st.markdown("### ⚙️ Configuration")
    api_key = st.text_input("Groq API Key (Free)", type="password", help="Get this from console.groq.com/keys")
    
    if not api_key:
        st.warning("⚠️ API Key is required to proceed.")
        st.markdown("[Get a free key here](https://console.groq.com/keys)")
    
    st.markdown("---")
    st.markdown("### 💡 Tips")
    st.info("- Supports MP3, WAV, M4A\n- Fast inference via Groq\n- Powered by Llama 3 & Whisper")

# Main Content Area
col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    st.markdown("#### 1. Upload Meeting Audio")
    uploaded_file = st.file_uploader("", type=['mp3', 'wav', 'm4a'], label_visibility="collapsed")
    
    if uploaded_file is not None:
        st.audio(uploaded_file, format=f'audio/{uploaded_file.name.split(".")[-1]}')
        st.markdown("<br>", unsafe_allow_html=True)
        
        if api_key:
            if st.button("✨ Generate AI Summary & Transcript ✨"):
                with st.spinner("🚀 Analyzing audio using Groq Whisper and Llama 3..."):
                    try:
                        files = {"file": (uploaded_file.name, uploaded_file, "audio/mpeg")}
                        data = {"api_key": api_key}
                        
                        response = requests.post(API_URL, files=files, data=data)
                        
                        if response.status_code == 200:
                            st.session_state['result'] = response.json()
                            st.success("✅ Analysis Complete!")
                        else:
                            st.error(f"Error: {response.status_code} - {response.text}")
                    except Exception as e:
                        st.error(f"Connection Error: {e}. Is the FastAPI backend running?")

# Display Results if they exist in session state
if 'result' in st.session_state:
    st.markdown("---")
    result = st.session_state['result']
    summary_text = result.get("summary_and_actions", "")
    transcript_text = result.get("transcript", "")
    
    st.markdown("### 📊 Meeting Insights")
    
    tab1, tab2 = st.tabs(["📑 Summary & Action Items", "📝 Full Transcript"])
    
    with tab1:
        st.markdown(summary_text)
        st.markdown("---")
        st.markdown("#### 📥 Download Summary")
        
        dl_col1, dl_col2, _ = st.columns([1, 1, 3])
        with dl_col1:
            st.download_button("Download as .TXT", data=summary_text, file_name="meeting_summary.txt", mime="text/plain")
        with dl_col2:
            pdf_bytes = create_pdf(summary_text, "Meeting Summary & Action Items")
            st.download_button("Download as .PDF", data=pdf_bytes, file_name="meeting_summary.pdf", mime="application/pdf")
            
    with tab2:
        st.text_area("Original Transcript", transcript_text, height=400, label_visibility="collapsed")
        st.markdown("---")
        st.markdown("#### 📥 Download Transcript")
        
        dl_col1, dl_col2, _ = st.columns([1, 1, 3])
        with dl_col1:
            st.download_button("Download as .TXT", data=transcript_text, file_name="meeting_transcript.txt", mime="text/plain")
        with dl_col2:
            pdf_bytes_trans = create_pdf(transcript_text, "Meeting Transcript")
            st.download_button("Download as .PDF", data=pdf_bytes_trans, file_name="meeting_transcript.pdf", mime="application/pdf")
