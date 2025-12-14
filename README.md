# Agentic Alert Resolution System (AARS)

A multi-agent system designed to automatically investigate and resolve banking transaction monitoring alerts using an agentic architecture with conditional reasoning based on Standard Operating Procedures (SOPs).

## Overview

The Agentic Alert Resolution System (AARS) demonstrates a working model of an automated alert investigation system for banking compliance. It uses a **Hub and Spokes** architecture where specialized agents collaborate to investigate alerts, gather contextual information, apply business rules, and execute resolution actions.

## Architecture

### Hub and Spokes Pattern

- **Orchestrator Agent (Hub)**: Routes alerts to appropriate investigation agents based on scenario type
- **Investigator Agent (Spoke)**: Performs database queries for historical transaction data
- **Context Gatherer Agent (Spoke)**: Retrieves KYC profiles, sanctions data, and contextual information
- **Adjudicator Agent (Spoke)**: Applies SOP-based reasoning to make resolution decisions
- **Action Execution Module (AEM)**: Executes the adjudicated decision (RFI, IVR, SAR Prep, Block)

### System Flow

```
Alert Input → Orchestrator → [Investigator | Context Gatherer] → Context Gatherer → Adjudicator → Action Executor → Resolution
```

## Features

- ✅ Multi-agent architecture with clear separation of concerns
- ✅ Scenario-based routing for efficient investigation
- ✅ SOP-based decision making with auditable rationale
- ✅ Simulated tool integration (DB queries, KYC lookups, sanctions checks)
- ✅ Action execution simulation (RFI, IVR, SAR Prep, Block)
- ✅ Support for 5 distinct alert types
- ✅ Comprehensive logging and audit trail

## Installation

### Prerequisites

- Python >= 3.11
- pip or uv package manager

### Setup

1. Clone or navigate to the project directory:
```bash
cd agentic-alert-resolution
```

2. Install dependencies:
```bash
pip install -e .
```

Or using uv:
```bash
uv pip install -e .
```

### Dependencies

- `langchain>=1.1.3` - Agent framework
- `langgraph>=1.0.5` - Graph-based agent orchestration
- `pydantic>=2.12.5` - Data validation
- `rich>=14.2.0` - Enhanced terminal output

## Usage

### Running the System

Process all 5 alert scenarios:

```bash
python -m aars.main
```

Or:

```bash
python aars/main.py
```

### Example Output

```
================================================================================
AGENTIC ALERT RESOLUTION SYSTEM (AARS)
================================================================================

================================================================================
Processing Alert: A-001 - Velocity Spike (Layering): 5+ transactions exceeding $5,000 within 48 hours
================================================================================
[Orchestrator] Alert A-001 | Scenario: VELOCITY_SPIKE | Subject: CUST-101
[Orchestrator] Routing to investigation sequence...
[INVESTIGATOR] DB Query: Historical Transaction Lookback (90 days)
[INVESTIGATOR] Historical Max Transaction: $1,200.00
[CONTEXT] KYC Query: Customer's Declared Income/Source of Funds
[CONTEXT] Income: $50,000.00

[ADJUDICATOR] Applying SOP rules for Alert A-001...
[ADJUDICATOR] Decision: ESCALATE_FOR_SAR
[ADJUDICATOR] Rationale: No prior high velocity history detected. Unusual velocity spike with no known business pattern.

--- ACTION_EXECUTION_MODULE ---
Action Executed: SAR Preparer Module Activated.
Case A-001 pre-populated and routed to Human Queue.

--- FINAL DECISION ---
Alert ID   : A-001
Decision   : ESCALATE_FOR_SAR
Rationale  : No prior high velocity history detected. Unusual velocity spike with no known business pattern.
Confidence : 0.85
```

## Alert Scenarios

The system handles 5 distinct alert types:

### A-001: Velocity Spike (Layering)
- **Trigger**: 5+ transactions exceeding $5,000 within 48 hours, with large inbound credit 2 hours prior
- **Investigation**: Historical transaction lookback (90 days), income verification
- **Resolution**: Escalate if no prior high velocity; Close if aligns with business cycle

### A-002: Below-Threshold Structuring
- **Trigger**: 3 cash deposits between $9,000-$9,900 in 7 days
- **Investigation**: Linked accounts check, geographic proximity analysis
- **Resolution**: Escalate if aggregate >$28k; RFI if geographically diverse; Close if legitimate

### A-003: KYC Inconsistency
- **Trigger**: Individual profile sending $20,000 wire to Precious Metals Trading MCC
- **Investigation**: KYC occupation/employer, adverse media search
- **Resolution**: Close if occupation matches (Jeweler/Trader); Escalate if mismatch (Teacher/Student)

### A-004: Sanctions List Hit
- **Trigger**: Transaction counterparty name fuzzy match (80% similarity) to sanctions watchlist
- **Investigation**: Sanctions list lookup, counterparty historical relationship, banking jurisdiction
- **Resolution**: Block & Escalate if true match or high-risk jurisdiction; Close if false positive

