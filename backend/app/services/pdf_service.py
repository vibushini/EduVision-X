import fitz
import pytesseract

from PIL import Image

# Tell pytesseract where Tesseract is installed
pytesseract.pytesseract.tesseract_cmd = r"C:\Tools\tesseract.exe"


def extract_text_from_pdf(pdf_path: str):
    """
    Extract text from a PDF.

    Strategy:
    1. Try normal PDF text extraction (PyMuPDF).
    2. If no text exists, automatically switch to OCR.
    """

    text = ""

    pdf_document = fitz.open(pdf_path)

    # -------------------------------
    # Try normal text extraction
    # -------------------------------

    for page in pdf_document:
        text += page.get_text()

    # If text found, return immediately
    if text.strip():
        pdf_document.close()
        return text

    print("\nNo embedded text found. Switching to OCR...\n")

    # -------------------------------
    # OCR Extraction
    # -------------------------------

    text = ""

    for page in pdf_document:

        pix = page.get_pixmap(dpi=300)

        image = Image.frombytes(
            "RGB",
            [pix.width, pix.height],
            pix.samples,
        )

        page_text = pytesseract.image_to_string(image)

        text += page_text + "\n"

    pdf_document.close()
    print("=" * 60)
    print("OCR TEXT LENGTH:", len(text))
    print(text[:1000])
    print("=" * 60)

    return text