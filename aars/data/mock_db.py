# Mock KYC Database
KYC_DB = {
    "CUST-101": {  # A-001: Velocity Spike
        "name": "John Smith",
        "income": 50000,
        "occupation": "Teacher",
        "risk_rating": "LOW",
        "profile_age_years": 3
    },
    "CUST-102": {  # A-002: Below-Threshold Structuring
        "name": "Jane Doe",
        "income": 75000,
        "occupation": "Business Owner",
        "risk_rating": "MEDIUM",
        "profile_age_years": 5
    },
    "CUST-103": {  # A-003: KYC Inconsistency
        "name": "Robert Johnson",
        "income": 45000,
        "occupation": "Teacher",
        "risk_rating": "LOW",
        "profile_age_years": 2,
        "adverse_media": False
    },
    "CUST-104": {  # A-004: Sanctions Hit
        "name": "Maria Garcia",
        "income": 60000,
        "occupation": "Accountant",
        "risk_rating": "MEDIUM",
        "profile_age_years": 4
    },
    "CUST-105": {  # A-005: Dormant Account Activation
        "name": "David Lee",
        "income": 55000,
        "occupation": "Engineer",
        "risk_rating": "HIGH",
        "profile_age_years": 8
    }
}

# Mock Transaction Database
TRANSACTION_DB = {
    "CUST-101": {  # A-001: Velocity Spike
        "max_txn_90d": 1200,  # Low historical max - triggers escalation
        "txn_count_48h": 6,
        "inbound_before_spike": 20000,
        "international_withdrawal": False
    },
    "CUST-102": {  # A-002: Below-Threshold Structuring
        "linked_account_total": 30000,  # Exceeds $28k threshold
        "deposit_count_7d": 3,
        "geographic_diversity": False,
        "max_txn_90d": 5000
    },
    "CUST-103": {  # A-003: KYC Inconsistency
        "transaction_mcc": "Precious Metals Trading",
        "transaction_amount": 20000,
        "max_txn_90d": 1000
    },
    "CUST-104": {  # A-004: Sanctions Hit
        "counterparty_name": "John Smith Corp",
        "counterparty_history": {
            "transaction_count": 5,
            "total_volume": 50000
        },
        "banking_jurisdiction": "Standard"
    },
    "CUST-105": {  # A-005: Dormant Account Activation
        "account_dormant_months": 15,
        "inbound_wire_amount": 15000,
        "international_withdrawal": True,  # High risk + international = escalate
        "withdrawal_amount": 12000,
        "max_txn_90d": 0  # No prior activity
    }
}

# Mock Sanctions Database
SANCTIONS_DB = {
    "John Smith Corp": {
        "entity_id": "SAN-001",
        "true_match": False,  # False positive - common name
        "similarity_score": 0.80
    },
    "True Sanctions Entity": {
        "entity_id": "SAN-002",
        "true_match": True,
        "similarity_score": 0.95
    }
}
