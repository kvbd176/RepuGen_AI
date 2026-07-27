import re
import fitz


def clean_text(text):
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def extract_pdf_text(pdf_path):
    document = fitz.open(pdf_path)

    pages = []

    for page_number, page in enumerate(document, start=1):
        text = clean_text(page.get_text("text"))

        if text:
            pages.append({
                "page": page_number,
                "text": text
            })

    document.close()

    return pages