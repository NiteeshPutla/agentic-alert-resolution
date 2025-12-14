from langgraph.graph import StateGraph, END

from aars.state import AlertState
from aars.agents.orchestrator import orchestrator
from aars.agents.investigator import investigator_agent
from aars.agents.context_gatherer import context_agent
from aars.agents.adjudicator import adjudicator_agent
from aars.tools.action_executor import execute_action


# -----------------------------
# Scenario → First Agent Mapping
# -----------------------------
SCENARIO_ROUTING = {
    "VELOCITY_SPIKE": "investigator",      # A-001: Velocity Spike (needs DB + Context)
    "BELOW_THRESHOLD_STRUCTURING": "investigator",  # A-002: Structuring (needs DB + Context)
    "KYC_INCONSISTENCY": "context",        # A-003: KYC Inconsistency (needs Context only)
    "SANCTIONS_HIT": "investigator",       # A-004: Sanctions (needs DB + Context)
    "DORMANT_ACCOUNT_ACTIVATION": "context",  # A-005: Dormant Account (needs Context only)
}


def route_by_scenario(state) -> str:
    """
    Maps scenario code to the first investigation agent.
    """
    scenario_code = state.get("scenario_code", "")
    return SCENARIO_ROUTING.get(scenario_code, "investigator")


# -----------------------------
# Action Node
# -----------------------------
def action_node(state: AlertState) -> AlertState:
    execute_action(state)
    return state


# -----------------------------
# Graph Builder
# -----------------------------
def build_graph():
    graph = StateGraph(AlertState)

    # Nodes
    graph.add_node("orchestrator", orchestrator)
    graph.add_node("investigator", investigator_agent)
    graph.add_node("context", context_agent)
    graph.add_node("adjudicator", adjudicator_agent)
    graph.add_node("action", action_node)

    # Entry
    graph.set_entry_point("orchestrator")

    # 🔥 CONDITIONAL ROUTING FROM ORCHESTRATOR
    graph.add_conditional_edges(
        "orchestrator",
        route_by_scenario,
        {
            "investigator": "investigator",
            "context": "context",
        },
    )

    # Converging flow
    graph.add_edge("investigator", "context")
    graph.add_edge("context", "adjudicator")
    graph.add_edge("adjudicator", "action")
    graph.add_edge("action", END)

    return graph.compile()
