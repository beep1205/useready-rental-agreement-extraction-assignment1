import os
import json
import pandas as pd

from docx_reader import extract_docx_text
from ocr_reader import extract_png_text
from extractor import extract_metadata

print("Current folder:", os.getcwd())
print("Files in test folder:", os.listdir("data/test"))

TEST_FOLDER = "data/test"

results = []

for filename in os.listdir(TEST_FOLDER):
    filepath = os.path.join(TEST_FOLDER, filename) 

    print(f"Processing: {filename}")

    try:

        if filename.lower().endswith(".docx"):
            text = extract_docx_text(filepath)

        elif filename.lower().endswith(".png"):
            text = extract_png_text(filepath)

        else:
            continue

        response = extract_metadata(text)

        # Remove markdown formatting
        response = response.replace("```json", "")
        response = response.replace("```", "")
        response = response.strip()

        data = json.loads(response)

        results.append({
            "File Name": os.path.splitext(filename)[0],
            "Agreement Value": data.get("Agreement Value"),
            "Agreement Start Date": data.get("Agreement Start Date"),
            "Agreement End Date": data.get("Agreement End Date"),
            "Renewal Notice (Days)": data.get("Renewal Notice (Days)"),
            "Party One": data.get("Party One"),
            "Party Two": data.get("Party Two")
        })

    except Exception as e:
        print(f"Error processing {filename}: {e}")


df = pd.DataFrame(results)

df.to_csv("predictions_test.csv", index=False)

print("\nSaved predictions_train.csv")