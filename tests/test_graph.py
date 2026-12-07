from app.graph import graph


def test_order_routing():
    out = graph.invoke({"message": "track order 42"})
    assert out["intent"] == "order_tracking"


def test_escalation():
    assert graph.invoke({"message": "I need a human"})["escalated"]
