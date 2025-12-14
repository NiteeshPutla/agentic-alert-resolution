# Single source of truth for investigation state
from typing import TypedDict, Dict, Any, Optional

class AlertState(TypedDict):
    alert_id: str
    scenario_code: str
    subject_id: str
    findings: Dict[str, Any]
    kyc: Dict[str, Any]
    decision: Optional[str]
    rationale: Optional[str]
    confidence: Optional[float]
