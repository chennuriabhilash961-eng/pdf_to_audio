from pypdf import PdfReader
from utils import validate_pdf_path
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def extract_text(pdf_path: str) -> str:
    """
    Reads a PDF file page by page and extracts the raw text.
    """
    validate_pdf_path(pdf_path)
    full_text = []

    try:
        reader = PdfReader(pdf_path)

        if reader.is_encrypted:
            try:
                reader.decrypt("")
            except Exception:
                return ""

        total_pages = len(reader.pages)
        logger.info(f"Starting extraction for {pdf_path} ({total_pages} pages)")

        for i, page in enumerate(reader.pages):
            try:
                text = page.extract_text()
                if text and text.strip():
                    full_text.append(text)
                else:
                    logger.warning(f"Page {i+1} is empty or image-based.")
            except Exception as e:
                logger.error(f"Failed to read page {i+1}: {e}")

    except Exception as e:
        logger.error(f"Critical PDF read error: {e}")
        return ""

    return "\n".join(full_text)


if __name__ == "__main__":
    pass
