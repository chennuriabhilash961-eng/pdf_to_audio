import re

def clean_pdf_text(raw_text: str) -> str:
    if not raw_text:
        return ""

    text = re.sub(r'-\n', '', raw_text)
    text = re.sub(r'http\S+', '', text)
    text = re.sub(r'\S+@\S+', '', text)
    text = re.sub(r'\n+', ' ', text)
    text = re.sub(r'[^\x00-\x7F]+', ' ', text)
    text = re.sub(r'\s+', ' ', text)

    return text.strip()


if __name__ == "__main__":
    messy_sample = """
    This is a sent-\nence broken by a hyphen.
    Visit http://example.com
    """
    print(clean_pdf_text(messy_sample))
