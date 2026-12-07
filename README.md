# CX Agent Studio – Reusable AI Agent Development & Evaluation Framework

A reusable multi-agent framework for customer service automation: support, order tracking, refunds, appointment scheduling, and human escalation.

**Stack:** Python, FastAPI, LangGraph, MCP, LLMs, RAG, PostgreSQL, Langfuse, Redis, Docker, AWS

> Status: reference implementation / demo. LLM and external calls are stubbed so it runs offline.

## Architecture

```
Client ──> FastAPI (/chat)
             │
             ▼
     LangGraph Orchestrator
   ┌─ classify_intent ─┐
   │   plan_task       │  shared AgentState (Redis-backed)
   ▼                   ▼
 support  order  refund  scheduling  ──> escalate (human)
   │        │       │        │
   ▼        ▼       ▼        ▼
  RAG    MCP tools (CRM, orders, profiles, calendar)
             │
        Langfuse tracing ──> Evaluation suites
```

## Features
- **Multi-agent orchestration** (`app/graph.py`): intent classification, task planning, shared state, conditional routing, retries, human escalation.
- **MCP servers** (`app/mcp_servers/`): CRM, customer profile, and order management tools exposed via structured tool calling.
- **API connectors** (`app/connectors/`): reusable base connector with retries and auth.
- **RAG pipeline** (`app/rag/`): embeddings, vector search (pgvector), reranking, grounded answers.
- **Evaluation** (`evals/`): tool selection, task completion, response quality, hallucination detection, workflow reliability; traces to Langfuse.
- **Templates & labs** (`templates/`, `labs/`): agent template and a testing lab for customization and debugging.

## Quickstart
```bash
cp .env.example .env
docker compose up --build
curl -X POST localhost:8000/chat -H 'Content-Type: application/json' -d '{"message":"Where is my order 1234?"}'
```

Run evals:
```bash
python -m evals.run_evals
```

## Layout
```
app/        FastAPI app, LangGraph graph, agents, MCP servers, RAG, connectors
evals/      evaluation datasets and metrics
templates/  reusable agent template
labs/       developer testing lab
docs/       API documentation
```
