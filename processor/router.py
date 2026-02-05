def route_claim(fields, missing_fields):
    description = (fields.get("description") or "").lower()
    claim_type = fields.get("claimType")
    damage = fields.get("estimatedDamage")

    if missing_fields:
        return "Manual Review", "One or more mandatory fields are missing."

    if any(word in description for word in ["fraud", "staged", "inconsistent"]):
        return "Investigation Flag", "Suspicious keywords found in description."

    if claim_type == "injury":
        return "Specialist Queue", "Claim involves injury."

    if damage is not None and damage < 25000:
        return "Fast-track", "Estimated damage is below 25,000."

    return "Standard Processing", "Claim meets standard processing criteria."
