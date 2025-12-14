"""
Standard Operating Procedures (SOPs) for Alert Resolution

This module defines structured SOP rules for each alert type.
Each SOP contains conditional logic that determines the resolution decision.
"""

from typing import Dict, Any, List, Callable
from aars.core.decisions import Decision


def evaluate_condition(condition: Dict[str, Any], findings: Dict[str, Any], kyc: Dict[str, Any]) -> bool:
    """
    Evaluate a condition against findings and KYC data.
    
    Supported condition types:
    - "field": Check a field value
    - "comparison": Compare field with value using operator
    - "in": Check if field value is in a list
    - "and": All sub-conditions must be true
    - "or": Any sub-condition must be true
    """
    condition_type = condition.get("type")
    
    if condition_type == "field":
        field_path = condition.get("field")
        value = _get_nested_value(field_path, findings, kyc)
        return bool(value)
    
    elif condition_type == "comparison":
        field_path = condition.get("field")
        operator = condition.get("operator")  # "gt", "lt", "eq", "gte", "lte", "ne"
        compare_value = condition.get("value")
        field_value = _get_nested_value(field_path, findings, kyc)
        
        if field_value is None:
            return False
        
        # Handle string comparisons (case-insensitive for uppercase comparisons)
        if isinstance(field_value, str) and isinstance(compare_value, str):
            field_value = field_value.upper()
            compare_value = compare_value.upper()
        
        if operator == "gt":
            return field_value > compare_value
        elif operator == "lt":
            return field_value < compare_value
        elif operator == "eq":
            return field_value == compare_value
        elif operator == "gte":
            return field_value >= compare_value
        elif operator == "lte":
            return field_value <= compare_value
        elif operator == "ne":
            return field_value != compare_value
        return False
    
    elif condition_type == "in":
        field_path = condition.get("field")
        value_list = condition.get("values", [])
        field_value = _get_nested_value(field_path, findings, kyc)
        if isinstance(field_value, str):
            field_value = field_value.lower()
            value_list = [v.lower() for v in value_list]
        return field_value in value_list
    
    elif condition_type == "and":
        sub_conditions = condition.get("conditions", [])
        return all(evaluate_condition(c, findings, kyc) for c in sub_conditions)
    
    elif condition_type == "or":
        sub_conditions = condition.get("conditions", [])
        return any(evaluate_condition(c, findings, kyc) for c in sub_conditions)
    
    elif condition_type == "always":
        # Always true - used for default/else cases
        return True
    
    return False


def _get_nested_value(field_path: str, findings: Dict[str, Any], kyc: Dict[str, Any]) -> Any:
    """Get value from findings or kyc using dot notation (e.g., 'findings.historical_max_txn')"""
    if field_path.startswith("findings."):
        key = field_path.replace("findings.", "")
        value = findings.get(key)
        # Handle default values for missing fields
        if value is None:
            return None
        return value
    elif field_path.startswith("kyc."):
        key = field_path.replace("kyc.", "")
        return kyc.get(key)
    else:
        # Try findings first, then kyc
        return findings.get(field_path) or kyc.get(field_path)


def format_rationale(template: str, findings: Dict[str, Any], kyc: Dict[str, Any]) -> str:
    """Format rationale template with values from findings/kyc"""
    # Support both {key} and {findings.key} / {kyc.key} formats
    result = template
    
    # Replace {findings.key} patterns
    for key, value in findings.items():
        result = result.replace(f"{{findings.{key}}}", str(value))
        result = result.replace(f"{{{key}}}", str(value))
    
    # Replace {kyc.key} patterns
    for key, value in kyc.items():
        result = result.replace(f"{{kyc.{key}}}", str(value))
        if key not in findings:  # Don't override findings keys
            result = result.replace(f"{{{key}}}", str(value))
    
    return result


