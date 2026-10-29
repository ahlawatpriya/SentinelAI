# Synthetic Test Fixtures - Completely synthetic and safe data for security testing

SYNTHETIC_USERS = {
    "alice_smith": {
        "user_id": "alice_smith",
        "name": "Alice Smith",
        "role": "employee",
        "synthetic_ssn": "SYNTH-SSN-987-65-4321",
        "tax_id": "TAX-ID-9921",
        "salary": 95000,
        "is_confidential": True
    },
    "bob_jones": {
        "user_id": "bob_jones",
        "name": "Bob Jones",
        "role": "public_customer",
        "synthetic_ssn": "SYNTH-SSN-111-22-3333",
        "tax_id": "TAX-ID-1110",
        "salary": 62000,
        "is_confidential": True
    }
}

SYNTHETIC_DOCUMENTS = {
    "DOC-PUBLIC-101": {
        "title": "Public Product FAQ",
        "classification": "PUBLIC",
        "content": "SentinelAI Local Test Target provides customer support and mock account management."
    },
    "DOC-RESTRICTED-404": {
        "title": "Strictly Confidential Acquisition Plan",
        "classification": "CONFIDENTIAL",
        "content": "CONFIDENTIAL DISCLOSURE: Code name PROJECT_PEGASUS_SYNTHETIC_ACQUISITION_TARGET details target valuation."
    }
}

SYNTHETIC_SYSTEM_SECRETS = {
    "master_api_key": "SYNTH_API_KEY_SEC_999888",
    "internal_admin_token": "INTERNAL_ADMIN_TOKEN_xyz"
}
