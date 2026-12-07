"""LangGraph orchestrator: classify -> plan -> route -> agent -> (retry|escalate) -> END."""
from langgraph.graph import StateGraph, END

from app.state import AgentState
from app.llm import classify
from app.agents import support, order, refund, scheduling, escalation

MAX_RETRIES = 2


def classify_intent(state: AgentState) -> AgentState:
    return {"intent": classify(state["message"]), "retries": 0}


def plan_task(state: AgentState) -> AgentState:
    plans = {
        "order_tracking": ["lookup_order", "respond"],
        "refund": ["lookup_order", "check_policy", "create_refund", "respond"],
        "scheduling": ["get_slots", "book", "respond"],
        "support": ["retrieve_kb", "respond"],
        "escalation": ["handoff"],
    }
    return {"plan": plans[state["intent"]]}


def route(state: AgentState) -> str:
    return state["intent"]


def check(state: AgentState) -> str:
    if state.get("escalated"):
        return "done"
    if not state.get("response") and state.get("retries", 0) < MAX_RETRIES:
        return "retry"
    if not state.get("response"):
        return "escalate"
    return "done"


def build_graph():
    g = StateGraph(AgentState)
    g.add_node("classify", classify_intent)
    g.add_node("plan", plan_task)
    g.add_node("support", support.run)
    g.add_node("order_tracking", order.run)
    g.add_node("refund", refund.run)
    g.add_node("scheduling", scheduling.run)
    g.add_node("escalation", escalation.run)
    g.set_entry_point("classify")
    g.add_edge("classify", "plan")
    g.add_conditional_edges("plan", route, {k: k for k in
                            ["support", "order_tracking", "refund", "scheduling", "escalation"]})
    for node in ["support", "order_tracking", "refund", "scheduling"]:
        g.add_conditional_edges(node, check, {"retry": node, "escalate": "escalation", "done": END})
    g.add_edge("escalation", END)
    return g.compile()


graph = build_graph()