### A-005: Dormant Account Activation
- **Trigger**: Account dormant 12+ months receives $15,000 wire followed by large ATM withdrawal
- **Investigation**: KYC profile age & risk rating, withdrawal pattern analysis
- **Resolution**: RFI if low risk; Escalate if high risk with international withdrawal

## Agent Descriptions

### Orchestrator Agent
- **Role**: Hub that routes alerts to appropriate investigation sequence
- **Function**: Analyzes scenario code and determines which agent should start the investigation
- **Output**: Routes to Investigator or Context Gatherer based on alert type

### Investigator Agent
- **Role**: Database query specialist
- **Tools**: 
  - Historical Transaction Lookback (90 days)
  - Linked Accounts Check
  - Counterparty Historical Relationship
  - Account Activity Pattern Analysis
- **Output**: Populates `findings` with transaction-related data

### Context Gatherer Agent
- **Role**: Contextual information specialist
- **Tools**:
  - KYC Profile Query (Income, Occupation, Risk Rating)
  - Sanctions List Lookup
  - Adverse Media Search (OSINT)
  - Geographic/Branch Proximity
- **Output**: Populates `kyc` profile and contextual `findings`

### Adjudicator Agent
- **Role**: Decision-making specialist
- **Function**: Applies SOP-based conditional logic to findings
- **Input**: Findings from Investigator and Context Gatherer
- **Output**: Decision, Rationale, Confidence score
- **Decisions**: `ESCALATE_FOR_SAR`, `CLOSE_FALSE_POSITIVE`, `REQUEST_INFORMATION`, `BLOCK_AND_ESCALATE`

### Action Execution Module (AEM)
- **Role**: Executes adjudicated decisions
- **Actions**:
  - **RFI (Request for Information)**: Email or IVR call to customer
  - **SAR Prep**: Activates SAR preparer module, routes to human queue
  - **Block & Escalate**: Blocks transaction and initiates SAR prep
  - **Close False Positive**: Closes alert with rationale

## Project Structure

```
agentic-alert-resolution/
├── aars/
│   ├── __init__.py
│   ├── main.py                 # Entry point - processes all alert scenarios
│   ├── state.py                # AlertState TypedDict definition
│   ├── graph.py                # LangGraph workflow definition
│   ├── agents/
│   │   ├── orchestrator.py     # Hub agent - routing logic
│   │   ├── investigator.py     # DB query agent
│   │   ├── context_gatherer.py # Context/KYC agent
│   │   └── adjudicator.py      # Decision-making agent
│   ├── tools/
│   │   └── action_executor.py  # Action Execution Module
│   ├── data/
│   │   └── mock_db.py          # Mock databases (KYC, Transactions, Sanctions)
│   ├── core/
│   │   ├── decisions.py        # Decision enum definitions
│   │   └── sops.py             # SOP definitions
│   └── configs/
│       └── sop_rules.py        # SOP rule configurations
├── pyproject.toml              # Project configuration
└── README.md                   # This file
```

## Decision Types

The system can produce the following resolution decisions:

- **`ESCALATE_FOR_SAR`**: Alert requires Suspicious Activity Report preparation
- **`CLOSE_FALSE_POSITIVE`**: Alert is a false positive, can be closed
- **`REQUEST_INFORMATION`**: Requires customer information via RFI (Email/IVR)
- **`BLOCK_AND_ESCALATE`**: Transaction blocked and SAR prep initiated

## Data Simulation

The system uses mock databases to simulate real-world data sources:

- **KYC_DB**: Customer KYC profiles (income, occupation, risk rating, profile age)
- **TRANSACTION_DB**: Historical transaction data (max transactions, linked accounts, withdrawal patterns)
- **SANCTIONS_DB**: Sanctions watchlist with entity matching

## SOP-Based Reasoning

Each alert type follows specific Standard Operating Procedures:

1. **Data Gathering**: Investigator and Context Gatherer collect required data
2. **Conditional Logic**: Adjudicator applies if/then/else rules based on findings
3. **Decision Output**: Structured JSON with recommendation, rationale, and confidence
4. **Action Execution**: AEM executes the appropriate action with auditable output

## Development

### Adding New Alert Types

1. Add alert scenario to `ALERT_SCENARIOS` in `aars/main.py`
2. Add routing logic in `aars/graph.py` (`SCENARIO_ROUTING`)
3. Implement investigation logic in `investigator.py` and `context_gatherer.py`
4. Add SOP logic in `adjudicator.py`
5. Add mock data in `aars/data/mock_db.py`

### Extending Agents

Agents are modular and can be extended:
- Add new tools/queries to Investigator or Context Gatherer
- Add new decision logic to Adjudicator
- Add new action types to Action Executor

---

