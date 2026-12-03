from groq import Groq
import fitz  # pymupdf
import streamlit as st
import os

# Initialize Groq
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

def extract_text_from_pdf(pdf_file):
    """Extract all text from an uploaded PDF schematic"""
    doc = fitz.open(stream=pdf_file.read(), filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text()
    return text

def analyze_schematic(text):
    """Send schematic text to Groq and get potential issues"""
    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": "You are an expert electrical engineer specializing in control panels and NEC/NFPA codes."
            },
            {
                "role": "user",
                "content": f"""Analyze this electrical schematic/documentation and identify:
1. Potential safety issues
2. Possible code violations (NEC/NFPA)
3. Missing components or documentation
4. Inconsistencies in the design

Schematic content:
{text}

Provide a clear structured report of findings."""
            }
        ],
        model="llama-3.3-70b-versatile",
    )
    return chat_completion.choices[0].message.content

# --- Streamlit UI ---
st.title("⚡ AI Schematic Analyzer")
st.write("Upload a control panel schematic or documentation PDF to analyze for potential issues.")

uploaded_file = st.file_uploader("Upload PDF", type="pdf")

if uploaded_file is not None:
    with st.spinner("Reading schematic..."):
        text = extract_text_from_pdf(uploaded_file)
    
    st.success(f"✅ PDF read successfully — {len(text)} characters extracted")
    
    if st.button("🔍 Analyze for Issues"):
        with st.spinner("AI is analyzing your schematic..."):
            result = analyze_schematic(text)
        
        st.subheader("📋 Analysis Report")
        st.write(result)