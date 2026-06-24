import easyocr

reader = easyocr.Reader(['en'])

def extract_png_text(file_path):
    result = reader.readtext(file_path, detail=0)

    text = "\n".join(result)

    return text


if __name__ == "__main__":
    file_path = input("Enter PNG file path: ")

    extracted_text = extract_png_text(file_path)

    print("\n===== EXTRACTED TEXT =====\n")
    print(extracted_text)