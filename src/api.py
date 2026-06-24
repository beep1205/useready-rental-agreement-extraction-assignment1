from fastapi import FastAPI, UploadFile, File
import tempfile
import os

from src.docx_reader import extract_docx_text
from src.ocr_reader import extract_png_text
from src.extractor import extract_metadata

app = FastAPI()


@app.post("/extract")
async def extract(file: UploadFile = File(...)):

    suffix = os.path.splitext(file.filename)[1]

    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as temp:
        temp.write(await file.read())
        temp_path = temp.name

    try:

        if suffix.lower() == ".docx":
            text = extract_docx_text(temp_path)

        elif suffix.lower() == ".png":
            text = extract_png_text(temp_path)

        else:
            return {"error": "Unsupported file type"}

        result = extract_metadata(text)

        return {"result": result}

    finally:
        os.remove(temp_path)