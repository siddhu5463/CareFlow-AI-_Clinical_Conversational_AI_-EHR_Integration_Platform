from typing import TypedDict, Optional


class AgentState(TypedDict, total=False):
    message: str
    customer_id: Optional[str]
    intent: str
    plan: list[str]
    tool_calls: list[dict]
    context: list[str]
    response: str
    retries: int
    escalated: bool
