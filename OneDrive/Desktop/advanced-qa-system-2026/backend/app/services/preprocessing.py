import re

def normalize_pdf_text(text: str) -> str:
    """
    Generic PDF text normalization for ANY document.
    Fixes:
    - spaced characters
    - missing spaces
    - collapsed headings
    """

    # 1. Fix spaced characters: p e r f o r m a n c e -> performance
    text = re.sub(r"\b([A-Za-z])\s+(?=[A-Za-z]\b)", r"\1", text)

    # 2. Add space between lowercase and uppercase words
    text = re.sub(r"([a-z])([A-Z])", r"\1 \2", text)

    # 3. Add space after punctuation if missing
    text = re.sub(r"([.,:/])([A-Za-z])", r"\1 \2", text)

    # 4. Normalize whitespace
    text = re.sub(r"\s+", " ", text)

    return text.strip()
