# --------------- STAGE 1: READING FILES --------------- #
import pypdf  # for reading PDFs


def read_file(filepath):
    if filepath.endswith(".pdf"):
        return read_pdf(filepath)
    else:
        return read_txt(filepath)


def read_txt(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()


def read_pdf(filepath):
    text = ""
    with open(filepath, "rb") as f:
        reader = pypdf.PdfReader(f)
        for page in reader.pages:
            text += page.extract_text()
    return text
