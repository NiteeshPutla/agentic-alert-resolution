from aars.core.decisions import Decision
from aars.data.mock_db import KYC_DB

def execute_action(state: dict):
    """
    Action Execution Module (AEM): Executes the adjudicated decision.
    Simulates RFI, IVR, SAR Prep, and Block actions with auditable console output.
    """
    decision_str = state.get("decision", "")
    alert_id = state.get("alert_id", "")
    subject_id = state.get("subject_id", "")
    rationale = state.get("rationale", "")
    
    # Get customer name from KYC if available
    kyc_profile = KYC_DB.get(subject_id, {})
    customer_name = kyc_profile.get("name", f"Customer {subject_id}")

    print("\n--- ACTION_EXECUTION_MODULE ---")

    if decision_str == Decision.REQUEST_INFORMATION.value:
        # Check if this is A-005 (Dormant Account) which may require IVR
        if alert_id == "A-005":
            print(f"Action Executed: IVR Call Initiated.")
            print(f"Script ID 3 used for simple verification.")
            print(f"Awaiting Customer Response...")
            print(f"Customer: {customer_name} ({subject_id})")
        else:
            print(f"Action Executed: RFI via Email.")
            print(f"Drafted message for Customer: {customer_name} requesting Source of Funds.")
            print(f"Customer ID: {subject_id}")
        
    elif decision_str == Decision.ESCALATE_FOR_SAR.value:
        print(f"Action Executed: SAR Preparer Module Activated.")
        print(f"Case {alert_id} pre-populated and routed to Human Queue.")
        print(f"Rationale: {rationale}")
        
    elif decision_str == Decision.BLOCK_AND_ESCALATE.value:
        print(f"Action Executed: Transaction Blocked.")
        print(f"SAR prep initiated for Alert {alert_id}.")
        print(f"Rationale: {rationale}")
        
    elif decision_str == Decision.CLOSE_FALSE_POSITIVE.value:
        print(f"Action Executed: Alert closed as False Positive.")
        print(f"Rationale: {rationale}")
    else:
        print(f"Action Executed: Unknown decision type - {decision_str}")

