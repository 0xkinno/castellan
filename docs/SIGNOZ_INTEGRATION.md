# SigNoz & OpenTelemetry Integration Guide

Castellan is built natively on top of the SigNoz telemetry stack.

## 1. Endpoints & Ports

| Service | Port | Protocol | Purpose |
|---|---|---|---|
| SigNoz UI | `8080` | HTTP | Web UI dashboard & explorer |
| SigNoz MCP Server | `8000` | HTTP / JSON-RPC | Model Context Protocol endpoints |
| OTLP Collector gRPC | `4317` | gRPC | High-performance trace/metric ingestion |
| OTLP Collector HTTP | `4318` | HTTP | HTTP trace/metric ingestion |
| Castellan Database | `5433` | PostgreSQL | Agent state, anomalies, & incident replays |
| Castellan Backend | `8001` | FastAPI / Socket.IO | Governance REST API & WebSocket feeds |

---

## 2. OpenTelemetry Semantic Conventions

Castellan records GenAI telemetry attributes on every span according to emerging OTel conventions:

- `gen_ai.system`: Provider (`groq`, `google`, `openai`, `mock`)
- `gen_ai.request.model`: Model name (`llama-3.1-70b-versatile`, `gemini-1.5-flash`)
- `gen_ai.usage.prompt_tokens`: Input token count
- `gen_ai.usage.completion_tokens`: Output token count
- `gen_ai.usage.total_tokens`: Cumulative token count
- `gen_ai.response.cost`: Calculated token cost in USD
- `gen_ai.tool.name`: Tool identifier (`search_faq`, `fetch_pr_diff`, etc.)
- `gen_ai.tool.parameters`: JSON stringified tool input parameters

---

## 3. Real-Time Span Interception (`SentinelSpanProcessor`)

In `backend/telemetry/setup.py`, Castellan mounts a custom `SpanProcessor`:

```python
class SentinelSpanProcessor(SpanProcessor):
    def on_end(self, span):
        # Extracts span attributes, trace_id, span_id, duration
        # Pushes thread-safely to asyncio sentinel_queue for real-time detection
```

This ensures zero-latency anomaly detection before spans are batched to ClickHouse.
