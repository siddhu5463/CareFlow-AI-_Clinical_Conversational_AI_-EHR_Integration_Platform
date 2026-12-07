"""Run evaluation suite: python -m evals.run_evals"""
import json
from pathlib import Path

from app.graph import graph
from evals import metrics


def main():
    cases = json.loads((Path(__file__).parent / "dataset.json").read_text())
    scores = {"intent": 0, "tool_selection": 0, "task_completion": 0,
              "hallucination": 0, "response_quality": 0}
    for c in cases:
        out = graph.invoke({"message": c["message"]})
        scores["intent"] += out["intent"] == c["intent"]
        scores["tool_selection"] += metrics.tool_selection(c["tools"], out.get("tool_calls", []))
        scores["task_completion"] += metrics.task_completion(out)
        scores["hallucination"] += metrics.hallucination(out)
        scores["response_quality"] += metrics.response_quality(out)
    for k, v in scores.items():
        print(f"{k:18s} {v / len(cases):.2f}")


if __name__ == "__main__":
    main()
