# ⚡ AI Schematic Analyzer

An AI-powered tool that reviews electrical control panel schematics and documentation PDFs and flags potential safety issues, NEC/NFPA code violations, missing components, and design inconsistencies.

## Why I built it
During my internship at South Coast Controls, I did QC inspection and testing on industrial control panels. Checking schematics against code requirements is slow and manual, so I built this tool to give engineers a fast first-pass review before human inspection.

## How it works
1. Upload a schematic or panel documentation PDF.
2. Text is extracted from every page using **PyMuPDF**.
3. The content is sent to **GPT-OSS 120B** (via Groq)with a prompt tuned for control-panel and NEC/NFPA review.
4. The app returns a structured report covering:
   - Potential safety issues
   - Possible code violations (NEC/NFPA)
   - Missing components or documentation
   - Design inconsistencies

## Tech stack
Python · Streamlit · PyMuPDF · Groq API (Llama 3.3 70B)

## Run it locally
```bash
git clone https://github.com/duaqamar/ai-schematic-analyzer.git
cd ai-schematic-analyzer
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
export GROQ_API_KEY="your_key_here"
streamlit run app.py
```

## Limitations & next steps
- Works on text-based PDFs; scanned/image-only schematics aren't supported yet (OCR
- Large PDFs are truncated to fit the free API tier; next step is chunking long documents.
- Switched from Llama 3.3 70B after Groq retired it (Aug 2026).
- Prompt refined after testing on a real UL 508A drawing set to reduce wrong code citations and false positives.