import PyPDF2
import pdfplumber
from docx import Document

def extract_text_from_pdf(file):
    """PDF nundi text extract chestundi"""
    text = ""
    try:
        # First pdfplumber try cheyyi - better results
        with pdfplumber.open(file) as pdf:
            for page in pdf.pages:
                extracted = page.extract_text()
                if extracted:
                    text += extracted + "\n"
    except:
        # pdfplumber fail ayithe PyPDF2 try cheyyi
        try:
            reader = PyPDF2.PdfReader(file)
            for page in reader.pages:
                extracted = page.extract_text()
                if extracted:
                    text += extracted + "\n"
        except:
            return ""
    return text.strip()

def extract_text_from_docx(file):
    """DOCX nundi text extract chestundi"""
    text = ""
    try:
        doc = Document(file)
        for paragraph in doc.paragraphs:
            if paragraph.text.strip():
                text += paragraph.text + "\n"
    except:
        return ""
    return text.strip()

def validate_file(file):
    """File valid ga undaa ledhaa check chestundi"""
    if file is None:
        return False, "Please upload a file!"

    allowed_types = ["pdf", "docx"]
    file_extension = file.name.split(".")[-1].lower()

    if file_extension not in allowed_types:
        return False, "Only PDF or DOCX files allowed!"

    if file.size == 0:
        return False, "Please upload an empty file!"

    return True, "Valid file!"