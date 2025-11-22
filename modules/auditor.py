import re
from docx.shared import Cm

def check_margins(doc_data):
    sections = doc_data.get("sections", [])
    results = []
    
    # Tolerance in EMUs (approx 0.1 cm)
    TOLERANCE = 36000
    TARGET_4CM = 1440000 # 4 cm in EMUs
    TARGET_3CM = 1080000 # 3 cm in EMUs

    for i, section in enumerate(sections):
        issues = []
        # Check Top (4cm)
        if not (TARGET_4CM - TOLERANCE <= section["top_margin"] <= TARGET_4CM + TOLERANCE):
            issues.append(f"Margin Atas tidak 4cm (Terdeteksi: {section['top_margin']/360000:.2f} cm)")
        
        # Check Left (4cm)
        if not (TARGET_4CM - TOLERANCE <= section["left_margin"] <= TARGET_4CM + TOLERANCE):
            issues.append(f"Margin Kiri tidak 4cm (Terdeteksi: {section['left_margin']/360000:.2f} cm)")

        # Check Bottom (3cm)
        if not (TARGET_3CM - TOLERANCE <= section["bottom_margin"] <= TARGET_3CM + TOLERANCE):
            issues.append(f"Margin Bawah tidak 3cm (Terdeteksi: {section['bottom_margin']/360000:.2f} cm)")

        # Check Right (3cm)
        if not (TARGET_3CM - TOLERANCE <= section["right_margin"] <= TARGET_3CM + TOLERANCE):
            issues.append(f"Margin Kanan tidak 3cm (Terdeteksi: {section['right_margin']/360000:.2f} cm)")

        if issues:
            results.append(f"Bagian {i+1}: " + ", ".join(issues))
    
    if not results:
        return {"status": "Pass", "message": "Semua margin sesuai (4-4-3-3)."}
    else:
        return {"status": "Fail", "message": "Masalah Margin: " + "; ".join(results)}

def check_fonts(doc_data):
    paragraphs = doc_data.get("paragraphs", [])
    invalid_fonts = set()
    
    for para in paragraphs:
        for run in para["runs"]:
            # If font is explicitly set and not Times New Roman
            if run["font"] and "Times New Roman" not in run["font"]:
                invalid_fonts.add(run["font"])
            # Note: If run["font"] is None, it inherits from style. 
            # We skip complex style inheritance checks for this MVP.

    if not invalid_fonts:
        return {"status": "Pass", "message": "Font utama terdeteksi Times New Roman."}
    else:
        return {"status": "Warning", "message": f"Terdeteksi font selain Times New Roman: {', '.join(invalid_fonts)}"}

def check_citations(doc_data):
    text = doc_data.get("full_text", "")
    # Basic APA 7 pattern: (Author, Year) or Author (Year)
    # This is a simplified check to see if citations exist at all
    citation_pattern = r"\([A-Za-z\s\.]+, \d{4}\)|[A-Za-z\s\.]+ \(\d{4}\)"
    matches = re.findall(citation_pattern, text)
    
    if len(matches) > 0:
        return {"status": "Pass", "message": f"Ditemukan {len(matches)} pola sitasi yang mirip APA Style."}
    else:
        return {"status": "Warning", "message": "Tidak ditemukan pola sitasi (Author, Year) atau Author (Year). Pastikan menggunakan format APA."}

def run_audit(doc_data):
    """
    Runs all auditor checks.
    """
    results = {
        "margins": check_margins(doc_data),
        "fonts": check_fonts(doc_data),
        "citations": check_citations(doc_data)
    }
    return results
