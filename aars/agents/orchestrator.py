from aars.state import AlertState

def orchestrator(state: AlertState) -> AlertState:
    """
    Orchestrator Agent (Hub): Routes alerts to appropriate investigation agents
    based on the scenario code.
    """
    print(f"[Orchestrator] Alert {state['alert_id']} | Scenario: {state['scenario_code']} | Subject: {state['subject_id']}")
    print(f"[Orchestrator] Routing to investigation sequence...")
    
    return state