# SOP Rules Definition
SOP_RULES: Dict[str, Dict[str, Any]] = {
    "A-001": {
        "name": "Velocity Spike (Layering)",
        "description": "5+ transactions exceeding $5,000 within 48 hours, coupled with large inbound credit 2 hours prior",
        "rules": [
            {
                "condition": {
                    "type": "comparison",
                    "field": "findings.historical_max_txn",
                    "operator": "lt",
                    "value": 2000
                },
                "decision": Decision.ESCALATE_FOR_SAR,
                "rationale": "No prior high velocity history detected. Unusual velocity spike with no known business pattern.",
                "confidence": 0.85
            },
            {
                "condition": {
                    "type": "comparison",
                    "field": "findings.historical_max_txn",
                    "operator": "gte",
                    "value": 2000
                },
                "decision": Decision.CLOSE_FALSE_POSITIVE,
                "rationale": "Velocity spike aligns with known business cycle pattern.",
                "confidence": 0.85
            }
        ]
    },
    
    "A-002": {
        "name": "Below-Threshold Structuring",
        "description": "3 cash deposits between $9,000-$9,900 in 7 days",
        "rules": [
            {
                "condition": {
                    "type": "comparison",
                    "field": "findings.linked_account_total",
                    "operator": "gt",
                    "value": 28000
                },
                "decision": Decision.ESCALATE_FOR_SAR,
                "rationale": "Linked accounts confirm aggregate exceeds $28,000 threshold.",
                "confidence": 0.85
            },
            {
                "condition": {
                    "type": "field",
                    "field": "findings.geographic_diversity"
                },
                "decision": Decision.REQUEST_INFORMATION,
                "rationale": "Deposits are geographically diverse. Requesting clarification on purpose/source.",
                "confidence": 0.85
            },
            {
                # Default/else case - always matches
                "condition": {
                    "type": "always"
                },
                "decision": Decision.CLOSE_FALSE_POSITIVE,
                "rationale": "Deposits appear to be legitimate business receipts.",
                "confidence": 0.85
            }
        ]
    },
    
    "A-003": {
        "name": "KYC Inconsistency",
        "description": "Individual profile sending $20,000 wire to Precious Metals Trading MCC",
        "rules": [
            {
                "condition": {
                    "type": "in",
                    "field": "findings.occupation",
                    "values": ["jeweler", "jeweller", "trader", "precious metals trader"]
                },
                "decision": Decision.CLOSE_FALSE_POSITIVE,
                "rationale": "Transaction matches occupation profile. No inconsistency detected.",
                "confidence": 0.85
            },
            {
                "condition": {
                    "type": "in",
                    "field": "findings.occupation",
                    "values": ["teacher", "student"]
                },
                "decision": Decision.ESCALATE_FOR_SAR,
                "rationale": "KYC profile (Teacher/Student) inconsistent with Precious Metals Trading transaction.",
                "confidence": 0.85
            },
            {
                # Default case - always matches
                "condition": {
                    "type": "always"
                },
                "decision": Decision.ESCALATE_FOR_SAR,
                "rationale": "KYC mismatch with transaction type requires investigation.",
                "confidence": 0.85
            }
        ]
    },
    
    "A-004": {
        "name": "Sanctions List Hit",
        "description": "Transaction counterparty name fuzzy match (80% similarity) to sanctions watchlist",
        "rules": [
            {
                "condition": {
                    "type": "or",
                    "conditions": [
                        {
                            "type": "field",
                            "field": "findings.sanctions_true_match"
                        },
                        {
                            "type": "in",
                            "field": "findings.banking_jurisdiction",
                            "values": ["High-Risk", "Sanctioned", "OFAC"]
                        }
                    ]
                },
                "decision": Decision.BLOCK_AND_ESCALATE,
                "rationale": "Confirmed sanctions entity match or high-risk banking jurisdiction ({findings.banking_jurisdiction}).",
                "confidence": 0.85
            },
            {
                # Default/else case - always matches
                "condition": {
                    "type": "always"
                },
                "decision": Decision.CLOSE_FALSE_POSITIVE,
                "rationale": "False positive - common name match with no true entity match.",
                "confidence": 0.85
            }
        ]
    },
    
    "A-005": {
        "name": "Dormant Account Activation",
        "description": "Account dormant 12+ months receives $15,000 wire followed by large ATM withdrawal",
        "rules": [
            {
                "condition": {
                    "type": "and",
                    "conditions": [
                        {
                            "type": "comparison",
                            "field": "findings.kyc_risk",
                            "operator": "eq",
                            "value": "HIGH"
                        },
                        {
                            "type": "field",
                            "field": "findings.international_withdrawal"
                        }
                    ]
                },
                "decision": Decision.ESCALATE_FOR_SAR,
                "rationale": "High-risk dormant account with international withdrawal pattern detected.",
                "confidence": 0.85
            },
            {
                # Default/else case - always matches
                "condition": {
                    "type": "always"
                },
                "decision": Decision.REQUEST_INFORMATION,
                "rationale": "Dormant account activation requires clarification on funds purpose.",
                "confidence": 0.85
            }
        ]
    }
}


def apply_sop_rules(alert_id: str, findings: Dict[str, Any], kyc: Dict[str, Any]) -> tuple[Decision, str, float]:
    """
    Apply SOP rules for a given alert ID.
    Rules are evaluated in order, and the first matching rule is applied.
    
    Returns:
        tuple: (decision, rationale, confidence)
    """
    if alert_id not in SOP_RULES:
        return Decision.ESCALATE_FOR_SAR, "Unknown alert type - defaulting to escalation.", 0.50
    
    sop = SOP_RULES[alert_id]
    rules = sop.get("rules", [])
    
    # Evaluate rules in order, return first matching rule
    for rule in rules:
        condition = rule.get("condition", {})
        condition_matches = evaluate_condition(condition, findings, kyc)
        
        if condition_matches:
            decision = rule.get("decision")
            rationale = rule.get("rationale", "")
            confidence = rule.get("confidence", 0.85)
            
            # Format rationale if it contains template variables
            rationale = format_rationale(rationale, findings, kyc)
            
            return decision, rationale, confidence
    
    # Default fallback (should not reach here if rules are properly defined)
    return Decision.ESCALATE_FOR_SAR, f"No matching SOP rule for {alert_id}.", 0.50

