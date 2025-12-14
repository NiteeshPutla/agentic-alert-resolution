from aars.state import AlertState
from aars.graph import build_graph

ALERT_SCENARIOS = [
    {
        "alert_id": "A-001",
        "scenario_code": "VELOCITY_SPIKE",
        "subject_id": "CUST-101",
        "description": "Velocity Spike (Layering): 5+ transactions exceeding $5,000 within 48 hours"
    },
    {
        "alert_id": "A-002",
        "scenario_code": "BELOW_THRESHOLD_STRUCTURING",
        "subject_id": "CUST-102",
        "description": "Below-Threshold Structuring: 3 cash deposits between $9,000-$9,900 in 7 days"
    },
    {
        "alert_id": "A-003",
        "scenario_code": "KYC_INCONSISTENCY",
        "subject_id": "CUST-103",
        "description": "KYC Inconsistency: Individual profile sending $20,000 wire to Precious Metals Trading"
    },
    {
        "alert_id": "A-004",
        "scenario_code": "SANCTIONS_HIT",
        "subject_id": "CUST-104",
        "description": "Sanctions List Hit: Fuzzy match (80% similarity) to sanctions watchlist"
    },
    {
        "alert_id": "A-005",
        "scenario_code": "DORMANT_ACCOUNT_ACTIVATION",
        "subject_id": "CUST-105",
        "description": "Dormant Account Activation: Account dormant 12+ months receives $15,000 wire + ATM withdrawal"
    }
]

if __name__ == "__main__":
    app = build_graph()
    
    print("=" * 80)
    print("AGENTIC ALERT RESOLUTION SYSTEM (AARS)")
    print("=" * 80)
    
    # Process all 5 alert scenarios
    for scenario in ALERT_SCENARIOS:
        print("\n" + "=" * 80)
        print(f"Processing Alert: {scenario['alert_id']} - {scenario['description']}")
        print("=" * 80)
        
        # Initialize state with required fields
        alert_state = {
            "alert_id": scenario["alert_id"],
            "scenario_code": scenario["scenario_code"],
            "subject_id": scenario["subject_id"],
            "findings": {},
            "kyc": {},
            "decision": None,
            "rationale": None,
            "confidence": None
        }
        
        final_state = app.invoke(alert_state)
        
        print("\n--- FINAL DECISION ---")
        print(f"Alert ID   : {final_state.get('alert_id', 'N/A')}")
        print(f"Decision   : {final_state.get('decision', 'N/A')}")
        print(f"Rationale  : {final_state.get('rationale', 'N/A')}")
        print(f"Confidence : {final_state.get('confidence', 'N/A')}")
        print("\n" + "-" * 80)


