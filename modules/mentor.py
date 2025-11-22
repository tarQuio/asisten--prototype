import os
import google.generativeai as genai
import streamlit as st
from utils import prompts

def configure_ai():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        return False
    genai.configure(api_key=api_key)
    return True

def analyze_content(text, section_type):
    """
    Analyzes the content using Gemini API.
    """
    if not configure_ai():
        return "⚠️ **Error**: API Key belum ditemukan. Masukkan API Key di sidebar."
    
    model = genai.GenerativeModel('gemini-pro')
    
    # Construct prompt
    prompt = prompts.MENTOR_PROMPT_TEMPLATE.format(section_type=section_type, text=text[:10000]) # Limit chars to avoid token limits
    
    try:
        with st.spinner(f"Sedang menganalisis {section_type}..."):
            response = model.generate_content(prompt)
            return response.text
    except Exception as e:
        return f"⚠️ **Error**: Gagal menghubungi AI. Detail: {str(e)}"
