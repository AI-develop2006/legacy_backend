from typing import TypedDict, Optional
from langgraph.graph import StateGraph, END
from app.agents.nodes.sense_news import sense_disruptions_node
from app.agents.nodes.act_sidecar import act_erp_node
from app.services.rag_Service import rag_service
from app.services.margin_service import margin_service

class AgentState(TypedDict):
    user_input_new_cost: float
    user_input_logistics: str
    current_crisis: dict
    penalty_credit: float
    analysis_result: dict
    status: str

def reason_contract_node(state: AgentState):
    penalty = rag_service.get_penalty_from_contract()
    return {"penalty_credit": penalty}

def calculate_recovery_node(state: AgentState):
    # This now runs your Split-Shipment logic + Standard logic
    result = margin_service.calculate_recovery_margin(
        revenue_per_unit=800, # Pulled from DB in real flow
        original_cost=150,    # Pulled from DB in real flow
        new_vendor_cost=state["user_input_new_cost"],
        logistics_type=state["user_input_logistics"],
        penalty_credit=state["penalty_credit"]
    )
    return {"analysis_result": result}

workflow = StateGraph(AgentState)
workflow.add_node("sense_news", sense_disruptions_node)
workflow.add_node("reason_contract", reason_contract_node)
workflow.add_node("calculate_recovery", calculate_recovery_node)
workflow.add_node("act_erp", act_erp_node)

workflow.set_entry_point("sense_news")
workflow.add_edge("sense_news", "reason_contract")
workflow.add_edge("reason_contract", "calculate_recovery")
workflow.add_edge("calculate_recovery", "act_erp")
workflow.add_edge("act_erp", END)

healer_agent = workflow.compile()