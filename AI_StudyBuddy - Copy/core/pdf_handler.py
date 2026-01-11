# core/pdf_handler.py
"""
PDF processing module for StudyBuddy.
Extracts raw text from uploaded PDF files for summarization or analysis.
"""

import pdfplumber
import io


def extract_text_from_pdf(uploaded_file) -> str:
    """
    Extract text content from a PDF file uploaded by the user.

    Args:
        uploaded_file: File-like object from Streamlit's file uploader.

    Returns:
        str: Combined text from all pages, stripped of leading/trailing spaces.
    """
    combined_text = ""

    try:
        with pdfplumber.open(io.BytesIO(uploaded_file.read())) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    combined_text += page_text
    except Exception as e:
        # Return error message string for debug if needed
        return f"❌ Error extracting PDF text: {e}"

    return combined_text.strip()
