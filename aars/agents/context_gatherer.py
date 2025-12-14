from aars.data.mock_db import KYC_DB, SANCTIONS_DB, TRANSACTION_DB

def context_agent(state):
    """
    Context Gatherer Agent (Spoke): Simulates KYC profile queries, 
    sanctions lookups, and other contextual data gathering.
    """
    subject_id = state.get("subject_id", "")
    alert_id = state.get("alert_id", "")
    
    # Initialize kyc if not present
    if "kyc" not in state:
        state["kyc"] = {}
    
    # Simulate KYC Profile Query
    kyc_profile = KYC_DB.get(subject_id, {})
    state["kyc"] = kyc_profile
    
    # Initialize findings if not present
    if "findings" not in state:
        state["findings"] = {}
    
    if alert_id == "A-001":
        # Velocity Spike: Check income/source of funds
        print(f"[CONTEXT] KYC Query: Customer's Declared Income/Source of Funds")
        print(f"[CONTEXT] Income: ${kyc_profile.get('income', 0):,.2f}")
        state["findings"]["income_match"] = kyc_profile.get("income", 0) >= 50000
        
    elif alert_id == "A-002":
        # Structuring: Geographic/branch proximity
        print(f"[CONTEXT] Context Query: Geographic/Branch Proximity")
        state["findings"]["geographic_diversity"] = state["findings"].get("geographic_diversity", False)
        
    elif alert_id == "A-003":
        # KYC Inconsistency: Occupation and adverse media
        occupation = kyc_profile.get("occupation", "")
        print(f"[CONTEXT] KYC Query: Occupation/Employer")
        print(f"[CONTEXT] Occupation: {occupation}")
        print(f"[CONTEXT] Context Query: Adverse Media Search (OSINT)")
        state["findings"]["occupation"] = occupation
        state["findings"]["adverse_media_found"] = kyc_profile.get("adverse_media", False)
        
    elif alert_id == "A-004":
        # Sanctions Hit: Specific entity lookup
        # Get counterparty name from findings (set by investigator)
        counterparty_name = state.get("findings", {}).get("counterparty_name", "")
        sanctions_match = SANCTIONS_DB.get(counterparty_name, {})
        if not sanctions_match:
            # Default to false positive if not found
            sanctions_match = {"true_match": False, "entity_id": None}
        print(f"[CONTEXT] Sanctions List Look-up: {counterparty_name}")
        state["findings"]["sanctions_true_match"] = sanctions_match.get("true_match", False)
        state["findings"]["sanctions_entity_id"] = sanctions_match.get("entity_id", None)
        print(f"[CONTEXT] Match Result: {sanctions_match.get('true_match', False)}")
        if sanctions_match.get("entity_id"):
            print(f"[CONTEXT] Entity ID: {sanctions_match.get('entity_id')}")
        
    elif alert_id == "A-005":
        # Dormant Account: KYC profile age and risk rating
        # Also get withdrawal data from transaction DB for adjudication
        txns = TRANSACTION_DB.get(subject_id, {})
        print(f"[CONTEXT] KYC Query: Profile Age & Risk Rating")
        print(f"[CONTEXT] Risk Rating: {kyc_profile.get('risk_rating', 'Unknown')}")
        print(f"[CONTEXT] Profile Age: {kyc_profile.get('profile_age_years', 0)} years")
        state["findings"]["kyc_risk"] = kyc_profile.get("risk_rating", "LOW")
        state["findings"]["profile_age"] = kyc_profile.get("profile_age_years", 0)
        # Get withdrawal pattern from transaction data
        state["findings"]["international_withdrawal"] = txns.get("international_withdrawal", False)
        state["findings"]["withdrawal_amount"] = txns.get("withdrawal_amount", 0)
        print(f"[CONTEXT] Account Activity: International Withdrawal = {txns.get('international_withdrawal', False)}")
    
    return state