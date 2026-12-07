# API

## POST /chat
Request: `{"message": "Where is my order 1234?", "customer_id": "c1"}`

Response: `{"intent": "order_tracking", "response": "...", "tool_calls": [...], "escalated": false}`

## GET /health
Returns `{"status": "ok"}`.
