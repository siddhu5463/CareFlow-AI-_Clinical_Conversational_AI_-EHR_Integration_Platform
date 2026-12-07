"""Langfuse tracing. No-op when keys are not set."""
import os

try:
    from langfuse import Langfuse
    lf = Langfuse() if os.getenv("LANGFUSE_SECRET_KEY") else None
except Exception:
    lf = None


def trace(name: str, input: dict, output: dict):
    if lf:
        lf.trace(name=name, input=input, output=output)
