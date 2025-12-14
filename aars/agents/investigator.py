from aars.data.mock_db import TRANSACTION_DB

def investigator_agent(state):
    """
    Investigator Agent (Spoke): Simulates DB queries for historical transaction data.
    Performs lookback analysis and linked account checks.
    """
    subject_id = state.get("subject_id", "")
    alert_id = state.get("alert_id", "")
    
    # Initialize findings if not present
    if "findings" not in state:
        state["findings"] = {}
    
    # Simulate DB query: Historical Transaction Lookback (90 days)
    txns = TRANSACTION_DB.get(subject_id, {})
    
    # Extract relevant findings based on alert type
    if alert_id == "A-001":
        # Velocity Spike: Check historical max transaction
        historical_max_txn = txns.get("max_txn_90d", 0)
        state["findings"]["historical_max_txn"] = historical_max_txn
        state["findings"]["txn_count_48h"] = txns.get("txn_count_48h", 0)
        state["findings"]["inbound_before_spike"] = txns.get("inbound_before_spike", 0)
        print(f"[INVESTIGATOR] DB Query: Historical Transaction Lookback (90 days)")
        print(f"[INVESTIGATOR] Historical Max Transaction: ${historical_max_txn:,.2f}")
        
    elif alert_id == "A-002":
        # Below-Threshold Structuring: Check linked accounts
        linked_account_total = txns.get("linked_account_total", 0)
        state["findings"]["linked_account_total"] = linked_account_total
        state["findings"]["deposit_count_7d"] = txns.get("deposit_count_7d", 0)
        state["findings"]["geographic_diversity"] = txns.get("geographic_diversity", False)
        print(f"[INVESTIGATOR] DB Query: Linked Accounts Check")
        print(f"[INVESTIGATOR] Linked Account Aggregate: ${linked_account_total:,.2f}")
        
    elif alert_id == "A-004":
        # Sanctions Hit: Counterparty history and banking jurisdiction
        counterparty_name = txns.get("counterparty_name", "")
        state["findings"]["counterparty_name"] = counterparty_name
        state["findings"]["counterparty_history"] = txns.get("counterparty_history", {})
        state["findings"]["banking_jurisdiction"] = txns.get("banking_jurisdiction", "Standard")
        print(f"[INVESTIGATOR] DB Query: Counterparty Historical Relationship")
        print(f"[INVESTIGATOR] Counterparty: {counterparty_name}")
        print(f"[INVESTIGATOR] Banking Jurisdiction: {txns.get('banking_jurisdiction', 'Standard')}")
        
    elif alert_id == "A-005":
        # Dormant Account: Check withdrawal patterns
        state["findings"]["international_withdrawal"] = txns.get("international_withdrawal", False)
        state["findings"]["withdrawal_amount"] = txns.get("withdrawal_amount", 0)
        print(f"[INVESTIGATOR] DB Query: Account Activity Pattern Analysis")
        print(f"[INVESTIGATOR] International Withdrawal: {txns.get('international_withdrawal', False)}")
    
    return state