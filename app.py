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
    text = " ".join(text.split())   # collapse extra spaces/newlines
    text = text[:12000]             # stay under free-tier token limit
    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": "You are a controls engineer reviewing an industrial control panel "
                "(UL 508A, NEC Article 409). Only cite code sections you are confident apply. "
                "'Class 1 control circuit' refers to NEC Article 725 wiring, not hazardous locations. "
                "Do not sign as a PE. The input is text extracted from a PDF; drawings are not visible, "
                "so do not report missing diagrams. Be concise: list at most 5 items per section.Always check for: "
                "SCCR marking, disconnecting means, grounding/bonding, and nameplate data. Do not cite GFCI (210.8) "
                "for control panels. Wire color codes like BU/WH are not undefined symbols. "
                "Cite UL 508A by topic only, not clause numbers."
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
        model="openai/gpt-oss-120b",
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
        st.caption("⚠️ AI-generated first-pass review. Code citations must be verified by a qualified engineer.")