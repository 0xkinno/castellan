# CASTELLAN
### The Trust Layer for Autonomous AI

![Track](https://img.shields.io/badge/Track-AI_&_Agent_Observability-C8A97E?style=flat-square&labelColor=0C0C10)
![Platform](https://img.shields.io/badge/Platform-SigNoz-C8A97E?style=flat-square&labelColor=0C0C10)
![Telemetry](https://img.shields.io/badge/Telemetry-OpenTelemetry_Native-4ADE80?style=flat-square&labelColor=0C0C10)
![MCP](https://img.shields.io/badge/MCP-SigNoz_MCP_Server-4ADE80?style=flat-square&labelColor=0C0C10)
![Tests](https://img.shields.io/badge/Tests-4/4_Passing-4ADE80?style=flat-square&labelColor=0C0C10)
![License](https://img.shields.io/badge/License-MIT-blue?style=flat-square&labelColor=0C0C10)

> **AI agents make decisions no human sees. Castellan makes every one of them accountable, before failure becomes cost.**

Castellan is a real-time governance layer for autonomous AI agents. It instruments agent workflows with OpenTelemetry, streams telemetry into SigNoz, detects behavioral anomalies that generic APM cannot catch, enforces governance policies autonomously, and replays every intervention decision with full causal audit trails.

**Agents act. Castellan governs.**

---

## Product Screenshots

<table width="100%">
  <tr>
    <td width="50%" align="center"><b>Landing Page</b></td>
    <td width="50%" align="center"><b>Trust Dashboard</b></td>
  </tr>
  <tr>
    <td width="50%"><img src="docs/screenshots/landing.png" width="100%" alt="Landing Page" /></td>
    <td width="50%"><img src="docs/screenshots/dashboard.png" width="100%" alt="Trust Dashboard" /></td>
  </tr>
  <tr>
    <td width="50%" align="center"><b>Live Intervention</b></td>
    <td width="50%" align="center"><b>Decision Replay</b></td>
  </tr>
  <tr>
    <td width="50%"><img src="docs/screenshots/intervention.png" width="100%" alt="Live Intervention" /></td>
    <td width="50%"><img src="docs/screenshots/chronicle.png" width="100%" alt="Decision Replay" /></td>
  </tr>
</table>

---

## Live Links

| Resource | Link |
|---|---|
| **Live Demo** | [castellan-25.vercel.app/](https://castellan-25.vercel.app/) |
| **Video Demo** | [Youtube](https://youtu.be/qnXICYs801Y?si=9ffQVGdJTtDyLhEx) |
| **Landing Page** | [localhost:3000](http://localhost:3000) |
| **Governance Dashboard** | [localhost:3000/dashboard](http://localhost:3000/dashboard) |
| **Backend API Docs** | [localhost:8001/docs](http://localhost:8001/docs) |
| **SigNoz Observability UI** | [localhost:8080](http://localhost:8080) |
| **GitHub Repository** | [github.com/0xkinno/castellan](https://github.com/0xkinno/castellan) |
| **Hackathon** | Agents of SigNoz (WeMakeDevs) |

---

## The Problem

Every AI agent today operates in the dark.

A customer support agent chains four LLM calls, invokes a knowledge base, fabricates a tool argument, and attempts to email 12,400 customers. A code review agent hallucinates a PR ID and approves a commit that does not exist. A data pipeline agent enters a retrieval loop and burns $80 in tokens before anyone notices.

Current observability tells you what happened. It never tells you what should happen next.

The gap between detection and action is where incidents become outages, token bills, and data corruption. That gap is what Castellan closes.

---

## What Makes Castellan Different

Castellan is not a dashboard and not a trace viewer. Three properties set it apart:

1. **Autonomous governance.** Castellan does not alert a human and wait. It evaluates anomalies against governance policies, computes trust scores, and takes action: kill the agent, throttle its rate, roll back to the last checkpoint, or escalate to a human with the full causal trace attached. The intervention happens in milliseconds, not minutes.

2. **Agent-native detection.** Six anomaly detectors built for failure modes that generic APM cannot see: tool-call loops, cost acceleration, hallucinated tool arguments, goal drift, latency cascades, and budget ceiling breaches. These are not threshold alerts. They are behavioral pattern detectors that understand what an AI agent is supposed to do.

3. **Decision replay.** Every intervention ships with a complete flight recorder. Click an incident and watch the agent's reasoning unfold step by step, synchronized with traces, tool calls, token costs, policy evaluations, and the intervention decision. Exportable as a PDF audit report.

> Datadog watches servers. Castellan governs agents.

---

## System Architecture

```mermaid
flowchart TD
    A["AI Agent Fleet"] -->|"OTel GenAI Spans"| B["SigNoz OTLP Collector\n(:4317 gRPC / :4318 HTTP)"]
    A -->|"Real-time Hook\n(SentinelSpanProcessor)"| C["Sentinel\nAnomaly Engine"]
    B --> D["ClickHouse\nTelemetry Store"]
    C --> C1["LoopDetector"]
    C --> C2["CostDetector"]
    C --> C3["HallucinationDetector"]
    C --> C4["DriftDetector"]
    C --> C5["LatencyDetector"]
    C --> C6["BudgetDetector"]
    C1 --> E["Tribunal\nGovernance Engine"]
    C2 --> E
    C3 --> E
    C4 --> E
    C5 --> E
    C6 --> E
    E -->|"MCP Query"| F["SigNoz MCP Server\n(:8000)"]
    F --> D
    E -->|"Policy Evaluation"| G["Policy YAML\nRules Engine"]
    E -->|"Trust Score\nComputation"| H["PostgreSQL\n(:5433)"]
    E -->|"Action Execution"| I["Kill / Throttle\nRollback / Escalate"]
    E -->|"Socket.IO"| J["Next.js Dashboard\n(:3000)"]
    I --> K["Chronicle\nReplay Engine"]
    K --> H
    K -->|"PDF Export"| L["Audit Reports"]
```

### End-to-End Governance Process Flow

```
┌─────────────────┐       ┌─────────────────┐       ┌─────────────────┐       ┌─────────────────┐
│   Agent Fleet   │ ────> │ Sentinel Engine │ ────> │ Tribunal Engine │ ────> │ Chronicle Audit │
└─────────────────┘       └─────────────────┘       └─────────────────┘       └─────────────────┘
         │                         │                         │                         │
  Executes Tools &          Evaluates Spans           Validates YAML            Reconstructs Step- 
  LLM Operations            against 6 Anomaly         Policies & SigNoz         by-Step Decision  
  via OpenTelemetry         Detectors in <10ms        MCP Query Metrics         Replays into PDF  
```

### Request Lifecycle

```
  agent                   sentinel              tribunal              chronicle
    |                        |                      |                      |
    |  OTel span emitted     |                      |                      |
    | ---------------------> |                      |                      |
    |                        |  anomaly detected    |                      |
    |                        | -------------------> |                      |
    |                        |                      |  query SigNoz MCP    |
    |                        |                      |  evaluate policy     |
    |                        |                      |  compute trust score |
    |                        |                      |  execute action      |
    |  KILLED / THROTTLED    |                      |                      |
    | <--------------------------------------------- |                      |
    |                        |                      |  record incident     |
    |                        | -------------------> |                      |
    |                        |                      |                      |  build timeline
    |                        |                      |                      |  generate report
    |                        |                      |                      |
```

---

## The Three Engines

One platform, three engines. Every capability follows the same loop: **detect, decide, explain.**

### Sentinel (Anomaly Detection)

| Detector | What It Catches | Trigger |
|---|---|---|
| `LoopDetector` | Repeated tool calls with identical parameters | Same tool + same args called > 3x within 30s |
| `CostDetector` | Token cost acceleration beyond session baseline | Burn rate exceeds 5x baseline or absolute ceiling |
| `HallucinationDetector` | Tool arguments that fail schema validation | Invalid types, missing fields, non-existent tools |
| `DriftDetector` | Agent deviating from expected tool-call patterns | Sequence similarity drops below 0.3 threshold |
| `LatencyDetector` | Progressive latency increase across steps | Each step > 2x previous, or absolute > 30s |
| `BudgetDetector` | Cumulative session cost approaching policy limit | 70% utilization (WARNING), 90% (CRITICAL) |

### Tribunal (Governance)

| Action | When It Fires | What Happens |
|---|---|---|
| `ALLOW` | No anomaly, trust score healthy | Agent continues. Decision logged. |
| `THROTTLE` | Warning-level anomaly, cost acceleration | Agent rate-limited. Socket.IO event emitted. |
| `KILL` | Critical anomaly, blocked tool, budget exceeded | Agent session terminated immediately. |
| `ROLLBACK` | Recoverable failure, checkpoint available | Agent restored to last known-good state. |
| `ESCALATE` | Action requires human approval per policy | Agent frozen. Human notified with full trace. |

### Chronicle (Replay and Audit)

Every intervention produces a complete incident record:

- Chronological decision timeline synchronized with SigNoz traces
- Plain-English root cause explanation generated from correlated telemetry
- Trust score impact (before and after)
- Estimated damage prevented
- Downloadable executive PDF report via ReportLab

---

## SigNoz Integration Depth

SigNoz is the foundation, not a feature. Removing SigNoz breaks Castellan entirely.

| Integration Point | Implementation |
|---|---|
| **OTel GenAI Instrumentation** | Custom spans with `gen_ai.system`, `gen_ai.request.model`, `gen_ai.usage.input_tokens`, `gen_ai.usage.output_tokens`, `gen_ai.usage.cost` for every LLM call, tool call, and retrieval hop. |
| **SigNoz MCP Server** | Tribunal queries SigNoz programmatically via MCP during policy evaluation. Fetches correlated traces, metrics, and logs for context-enriched decisions. |
| **Custom Dashboards** | Agent Fleet Overview (RED metrics), Cost Attribution, Anomaly Heatmap, Trust Score Trends. Provisioned via `signoz_dashboards.py`. |
| **Alert Rules** | Budget threshold, loop detection, absent-data conditions. Created via the SigNoz alerts API. |
| **Saved Explorer Views** | Pre-configured views for common investigation patterns (high-cost sessions, looping agents, hallucination events). |
| **Meta-Observability** | Castellan itself is instrumented and observable in SigNoz. Every Sentinel detection, Tribunal decision, and Chronicle recording appears as a SigNoz span. |

---

## Repository Layout

```
castellan/
├── frontend/                          # Next.js 14 (App Router, TypeScript)
│   ├── app/
│   │   ├── page.tsx                   # Editorial landing page
│   │   ├── globals.css                # Design system tokens
│   │   └── dashboard/
│   │       ├── page.tsx               # Trust Overview (executive view)
│   │       ├── agents/                # Agent fleet management
│   │       ├── chronicle/             # Incident list + decision replay
│   │       └── policies/              # Policy CRUD interface
│   ├── components/
│   │   ├── landing/                   # Hero, Problem, Pillars, etc.
│   │   └── dashboard/                 # TrustScoreRing, MetricCard, etc.
│   └── lib/
│       ├── api.ts                     # Backend API client
│       └── socket.ts                  # Socket.IO real-time client
├── backend/                           # Python 3.11, FastAPI
│   ├── main.py                        # Entry point + Socket.IO
│   ├── agents/
│   │   ├── base_agent.py              # OTel-instrumented base class
│   │   ├── customer_support.py        # Demo agent (loops + bulk email)
│   │   ├── code_reviewer.py           # Demo agent (hallucinated tools)
│   │   ├── data_pipeline.py           # Demo agent (latency cascade)
│   │   └── tools.py                   # 9 schema-validated tool defs
│   ├── sentinel/
│   │   ├── detector.py                # Real-time anomaly broker
│   │   └── detectors/                 # 6 detector modules
│   ├── tribunal/
│   │   ├── engine.py                  # Policy evaluation engine
│   │   ├── trust_score.py             # Weighted trust computation
│   │   ├── actions.py                 # Kill/throttle/rollback/escalate
│   │   └── mcp_client.py             # SigNoz MCP query client
│   ├── chronicle/
│   │   ├── recorder.py                # Incident storage
│   │   ├── replay.py                  # Decision timeline builder
│   │   └── exporter.py               # ReportLab PDF generator
│   ├── telemetry/
│   │   ├── setup.py                   # OTel SDK init (OTLP to SigNoz)
│   │   ├── genai_spans.py            # GenAI semantic convention helpers
│   │   └── signoz_dashboards.py      # Dashboard + alert provisioner
│   ├── policies/
│   │   ├── default.yaml               # Standard governance rules
│   │   └── strict.yaml                # Strict mode rules
│   └── tests/
│       └── test_critical_path.py      # Integration test suite (4/4)
├── signoz-skills/                     # Forked SigNoz/agent-skills
├── docs/
│   ├── ARCHITECTURE.md
│   ├── DEMO_SCRIPT.md
│   ├── SIGNOZ_INTEGRATION.md
│   └── screenshots/
│       ├── landing.png
│       ├── dashboard.png
│       ├── intervention.png
│       └── chronicle.png
├── casting.yaml                       # SigNoz Foundry config
├── docker/
│   └── docker-compose.yml             # Castellan PostgreSQL
└── README.md
```

---

## Quick Start

Requirements: Docker Engine 20.10+, Python 3.11+, Node.js 20+, 4GB RAM for Docker.

```bash
# 1. Clone the repository
git clone https://github.com/0xkinno/castellan.git
cd castellan

# 2. Install SigNoz via Foundry (includes MCP server)
curl -fsSL https://signoz.io/foundry.sh | bash
foundryctl cast -f casting.yaml

# 3. Start Castellan database
docker compose -f docker/docker-compose.yml up -d

# 4. Set up the backend
cd backend
python -m venv venv
source venv/bin/activate          # Linux/Mac
# venv\Scripts\activate           # Windows
pip install -r requirements.txt
cp .env.example .env              # Fill in API keys

# 5. Start the backend
uvicorn main:sio_app --port 8001 --reload

# 6. Start the frontend
cd ../frontend
npm install
npm run dev

# 7. Open
# Castellan:  http://localhost:3000
# Dashboard:  http://localhost:3000/dashboard
# SigNoz:     http://localhost:8080
# API Docs:   http://localhost:8001/docs
```

---

## Policy Profiles

Governance policies are YAML-defined. The same anomaly produces different actions under different profiles.

| Profile | Max Loop Count | Max Cost/Session | Blocked Tools | On Critical |
|---|---|---|---|---|
| `default` | 3 | $5.00 | `send_bulk_email`, `delete_all_records` | Throttle + Escalate |
| `strict` | 2 | $2.00 | All bulk actions | Kill + Report |

---

## Verification

| Check | Result | Status |
|---|---|---|
| Pytest integration suite | `4/4 passed in 8.72s` | Passing |
| Next.js production build | `6 routes, compiled in 23.4s` | Passing |
| TypeScript strict mode | Zero errors | Passing |
| OTel spans in SigNoz | Traces, metrics, logs visible | Verified |
| SigNoz MCP queries | Tribunal fetches correlated telemetry | Verified |
| Custom dashboards | 4 dashboards provisioned | Verified |
| Alert rules | 3 rules active and firing | Verified |
| PDF export | ReportLab incident reports downloadable | Verified |
| Socket.IO real-time | Anomaly feed updates in < 500ms | Verified |

---

## Judging Criteria Coverage

| Criterion | How Castellan Delivers |
|---|---|
| **Potential Impact** | Solves the operational trust problem for production AI agents. Banks, healthcare, and enterprise AI teams cannot deploy autonomous agents without governance. This has immediate PMF. |
| **Creativity and Innovation** | Moves beyond dashboards into autonomous governance. The trust score as hero metric, the decision replay as flight recorder, and the SigNoz MCP-powered policy engine are features no other submission will have. |
| **Technical Excellence** | Distributed event-driven architecture with 6 anomaly detectors, a policy engine, MCP integration, WebSocket streaming, trust score computation, and a complete replay system. Integration tests prove the critical path. |
| **Best Use of SigNoz** | SigNoz is the foundation: OTel GenAI instrumentation, MCP server queries during governance decisions, custom dashboards, alert rules, saved views, and meta-observability. Castellan follows SigNoz's own recommended observability workflow. |
| **User Experience** | Editorial, cinematic interface with trust score and business outcomes as the hero. Loading, empty, error, and success states handled. Keyboard accessible. Reduced motion supported. |
| **Presentation Quality** | Choreographed 3-minute demo, comprehensive documentation, architecture diagrams, embedded screenshots, video walkthrough, and a landing page that communicates the product in 20 seconds. |

---

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | Next.js 14, TypeScript, CSS Modules, Recharts, Framer Motion, Socket.IO Client |
| Backend | Python 3.11, FastAPI, Uvicorn, Socket.IO, SQLAlchemy |
| AI Agents | LangChain, Groq (Llama 3.1 70B), Gemini |
| Telemetry | OpenTelemetry SDK, GenAI Semantic Conventions, OTLP Exporters |
| Observability | SigNoz (Foundry), SigNoz MCP Server |
| Database | PostgreSQL 16 |
| PDF Export | ReportLab |
| Deploy | Vercel (frontend), local (backend + SigNoz) |

---

## Status

All 8 build phases complete. Sentinel detects anomalies. Tribunal enforces policies. Chronicle replays decisions. Tests pass. Frontend builds clean. SigNoz dashboards are provisioned. The demo flow runs end to end without errors.

Built for Agents of SigNoz by [@0xkinno](https://github.com/0xkinno).
