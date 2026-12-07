"""Developer testing lab: interactive REPL against the agent graph."""
from app.graph import graph

if __name__ == "__main__":
    while (msg := input("you> ")) not in {"exit", "quit"}:
        out = graph.invoke({"message": msg})
        print(f"[{out['intent']}] {out['response']}  tools={out.get('tool_calls', [])}")
