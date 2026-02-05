import json
from extractor.pdf_extractor import extract_text_from_pdf
from processor.field_extractor import extract_fields
from processor.validator import validate_fields
from processor.router import route_claim

PDF_PATH = "sample_input/acord.pdf"

def main():
    raw_text = extract_text_from_pdf(PDF_PATH)
    extracted_fields = extract_fields(raw_text)
    missing_fields = validate_fields(extracted_fields)
    route, reasoning = route_claim(extracted_fields, missing_fields)

    output = {
        "extractedFields": extracted_fields,
        "missingFields": missing_fields,
        "recommendedRoute": route,
        "reasoning": reasoning
    }

    with open("output.json", "w") as f:
        json.dump(output, f, indent=4)

    print("Claim processed successfully")
    print(json.dumps(output, indent=4))

if __name__ == "__main__":
    main()
