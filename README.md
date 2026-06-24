# Rental Agreement Metadata Extraction System

## Overview

This project extracts key metadata fields from rental agreement documents provided in DOCX and PNG formats. The system uses document text extraction, OCR, and Google's Gemini model to identify and return structured information from agreements.

## Objective

Extract the following fields from rental agreements:

* Agreement Value
* Agreement Start Date
* Agreement End Date
* Renewal Notice (Days)
* Party One
* Party Two

## Solution Approach

The system processes both DOCX and PNG files:

### DOCX Files

* Extract text using `python-docx`

### PNG Files

* Extract text using `EasyOCR`

### Metadata Extraction

* Extracted text is sent to Google's Gemini model.
* Gemini returns structured metadata in JSON format.

## Architecture

```text
DOCX / PNG
      ↓
Text Extraction
      ↓
OCR (EasyOCR)
      ↓
Gemini Metadata Extraction
      ↓
Structured JSON Output
      ↓
CSV Predictions
```

## Technologies Used

* Python
* Pandas
* EasyOCR
* python-docx
* Google Gemini API
* FastAPI
* Uvicorn

## Project Structure

```text
USEReady-assignment/
│
├── data/
│   ├── train/
│   ├── test/
│   ├── train.csv
│   └── test.csv
│
├── src/
│   ├── docx_reader.py
│   ├── ocr_reader.py
│   ├── extractor.py
│   ├── batch_processor.py
│   ├── generate_predictions.py
│   ├── generate_test_predictions.py
│   ├── evaluator.py
│   ├── api.py
│   └── __init__.py
│
├── predictions_train.csv
├── predictions_test.csv
├── requirements.txt
└── README.md
```

## Installation

Create a virtual environment:

```bash
python -m venv venv
```

Activate environment:

### Windows

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Generate Training Predictions

```bash
python src/generate_predictions.py
```

Output:

```text
predictions_train.csv
```

## Generate Test Predictions

```bash
python src/generate_test_predictions.py
```

Output:

```text
predictions_test.csv
```

## Evaluate Recall

```bash
python src/evaluator.py
```

The evaluator computes per-field recall based on the provided training labels.

## REST API

Run the API:

```bash
uvicorn src.api:app --reload
```

Open Swagger UI:

```text
http://127.0.0.1:8000/docs
```

### Endpoint

```http
POST /extract
```

Upload a DOCX or PNG agreement file and receive extracted metadata in JSON format.

## Sample Output

```json
{
  "Agreement Value": 4000,
  "Agreement Start Date": "05.12.2008",
  "Agreement End Date": "04.11.2009",
  "Renewal Notice (Days)": 90,
  "Party One": "K.Kuttan",
  "Party Two": "P.M. Narayana Namboodri"
}
```

## Notes

* OCR is used for image-based agreements.
* Gemini performs semantic extraction of metadata.
* The system supports both training and test datasets.
* FastAPI provides a REST interface for metadata extraction.

```
```
