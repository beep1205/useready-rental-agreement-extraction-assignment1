from docx_reader import extract_docx_text
from ocr_reader import extract_png_text
from extractor import extract_metadata


file_path = input("Enter file path: ")

if file_path.endswith(".docx"):
    text = extract_docx_text(file_path)

elif file_path.endswith(".png"):
    text = extract_png_text(file_path)

else:
    raise ValueError("Unsupported file type")


result = extract_metadata(text)

print("\n===== EXTRACTED METADATA =====\n")
print(result)