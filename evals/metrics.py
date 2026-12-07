def tool_selection(expected: list[str], actual: list[dict]) -> float:
    got = [c["tool"] for c in actual]
    return 1.0 if got == expected else 0.0


def task_completion(out: dict) -> float:
    return 1.0 if out.get("response") else 0.0


def hallucination(out: dict) -> float:
    """1.0 = grounded. Response must cite retrieved context when context exists."""
    ctx = out.get("context")
    if not ctx:
        return 1.0
    return 1.0 if any(c in out["response"] for c in ctx) else 0.0


def response_quality(out: dict) -> float:
    r = out.get("response", "")
    return 1.0 if 10 < len(r) < 500 else 0.0
