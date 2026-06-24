import google.generativeai as genai
import json

API_KEY = "YOUR_GEMINI_API_KEY"
genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")


def extract_metadata(document_text):

    prompt = f"""
You are a contract metadata extraction system.

Extract the following fields:

1. Agreement Value
2. Agreement Start Date
3. Agreement End Date
4. Renewal Notice (Days)
5. Party One
6. Party Two

Rules:
- Return ONLY valid JSON.
- Dates must be returned in DD.MM.YYYY format.
- Convert notice periods to number of days.
- Extract only names for Party One and Party Two.
- Agreement Value should be numeric only.

Document:

{document_text}
"""

    response = model.generate_content(prompt)

    return response.text


if __name__ == "__main__":

    sample_text = """
    RENTAL AGREEMENT

    executed on fifth day of December 2008

    lessor MR.K.Kuttan

    tenant P.M. Narayana Namboodri

    rent Rs.4,000

    agreement made only for eleven months

    three month advance notice
    """

    result = extract_metadata(sample_text)

    print(result)