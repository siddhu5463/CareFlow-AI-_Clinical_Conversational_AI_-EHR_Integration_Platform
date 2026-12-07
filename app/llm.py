"""LLM wrapper. Stubbed with keyword rules so the demo runs offline."""
INTENTS = {
    "order_tracking": ["order", "shipping", "track", "delivery"],
    "refund": ["refund", "return", "money back"],
    "scheduling": ["appointment", "schedule", "book", "reschedule"],
    "escalation": ["human", "agent", "manager", "complaint"],
}


def classify(text: str) -> str:
    t = text.lower()
    for intent, words in INTENTS.items():
        if any(w in t for w in words):
            return intent
    return "support"


def generate(prompt: str, context: list[str]) -> str:
    if not context:
        return "I'm not sure. Let me connect you with a specialist."
    return f"Based on our records: {context[0]}"
