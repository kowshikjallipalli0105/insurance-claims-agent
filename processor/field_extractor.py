import re

def extract_fields(text):
    fields = {}

    def find(pattern):
        match = re.search(pattern, text, re.IGNORECASE)
        return match.group(1).strip() if match else None

    fields["policyNumber"] = find(r"POLICY NUMBER\s*[:\-]?\s*(\w+)")
    fields["dateOfLoss"] = find(r"DATE OF LOSS.*?(\d{2}/\d{2}/\d{4})")
    fields["timeOfLoss"] = find(r"TIME\s*(AM|PM)?")
    fields["location"] = find(r"LOCATION OF LOSS.*?([A-Za-z ,]+)")
    fields["description"] = find(r"DESCRIPTION OF ACCIDENT\s*(.*)")
    fields["claimType"] = "injury" if "injur" in text.lower() else "vehicle"

    damage = find(r"ESTIMATE AMOUNT\s*[:\-]?\s*\$?(\d+)")
    fields["estimatedDamage"] = int(damage) if damage else None

    return fields
