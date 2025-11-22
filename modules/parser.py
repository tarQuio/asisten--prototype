from docx import Document
from docx.shared import Cm

def parse_document(file):
    """
    Parses a .docx file and returns a dictionary containing text and metadata.
    """
    doc = Document(file)
    full_text = []
    paragraphs_data = []

    # Extract Section Properties (Margins)
    sections_info = []
    for section in doc.sections:
        sections_info.append({
            "top_margin": section.top_margin,
            "bottom_margin": section.bottom_margin,
            "left_margin": section.left_margin,
            "right_margin": section.right_margin
        })

    for para in doc.paragraphs:
        full_text.append(para.text)
        paragraphs_data.append({
            "text": para.text,
            "style": para.style.name,
            "alignment": para.alignment,
            "runs": [{"text": run.text, "font": run.font.name, "size": run.font.size} for run in para.runs]
        })
    
    return {
        "doc_object": doc,
        "full_text": "\n".join(full_text),
        "paragraphs": paragraphs_data,
        "sections": sections_info
    }
