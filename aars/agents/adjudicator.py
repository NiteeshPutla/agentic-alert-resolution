from aars.core.decisions import Decision
from aars.core.sops import apply_sop_rules, SOP_RULES

def adjudicator_agent(state: dict) -> dict:
    """
    Adjudicator Agent (Spoke): Applies SOP-based reasoning logic to make resolution decisions.
    Uses findings from Investigator and Context Gatherer agents.
    """
    alert_id = state.get("alert_id", "")
    findings = state.get("findings", {})
    kyc = state.get("kyc", {})
    
    # Normalize data for SOP evaluation
    # Convert occupation to lowercase for consistent comparison
    if "occupation" in findings and isinstance(findings["occupation"], str):
        findings["occupation"] = findings["occupation"].lower()
    
    # Ensure kyc_risk is uppercase for comparison
    if "kyc_risk" in findings and isinstance(findings["kyc_risk"], str):
        findings["kyc_risk"] = findings["kyc_risk"].upper()
    elif "risk_rating" in kyc:
        # Map risk_rating from kyc to findings if not already present
        findings["kyc_risk"] = kyc.get("risk_rating", "LOW").upper()

    print(f"\n[ADJUDICATOR] Applying SOP rules for Alert {alert_id}...")
    if alert_id in SOP_RULES:
        sop_info = SOP_RULES[alert_id]
        print(f"[ADJUDICATOR] SOP: {sop_info.get('name', alert_id)}")
        print(f"[ADJUDICATOR] Description: {sop_info.get('description', 'N/A')}")
    print(f"[ADJUDICATOR] Findings: {findings}")
    print(f"[ADJUDICATOR] KYC Profile: {kyc}")

    # Apply SOP rules
    decision, rationale, confidence = apply_sop_rules(alert_id, findings, kyc)

    state["decision"] = decision.value if hasattr(decision, 'value') else decision
    state["rationale"] = rationale
    state["confidence"] = confidence

    print(f"[ADJUDICATOR] Decision: {decision.value if hasattr(decision, 'value') else decision}")
    print(f"[ADJUDICATOR] Rationale: {rationale}")
    print(f"[ADJUDICATOR] Confidence: {confidence}")

    return state



   