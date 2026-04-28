from pypdf import PdfReader
from io import BytesIO

def extract_text_from_pdf(files_bytes: bytes) -> str:
    try:
        reader = PdfReader(BytesIO(files_bytes))
        text = ""

        for page in reader.pages:
            extracted = page.extract_text()

            if extracted:
                text += extracted + "\n"
        
        return text
    except Exception as e:
        raise ValueError(f"Error reading PDF: {str(e)}")