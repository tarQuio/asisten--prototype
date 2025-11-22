import os
import google.generativeai as genai
from utils import prompts

def load_guidelines():
    try:
        with open("data/guidelines.txt", "r", encoding="utf-8") as f:
            return f.read()
    except:
        return "Pedoman tidak ditemukan."

def get_chat_response(query, doc_context=""):
    """
    RAG-based chat response.
    """
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        return "⚠️ API Key belum diatur."
    
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-pro')
    
    guidelines = load_guidelines()
    
    # Construct Context
    full_context = f"""
    {prompts.COPILOT_PROMPT}
    
    KNOWLEDGE BASE (Pedoman Skripsi):
    {guidelines}
    
    KONTEKS DOKUMEN MAHASISWA:
    {doc_context[:5000]} 
    
    PERTANYAAN MAHASISWA:
    {query}
    """
    
    try:
        response = model.generate_content(full_context)
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"
