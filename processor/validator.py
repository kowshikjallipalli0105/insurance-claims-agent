MANDATORY_FIELDS = [
    "policyNumber",
    "dateOfLoss",
    "description",
    "claimType",
    "estimatedDamage"
]

def validate_fields(fields):
    missing = []
    for field in MANDATORY_FIELDS:
        if not fields.get(field):
            missing.append(field)
    return missing
