import fitz # PyMuPDF

def extract_text_from_pdf(pdf_path):
    text = ""
    doc = fitz.open(pdf_path)

    for page_num, page in enumerate(doc):
        page_text = page.get_text()
        text += f"\n-- Page {page_num + 1} ---\n"
        text += page_text

    doc.close()
    return text
