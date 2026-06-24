from docx import Document

def extract_docx_text(file_path):
    doc = Document(file_path)

    text = []

    for paragraph in doc.paragraphs:
        text.append(paragraph.text)

    return "\n".join(text)


if __name__ == "__main__":
    file_path = input("Enter DOCX file path: ")

    extracted_text = extract_docx_text(file_path)

    print("\n===== EXTRACTED TEXT =====\n")
    print(extracted_text)