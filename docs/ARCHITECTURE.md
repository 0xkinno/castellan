# Castellan — System Architecture & Data Flow

Castellan is structured as an event-driven, OpenTelemetry-first governance platform.

```
┌─────────────────────────────────────────────────────────────────────────┐
│                           CASTELLAN ARCHITECTURE                       │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────┐      OTel Spans       ┌──────────────────────────────┐
│  AI Agent Fleet │ ────────────────────> │  SigNoz OTLP Collector       │
│  (Customer,     │                       │  (:4317 gRPC / :4318 HTTP)   │
│   Code, Data)   │                       └──────────────┬───────────────┘
└────────┬────────┘                                      │
         │                                               ▼
         │ Real-time Hook                       ┌──────────────────┐
         │ (SentinelSpanProcessor)              │ ClickHouse Store │
         │                                      └──────────────────┘
         ▼
┌─────────────────────────────────────────────────────────────────────────┐
│ SENTINEL ANOMALY ENGINE                                                 │
│                                                                         │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐ │
│  │ LoopDetector │  │ CostDetector │  │ Hallucination│  │DriftDetector │ │
│  └──────────────┘  └──────────────┘  └──────────────┘  └──────────────┘ │
└────────────────────────────────────┬────────────────────────────────────┘
                                     │ Anomaly Dictionary
                                     ▼
┌─────────────────────────────────────────────────────────────────────────┐
│ TRIBUNAL GOVERNANCE ENGINE                                              │
│                                                                         │
│  1. Evaluates Policy YAML rules                                         │
│  2. Updates Agent Trust Score (PostgreSQL + History)                    │
│  3. Executes Action (KILL, THROTTLE, ROLLBACK, ESCALATE)                │
│  4. Emits Socket.IO events to Next.js Frontend                          │
└────────────────────────────────────┬────────────────────────────────────┘
                                     │ Incident Record
                                     ▼
┌─────────────────────────────────────────────────────────────────────────┐
│ CHRONICLE REPLAY ENGINE                                                 │
│                                                                         │
│  - Stores incident history in PostgreSQL (:5433)                        │
│  - Reconstructs chronological decision timelines                        │
│  - Generates downloadable ReportLab executive PDF reports                │
└─────────────────────────────────────────────────────────────────────────┘
```

## Database Schemas (PostgreSQL)

### 1. Agents (`agents`)
- `id` (UUID, Primary Key)
- `name` (String)
- `type` (String: customer_support, code_reviewer, data_pipeline)
- `status` (String: healthy, throttled, killed, paused)
- `trust_score` (Float, default 1.0)
- `total_cost` (Float, default 0.0)

### 2. Anomalies (`anomalies`)
- `id` (UUID, Primary Key)
- `session_id` (String)
- `agent_id` (UUID, Foreign Key)
- `detector` (String: loop, cost, hallucination, drift, latency, budget)
- `severity` (String: WARNING, CRITICAL)
- `title` & `description` (Text)
- `evidence` (JSONB)
- `recommended_action` (String: THROTTLE, KILL, ROLLBACK, ESCALATE)

### 3. Incidents (`incidents`)
- `id` (UUID, Primary Key)
- `session_id` (String)
- `anomaly_id` (UUID, Foreign Key)
- `action_taken` (String)
- `trust_before` & `trust_after` (Float)
- `root_cause` (Text)
- `damage_estimate` (Float)
- `timeline` (JSONB)
