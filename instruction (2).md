# CASTELLAN — Build Instruction for Antigravity Agent

## Mission

Build **Castellan**, the trust layer for autonomous AI, for the "Agents of SigNoz" hackathon by WeMakeDevs. Castellan detects anomalies in AI agent behavior, enforces governance policies, intervenes autonomously, and replays every decision with full audit trails. SigNoz is the telemetry backbone. This is a hackathon submission targeting Track 01 (AI & Agent Observability) with a $20,000 prize pool.

**Tagline:** Every Autonomous Decision, Accounted For.

**Deadline:** July 26, 2026.

---

## Critical Rules for the Agent

1. **No fake data, no mocked endpoints, no placeholder functions.** Every feature must work end to end. If a button exists, it does something real. If a metric is displayed, it comes from real telemetry data in SigNoz.
2. **No Tailwind default aesthetics.** No rounded-lg shadow-md bg-gray-800 cards. No generic SaaS layouts. The UI must feel editorial, cinematic, and handcrafted.
3. **No SVG placeholder illustrations.** Generate real images using AI image generation APIs or use high-quality sourced imagery. Every visual must feel commissioned.
4. **No AI slop in copy.** No "harness the power of," "revolutionize," "seamlessly," "cutting-edge," "leverage," "robust." Write like a human editor at Monocle magazine.
5. **Complete file replacements only.** Never produce partial snippets. Every file must be complete and runnable.
6. **Test after every phase.** Do not proceed to the next phase until the current one runs without errors.

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | Next.js 14 (App Router), TypeScript, CSS Modules (no Tailwind) |
| Backend | Python 3.11+, FastAPI, Uvicorn |
| AI Agents | LangChain (Python), OpenAI API (or Gemini API) |
| Telemetry | OpenTelemetry Python SDK, GenAI semantic conventions |
| Observability | SigNoz (self-hosted via Docker) |
| MCP | SigNoz MCP Server (for Tribunal queries) |
| Real-time | Socket.IO (Python server + Next.js client) |
| Database | PostgreSQL (via Docker) |
| Image Generation | Gemini Imagen API or Stability AI API for hero/feature artwork |
| Containerization | Docker Compose |

---

## Repository Setup

```bash
# Create project root
mkdir castellan && cd castellan

# IMPORTANT: Fork the SigNoz agent-skills repo to your own GitHub account first,
# then clone YOUR fork so you have full read access to all skill files.
# The skills/ symlink at root points to plugins/signoz/skills/ — that's where all SKILL.md files live.
gh repo fork SigNoz/agent-skills --clone=true --remote=true
mv agent-skills signoz-skills

# Initialize monorepo structure
mkdir -p frontend backend docker docs assets
```

### Critical Skill Files You Must Read

The `signoz-skills/` repo contains skill files that teach you exactly how to use SigNoz APIs.
**Read these files BEFORE implementing the phase they correspond to.** Do not guess or invent SigNoz API calls.

| Phase | Read This File | Why |
|-------|---------------|-----|
| Phase 1 (SigNoz setup) | `signoz-skills/plugins/signoz/skills/signoz-mcp-setup/SKILL.md` | Exact MCP server config for Antigravity CLI |
| Phase 1 (SigNoz setup) | `signoz-skills/plugins/signoz/skills/signoz-mcp-setup/references/` (all files) | Endpoint mappings and client recipes |
| Phase 2 (Dashboards) | `signoz-skills/plugins/signoz/skills/signoz-creating-dashboards/SKILL.md` | How to create SigNoz dashboards via API/MCP |
| Phase 2 (Alerts) | `signoz-skills/plugins/signoz/skills/signoz-creating-alerts/SKILL.md` | How to create SigNoz alert rules |
| Phase 4 (MCP queries) | `signoz-skills/plugins/signoz/skills/signoz-generating-queries/SKILL.md` | How to query SigNoz for traces/metrics/logs |
| Phase 4 (MCP queries) | `signoz-skills/plugins/signoz/skills/signoz-writing-clickhouse-queries/SKILL.md` | ClickHouse SQL for SigNoz trace/log queries |
| Phase 4 (MCP queries) | `signoz-skills/plugins/signoz/skills/signoz-writing-clickhouse-queries/references/` (all files) | ClickHouse table schemas and query patterns |
| Phase 5 (Dashboards) | `signoz-skills/plugins/signoz/skills/signoz-explaining-dashboards/SKILL.md` | Understanding dashboard structure |
| Phase 5 (Dashboards) | `signoz-skills/plugins/signoz/skills/signoz-modifying-dashboards/SKILL.md` | Editing dashboards |
| Phase 8 (Docs) | `signoz-skills/plugins/signoz/skills/signoz-searching-docs/SKILL.md` | How to find answers in SigNoz docs |
| Any phase (Observability) | `signoz-skills/plugins/signoz/skills/signoz-setting-up-observability/SKILL.md` | Full observability setup workflow |
| Any phase (Views) | `signoz-skills/plugins/signoz/skills/signoz-managing-views/SKILL.md` | Saved Explorer views for logs/traces/metrics |

**Also install the SigNoz Antigravity plugin directly:**
```bash
agy plugin install https://github.com/SigNoz/agent-skills
agy plugin list   # confirm signoz is loaded
```
This gives you the `signoz` MCP server in Antigravity and all skills auto-loaded.

### Project Structure

```
castellan/
├── docker/
│   └── docker-compose.yml          # SigNoz + PostgreSQL + Backend
├── frontend/                        # Next.js 14 App
│   ├── app/
│   │   ├── layout.tsx               # Root layout with fonts
│   │   ├── page.tsx                 # Landing page
│   │   ├── globals.css              # Design system tokens
│   │   ├── dashboard/
│   │   │   ├── layout.tsx           # Dashboard shell with sidebar
│   │   │   ├── page.tsx             # Trust Overview (default)
│   │   │   ├── agents/
│   │   │   │   ├── page.tsx         # Agent fleet list
│   │   │   │   └── [id]/
│   │   │   │       └── page.tsx     # Individual agent detail
│   │   │   ├── chronicle/
│   │   │   │   ├── page.tsx         # Incident list
│   │   │   │   └── [id]/
│   │   │   │       └── page.tsx     # Decision replay view
│   │   │   ├── policies/
│   │   │   │   └── page.tsx         # Policy management
│   │   │   └── settings/
│   │   │       └── page.tsx         # SigNoz connection settings
│   │   └── components/
│   │       ├── landing/
│   │       │   ├── Hero.tsx
│   │       │   ├── Problem.tsx
│   │       │   ├── Intervention.tsx
│   │       │   ├── Pillars.tsx
│   │       │   ├── DashboardPreview.tsx
│   │       │   ├── SigNozIntegration.tsx
│   │       │   ├── Architecture.tsx
│   │       │   └── Footer.tsx
│   │       ├── dashboard/
│   │       │   ├── Sidebar.tsx
│   │       │   ├── TrustScoreRing.tsx
│   │       │   ├── MetricCard.tsx
│   │       │   ├── InterventionTimeline.tsx
│   │       │   ├── AgentFleetTable.tsx
│   │       │   ├── CostChart.tsx
│   │       │   ├── AnomalyFeed.tsx
│   │       │   ├── DecisionReplay.tsx
│   │       │   ├── PolicyEditor.tsx
│   │       │   └── LiveSpanStream.tsx
│   │       └── shared/
│   │           ├── Badge.tsx
│   │           ├── StatusDot.tsx
│   │           └── Tooltip.tsx
│   ├── lib/
│   │   ├── api.ts                   # Backend API client
│   │   ├── socket.ts                # Socket.IO client
│   │   └── types.ts                 # TypeScript interfaces
│   ├── public/
│   │   └── images/                  # Generated artwork
│   ├── next.config.js
│   ├── package.json
│   └── tsconfig.json
├── backend/
│   ├── main.py                      # FastAPI entry point
│   ├── config.py                    # Environment config
│   ├── database.py                  # PostgreSQL connection
│   ├── models.py                    # SQLAlchemy models
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── base_agent.py            # Instrumented base agent class
│   │   ├── customer_support.py      # Customer support agent
│   │   ├── code_reviewer.py         # Code review agent
│   │   ├── data_pipeline.py         # Data pipeline agent
│   │   └── tools.py                 # Agent tool definitions
│   ├── sentinel/
│   │   ├── __init__.py
│   │   ├── detector.py              # Anomaly detection engine
│   │   ├── detectors/
│   │   │   ├── loop_detector.py     # Repeated tool-call loop detection
│   │   │   ├── cost_detector.py     # Token cost acceleration
│   │   │   ├── hallucination_detector.py  # Invalid tool arguments
│   │   │   ├── drift_detector.py    # Goal drift detection
│   │   │   ├── latency_detector.py  # Latency cascade detection
│   │   │   └── budget_detector.py   # Budget ceiling breach
│   │   └── models.py               # Anomaly event models
│   ├── tribunal/
│   │   ├── __init__.py
│   │   ├── engine.py                # Policy evaluation engine
│   │   ├── policies.py              # Policy definitions + YAML loader
│   │   ├── trust_score.py           # Trust score computation
│   │   ├── actions.py               # Kill/throttle/rollback/escalate
│   │   └── mcp_client.py           # SigNoz MCP query client
│   ├── chronicle/
│   │   ├── __init__.py
│   │   ├── recorder.py              # Incident recording
│   │   ├── replay.py                # Decision replay builder
│   │   └── exporter.py             # PDF incident report export
│   ├── api/
│   │   ├── __init__.py
│   │   ├── routes_trust.py          # Trust score + overview endpoints
│   │   ├── routes_agents.py         # Agent fleet endpoints
│   │   ├── routes_chronicle.py      # Incident + replay endpoints
│   │   ├── routes_policies.py       # Policy CRUD endpoints
│   │   └── routes_ws.py            # WebSocket/Socket.IO events
│   ├── telemetry/
│   │   ├── __init__.py
│   │   ├── setup.py                 # OTel SDK configuration
│   │   ├── genai_spans.py          # GenAI semantic convention helpers
│   │   └── signoz_dashboards.py    # Dashboard + alert provisioning
│   ├── policies/
│   │   ├── default.yaml             # Default governance policies
│   │   └── strict.yaml              # Strict mode policies
│   ├── requirements.txt
│   └── Dockerfile
├── signoz-skills/                   # Cloned SigNoz/agent-skills repo
├── docs/
│   ├── README.md                    # Project README
│   ├── ARCHITECTURE.md              # System architecture document
│   ├── SIGNOZ_INTEGRATION.md        # SigNoz integration deep dive
│   ├── DEMO_SCRIPT.md               # Choreographed demo walkthrough
│   └── DEPLOYMENT.md                # Deployment guide
├── assets/
│   └── architecture-diagram.png     # Generated architecture diagram
└── README.md                        # Root README
```

---

## Design System

### Philosophy

Dark editorial. Think: a premium print magazine that went digital, not a SaaS dashboard. Every element earns its place. Whitespace is the primary design material. Typography carries the personality. Color is used with extreme restraint.

**Reference feel:** Darker, more cinematic version of Latise.xyz's confidence and spacing, crossed with Linear's precision and Monocle magazine's editorial gravity. Not a crypto dashboard. Not a dev tool. A governance platform for executives and engineers.

### Color Palette

```css
:root {
  /* Backgrounds */
  --bg-primary: #0C0C10;           /* Deep charcoal, not pure black */
  --bg-secondary: #121217;         /* Slightly lifted surface */
  --bg-tertiary: #18181F;          /* Card/panel backgrounds */
  --bg-elevated: #1E1E28;          /* Hover states, active elements */
  --bg-overlay: rgba(12,12,16,0.85); /* Modal/nav backdrop */

  /* Text */
  --text-primary: #EAEAE6;         /* Warm off-white, not cold blue-white */
  --text-secondary: #858580;        /* Muted, readable on dark */
  --text-tertiary: #4E4E4A;        /* Labels, timestamps, subtle info */

  /* Accent: Burnished Gold */
  --accent: #C8A97E;               /* Primary accent, links, highlights */
  --accent-dim: #9E865F;           /* Secondary accent state */
  --accent-subtle: rgba(200,169,126,0.08); /* Background tints */
  --accent-border: rgba(200,169,126,0.12); /* Subtle borders */

  /* Semantic */
  --success: #4ADE80;
  --success-dim: rgba(74,222,128,0.12);
  --warning: #FBBF24;
  --warning-dim: rgba(251,191,36,0.12);
  --danger: #EF4444;
  --danger-dim: rgba(239,68,68,0.12);

  /* Borders */
  --border-subtle: rgba(255,255,255,0.04);
  --border-default: rgba(255,255,255,0.06);
  --border-accent: rgba(200,169,126,0.15);
}
```

### Typography

Install these fonts via `next/font/google` or `next/font/local`:

**Display (Headlines):** `Playfair Display` at weights 400 and 500. This is the editorial voice. Use for page titles, hero text, large metric values. Always with tight letter-spacing (-0.02em) and tight line-height (1.05-1.15).

**Body (Interface):** `DM Sans` at weights 300, 400, and 500. Clean geometric sans for all body copy, navigation, descriptions, and interface elements. Line-height 1.7 for body text, 1.4 for UI elements.

**Mono (Data/Labels):** `JetBrains Mono` at weights 300 and 400. For all technical data: timestamps, trace IDs, status badges, code references, metric labels. Always uppercase with letter-spacing 0.08-0.15em when used as labels.

```css
/* Type scale */
--text-hero: clamp(3rem, 7vw, 6rem);     /* Landing hero only */
--text-display: clamp(2rem, 4vw, 3.5rem); /* Section titles */
--text-heading: 1.5rem;                    /* Page headings */
--text-subheading: 1.15rem;                /* Card titles */
--text-body: 0.95rem;                      /* Body copy */
--text-small: 0.85rem;                     /* Secondary text */
--text-caption: 0.7rem;                    /* Labels, badges */
--text-micro: 0.6rem;                      /* Timestamps, IDs */
```

### Layout Rules

1. **Max content width:** 1200px for landing page sections, 100% fluid for dashboard.
2. **Section padding:** 8rem vertical on landing, 2rem on dashboard panels.
3. **Card styling:** No border-radius. Use 1px borders with `--border-subtle` or background color shift only. Cards are rectangular, architectural.
4. **Spacing unit:** 0.5rem base. All spacing in multiples of 0.5rem.
5. **No box shadows.** Use border and background-color shifts for elevation.
6. **Dividers:** 1px solid with `--border-subtle` or `--border-accent`. Never thicker.
7. **Hover states:** Background shifts to `--bg-elevated`, text to `--accent`. Transition 0.3s ease.
8. **No border-radius anywhere** except status dots (which are full circles) and the trust score ring.

### Image Generation

For the landing page hero section and feature cards, generate images using AI image generation (Gemini Imagen or Stability AI). Prompts for each:

**Hero Background:** "Abstract dark atmospheric composition, subtle golden light threads weaving through deep charcoal space, minimal, cinematic, editorial quality, no text, no faces, premium dark aesthetic"

**Sentinel Card:** "Abstract geometric eye or lens made of thin golden wireframe lines on deep black background, surveillance aesthetic, minimal, no text"

**Tribunal Card:** "Abstract balance scales or gavel made of thin golden light lines on deep black background, governance aesthetic, minimal, no text"

**Chronicle Card:** "Abstract timeline or film strip made of thin golden light traces on deep black background, archival aesthetic, minimal, no text"

If image generation is not available, use CSS-only atmospheric effects (radial gradients, subtle animated grain) instead. Never use placeholder rectangles or stock SVG icons.

---

## Phase 1: Infrastructure

### Step 1.1: Install SigNoz with Foundry (includes MCP server)

**IMPORTANT:** The old docker-compose install is deprecated. SigNoz now uses Foundry CLI.
Reference: https://signoz.io/docs/install/docker/

**Prerequisites:** Docker Engine 20.10+ with Docker Compose v2 plugin, at least 4GB RAM allocated to Docker.

```bash
# Step 1: Install Foundry CLI
curl -fsSL https://signoz.io/foundry.sh | bash

# Step 2: Create casting.yaml in your project root (castellan/)
cat > casting.yaml << 'EOF'
apiVersion: v1alpha1
kind: Installation
metadata:
  name: signoz
spec:
  deployment:
    flavor: compose
    mode: docker
  mcp:
    spec:
      enabled: true
EOF

# Step 3: Deploy SigNoz + MCP server
foundryctl cast -f casting.yaml

# Step 4: Verify containers are running
docker ps
# You should see: clickhouse, postgres, clickhouse-keeper, otel-collector, signoz, signoz-mcp

# Step 5: Verify SigNoz UI
# Open http://localhost:8080 in browser

# Step 6: Verify OTLP endpoints
curl -v http://localhost:4318/v1/traces
# Expect: 405 Method Not Allowed (endpoint exists and is healthy)

# Step 7: Verify MCP server
curl -fsS localhost:8000/livez && echo " OK"
# Should print "OK"

# Step 8: Create a service account API key for MCP
# Go to SigNoz UI -> Settings -> Service Accounts -> Create (Admin role)
# Save the API key as SIGNOZ_API_KEY

# Step 9: Configure Antigravity to use SigNoz MCP
# Run signoz-mcp-setup skill or manually add:
agy plugin install https://github.com/SigNoz/agent-skills
# Then in agy prompt:
# /signoz:signoz-mcp-setup http://localhost:8000/mcp
```

**Ports after install:**
- `8080` — SigNoz UI
- `4317` — OTLP gRPC ingestion
- `4318` — OTLP HTTP ingestion
- `8000` — MCP server

Now set up the Castellan PostgreSQL database (separate from SigNoz's internal Postgres):

```bash
# Create a docker-compose for Castellan's own Postgres
cat > docker/docker-compose.yml << 'EOF'
version: '3.8'
services:
  castellan-db:
    image: postgres:16-alpine
    container_name: castellan-postgres
    environment:
      POSTGRES_DB: castellan
      POSTGRES_USER: castellan
      POSTGRES_PASSWORD: castellan_dev
    ports:
      - "5433:5432"
    volumes:
      - castellan_pg_data:/var/lib/postgresql/data
volumes:
  castellan_pg_data:
EOF

docker compose -f docker/docker-compose.yml up -d
```

Note: Castellan's Postgres is on port **5433** to avoid conflict with SigNoz's internal Postgres on 5432.

### Step 1.2: Backend Scaffold

```bash
cd backend
python -m venv venv
source venv/bin/activate

# Core framework
pip install fastapi uvicorn[standard] sqlalchemy asyncpg psycopg2-binary alembic

# OpenTelemetry (matches SigNoz Python instrumentation guide)
pip install opentelemetry-distro opentelemetry-exporter-otlp \
  opentelemetry-instrumentation-fastapi opentelemetry-instrumentation-sqlalchemy \
  opentelemetry-instrumentation-httpx opentelemetry-instrumentation-system-metrics \
  opentelemetry-api opentelemetry-sdk

# AI agent frameworks
pip install langchain langchain-openai langchain-community langchain-core

# Real-time + utilities
pip install python-socketio pyyaml httpx reportlab numpy scipy aiofiles

# For CrewAI-style observability (optional, if using CrewAI instead of LangChain)
# pip install crewai openinference-instrumentation-crewai
```

Create `backend/requirements.txt` with all the above packages pinned using `pip freeze > requirements.txt` after install.

Create `backend/config.py`:
```python
import os

class Settings:
    # SigNoz endpoints (from Foundry install)
    SIGNOZ_OTLP_ENDPOINT: str = os.getenv("SIGNOZ_OTLP_ENDPOINT", "http://localhost:4317")
    SIGNOZ_OTLP_HTTP_ENDPOINT: str = os.getenv("SIGNOZ_OTLP_HTTP_ENDPOINT", "http://localhost:4318")
    SIGNOZ_MCP_URL: str = os.getenv("SIGNOZ_MCP_URL", "http://localhost:8000/mcp")
    SIGNOZ_API_KEY: str = os.getenv("SIGNOZ_API_KEY", "")
    SIGNOZ_UI_URL: str = os.getenv("SIGNOZ_UI_URL", "http://localhost:8080")

    # Castellan's own Postgres (port 5433, not 5432 which is SigNoz's)
    DATABASE_URL: str = os.getenv("DATABASE_URL", "postgresql+asyncpg://castellan:castellan_dev@localhost:5433/castellan")

    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    GOOGLE_API_KEY: str = os.getenv("GOOGLE_API_KEY", "")
    SERVICE_NAME: str = "castellan"
    CORS_ORIGINS: list = ["http://localhost:3000"]

settings = Settings()
```

Create `backend/telemetry/setup.py` that initializes the OpenTelemetry SDK.

**BEFORE writing this file**, read:
- `signoz-skills/plugins/signoz/skills/signoz-searching-docs/SKILL.md` for doc references
- SigNoz Python instrumentation guide: https://signoz.io/docs/instrumentation/opentelemetry-python/

The setup must include:
- TracerProvider with OTLPSpanExporter (gRPC to localhost:4317)
- MeterProvider with OTLPMetricExporter (gRPC to localhost:4317)
- LoggerProvider with OTLPLogExporter (gRPC to localhost:4317)
- Resource with `service.name = "castellan"` and `service.version` from git hash
- FastAPIInstrumentor for auto-instrumenting all HTTP endpoints
- SQLAlchemyInstrumentor for database query tracing
- HttpxInstrumentor for outgoing HTTP call tracing (MCP queries)
- A custom SpanProcessor that feeds spans to Sentinel in real-time

**Environment variables** (set these before running the backend):
```bash
export OTEL_RESOURCE_ATTRIBUTES="service.name=castellan"
export OTEL_EXPORTER_OTLP_ENDPOINT="http://localhost:4317"
export OTEL_EXPORTER_OTLP_PROTOCOL="grpc"
# Disable auto-generated HTTP metrics to avoid noise:
export OTEL_METRICS_EXPORTER="none"
```

Alternatively, configure everything in code (preferred for Castellan since we need the custom SpanProcessor).

Create `backend/telemetry/genai_spans.py` with helper functions for creating GenAI semantic convention spans:
- `trace_llm_call(model, prompt, response, input_tokens, output_tokens, cost)`
- `trace_tool_call(tool_name, arguments, result, duration_ms)`
- `trace_retrieval(query, source, num_results, duration_ms)`
- `trace_agent_step(agent_id, step_name, step_type, metadata)`

Use the OpenTelemetry GenAI semantic conventions:
- `gen_ai.system` (e.g., "openai", "gemini")
- `gen_ai.request.model` (e.g., "gpt-4")
- `gen_ai.usage.input_tokens`
- `gen_ai.usage.output_tokens`
- `gen_ai.usage.cost` (computed from token counts)
- `gen_ai.request.temperature`
- Custom attributes: `castellan.agent.id`, `castellan.agent.type`, `castellan.session.id`, `castellan.tool.name`, `castellan.tool.valid`

### Step 1.3: Frontend Scaffold

```bash
cd frontend
npx create-next-app@latest . --typescript --app --no-tailwind --no-eslint --import-alias "@/*"

npm install socket.io-client recharts framer-motion
npm install -D @types/node
```

Set up `app/globals.css` with the full design system tokens from the Design System section above.

Set up `app/layout.tsx` with font imports:
```typescript
import { Playfair_Display, DM_Sans, JetBrains_Mono } from 'next/font/google'

const playfair = Playfair_Display({
  subsets: ['latin'],
  variable: '--font-serif',
  display: 'swap',
  weight: ['400', '500', '600', '700'],
})

const dmSans = DM_Sans({
  subsets: ['latin'],
  variable: '--font-sans',
  display: 'swap',
  weight: ['300', '400', '500', '600'],
})

const jetbrainsMono = JetBrains_Mono({
  subsets: ['latin'],
  variable: '--font-mono',
  display: 'swap',
  weight: ['300', '400', '500'],
})
```

Apply all three font variables to the `<body>` tag.

### Step 1.4: Verify Phase 1

- [ ] SigNoz is running at http://localhost:3301
- [ ] PostgreSQL is running and `castellan` database exists
- [ ] Backend starts with `uvicorn main:app --reload` without errors
- [ ] Frontend starts with `npm run dev` and shows the root page
- [ ] OTel SDK exports a test span to SigNoz (verify in SigNoz Traces tab)

**Do not proceed to Phase 2 until all checks pass.**

---

## Phase 2: AI Agent Fleet + OpenTelemetry Instrumentation

### Step 2.1: Base Instrumented Agent

Create `backend/agents/base_agent.py`:

An abstract base class that every demo agent extends. It wraps LangChain's AgentExecutor and adds:

1. **Automatic OTel tracing** for every agent step (LLM call, tool call, retrieval)
2. **Session tracking** with a unique session_id per agent run
3. **Cost computation** from token counts (use pricing: GPT-4 = $0.03/1K input, $0.06/1K output; adjust for actual model used)
4. **Tool call validation** against registered tool schemas
5. **Event emission** via Socket.IO for real-time dashboard updates
6. **Controllable execution** so Tribunal can pause/kill/throttle the agent mid-run

Key methods:
- `async run(task: str) -> AgentResult` — executes the agent with full instrumentation
- `pause()` — suspends execution (Tribunal action)
- `kill()` — terminates execution immediately (Tribunal action)
- `throttle(delay_ms: int)` — adds delay between steps (Tribunal action)
- `checkpoint()` — saves current state for rollback
- `rollback()` — restores to last checkpoint

### Step 2.2: Demo Agents

**Customer Support Agent** (`backend/agents/customer_support.py`):
- LangChain ReAct agent with tools: `search_knowledge_base`, `lookup_customer`, `send_email`, `create_ticket`, `escalate_to_human`
- Normal behavior: receives a customer query, searches KB, looks up customer, responds
- **Scripted failure mode:** after a configurable trigger, the agent enters a tool-call loop (calls `search_knowledge_base` repeatedly with the same query) and then attempts to call `send_bulk_email` with the full customer list. This is the live demo intervention moment.

**Code Review Agent** (`backend/agents/code_reviewer.py`):
- LangChain agent with tools: `fetch_pr_diff`, `analyze_code`, `post_comment`, `approve_pr`, `request_changes`
- Normal behavior: fetches a mock PR diff, analyzes it, posts review comments
- **Scripted failure mode:** hallucinates a tool call with invalid arguments (calls `approve_pr` with a non-existent PR ID)

**Data Pipeline Agent** (`backend/agents/data_pipeline.py`):
- LangChain agent with tools: `fetch_data`, `transform_data`, `validate_data`, `load_data`, `send_report`
- Normal behavior: fetches mock data, transforms, validates, loads
- **Scripted failure mode:** latency cascade where each step takes progressively longer, triggering latency detection

**Important:** The agents must use real LLM calls (OpenAI or Gemini API). If no API key is available, implement a mock LLM that returns realistic responses with realistic token counts and timing, but clearly document this in the README. The OTel instrumentation must be real regardless.

### Step 2.3: Tool Definitions

Create `backend/agents/tools.py` with all tool definitions. Each tool must have:
- A name
- A JSON schema for its arguments (this is what the hallucination detector validates against)
- A mock implementation that returns realistic results
- OTel span creation on every invocation

### Step 2.4: SigNoz Dashboards + Alerts

Create `backend/telemetry/signoz_dashboards.py` that provisions dashboards and alerts.

**BEFORE writing this file**, you MUST read these skill files — they contain the exact API calls, JSON structures, and tool names to use:
1. `signoz-skills/plugins/signoz/skills/signoz-creating-dashboards/SKILL.md` — step-by-step dashboard creation via MCP tools or API
2. `signoz-skills/plugins/signoz/skills/signoz-creating-alerts/SKILL.md` — alert rule creation with exact parameters
3. `signoz-skills/plugins/signoz/skills/signoz-setting-up-observability/SKILL.md` — full observability setup workflow (SLIs, dashboards, alerts in sequence)

Also check the SigNoz dashboard templates repo for JSON format reference:
- https://github.com/SigNoz/dashboards — ready-to-use dashboard JSON templates

**Dashboards to create** (follow the patterns from the skill files):
1. **Agent Fleet Overview** — RED metrics (Rate, Errors, Duration) per agent type, token cost per agent, active sessions count
2. **Cost Attribution** — Token spend per agent over time, cost per tool call, cost anomaly highlights
3. **Anomaly Heatmap** — Grid of anomaly types vs. agent types, color-coded by frequency
4. **Trust Score Trends** — Trust score per agent session over time

**Alert Rules to create** (follow the patterns from signoz-creating-alerts skill):
1. **Budget Threshold** — fires when cumulative session cost exceeds policy limit
2. **Loop Detection** — fires when same tool is called > N times with identical args within M seconds
3. **Absent Data** — fires when an agent stops emitting spans for > 30 seconds (agent may have crashed)

### Step 2.5: Verify Phase 2

- [ ] All three agents run successfully and complete their tasks
- [ ] Every LLM call, tool call, and agent step appears as spans in SigNoz Traces
- [ ] Token costs are recorded as span attributes
- [ ] SigNoz dashboards show agent metrics
- [ ] SigNoz alert rules are active
- [ ] Scripted failure modes can be triggered on demand

**Do not proceed to Phase 3 until all checks pass.**

---

## Phase 3: Sentinel (Detection Engine)

### Step 3.1: Anomaly Detection Architecture

Create `backend/sentinel/detector.py`:

The Sentinel runs as a background asyncio task that consumes OpenTelemetry spans in real time (via an in-process span processor or by polling the SigNoz API). For each span, it runs through the detector pipeline.

### Step 3.2: Six Detectors

Each detector in `backend/sentinel/detectors/` implements:

```python
class BaseDetector:
    async def evaluate(self, span: SpanData, session: AgentSession) -> Optional[AnomalyEvent]:
        """Return an AnomalyEvent if anomaly detected, None otherwise."""
        raise NotImplementedError
```

**1. Loop Detector** (`loop_detector.py`):
- Tracks tool calls per session in a sliding window
- Detects: same tool_name + same arguments called > N times within M seconds
- Configurable: `max_repeat_count` (default 3), `window_seconds` (default 30)
- Severity: WARNING at 3x, CRITICAL at 5x

**2. Cost Detector** (`cost_detector.py`):
- Tracks cumulative token cost per session
- Detects: cost acceleration rate (cost per second) exceeding N times the session baseline
- Baseline: computed from the first 60 seconds of the session
- Configurable: `acceleration_multiplier` (default 5x), `absolute_ceiling` (default $10)
- Severity: WARNING at 5x baseline, CRITICAL at 10x or absolute ceiling

**3. Hallucination Detector** (`hallucination_detector.py`):
- Validates tool call arguments against registered JSON schemas
- Detects: arguments that fail schema validation (wrong types, missing required fields, non-existent enum values)
- Also detects: tool names that don't exist in the agent's registered tool set
- Severity: CRITICAL (any hallucinated tool call is serious)

**4. Drift Detector** (`drift_detector.py`):
- Tracks the sequence of tool calls in the current session
- Compares against expected patterns for the agent type (defined in agent config)
- Uses simple sequence similarity (Jaccard or Levenshtein on tool-call sequences)
- Detects: agent deviating significantly from expected tool-call patterns
- Configurable: `similarity_threshold` (default 0.3)
- Severity: WARNING

**5. Latency Detector** (`latency_detector.py`):
- Tracks duration of each span in the session
- Detects: progressive latency increase (each step taking > 2x the previous)
- Also detects: individual spans exceeding absolute duration threshold
- Configurable: `cascade_multiplier` (default 2x), `absolute_threshold_ms` (default 30000)
- Severity: WARNING at cascade, CRITICAL at absolute threshold

**6. Budget Detector** (`budget_detector.py`):
- Tracks cumulative token cost per session against policy-defined budget
- Detects: budget utilization exceeding percentage thresholds
- Configurable: `warning_threshold` (default 0.7), `critical_threshold` (default 0.9)
- Severity: WARNING at 70%, CRITICAL at 90%

### Step 3.3: Anomaly Event Model

Create `backend/sentinel/models.py`:

```python
@dataclass
class AnomalyEvent:
    id: str                    # UUID
    timestamp: datetime
    session_id: str
    agent_id: str
    agent_type: str
    detector: str              # Name of detector that fired
    severity: str              # WARNING | CRITICAL
    title: str                 # Human-readable one-line summary
    description: str           # Detailed explanation
    evidence: dict             # Supporting data (spans, costs, etc.)
    recommended_action: str    # THROTTLE | KILL | ROLLBACK | ESCALATE
    trace_id: str              # SigNoz trace ID for correlation
    span_id: str               # SigNoz span ID that triggered
```

Every AnomalyEvent is:
1. Stored in PostgreSQL
2. Emitted via Socket.IO to the frontend
3. Sent to Tribunal for policy evaluation
4. Recorded as a SigNoz span (so Castellan itself is observable)

### Step 3.4: Verify Phase 3

- [ ] Trigger each agent's failure mode and verify the correct detector fires
- [ ] AnomalyEvents appear in the database
- [ ] AnomalyEvents are visible as spans in SigNoz
- [ ] Socket.IO emits anomaly events to connected clients

**Do not proceed to Phase 4 until all checks pass.**

---

## Phase 4: Tribunal (Governance Engine)

### Step 4.1: Policy Engine

Create `backend/tribunal/policies.py`:

Policies are YAML files in `backend/policies/`. Each policy defines:

```yaml
# backend/policies/default.yaml
name: default
description: Standard governance policy for production agents

rules:
  max_loop_count: 3
  max_cost_per_session: 5.00
  cost_acceleration_limit: 5
  max_tool_calls_per_minute: 20
  blocked_tools:
    - send_bulk_email
    - delete_all_records
    - drop_database
  bulk_action_limits:
    send_email:
      max_recipients: 10
    create_ticket:
      max_per_session: 5
  required_human_approval:
    - send_bulk_email
    - approve_pr
    - delete_customer

trust_thresholds:
  healthy: 0.8
  degraded: 0.5
  critical: 0.2

actions:
  on_warning:
    - log
    - notify
  on_critical:
    - throttle
    - escalate
  on_blocked_tool:
    - kill
    - escalate
  on_budget_exceeded:
    - kill
    - report
```

Create a `PolicyEngine` class that:
1. Loads policies from YAML files
2. Evaluates an `AnomalyEvent` against the active policy
3. Returns a `PolicyDecision` with the action to take

### Step 4.2: SigNoz MCP Integration

Create `backend/tribunal/mcp_client.py`:

This is critical for the "Best Use of SigNoz" judging criterion. The Tribunal queries SigNoz programmatically via MCP to get additional context before making decisions.

**BEFORE writing this file**, read these skill files in order:
1. `signoz-skills/plugins/signoz/skills/signoz-mcp-setup/SKILL.md` — how MCP server is configured
2. `signoz-skills/plugins/signoz/skills/signoz-mcp-setup/references/` — all files in this directory for endpoint mappings
3. `signoz-skills/plugins/signoz/skills/signoz-generating-queries/SKILL.md` — how to generate SigNoz queries
4. `signoz-skills/plugins/signoz/skills/signoz-writing-clickhouse-queries/SKILL.md` — ClickHouse SQL patterns
5. `signoz-skills/plugins/signoz/skills/signoz-writing-clickhouse-queries/references/clickhouse-traces-reference.md` — trace table schema
6. `signoz-skills/plugins/signoz/skills/signoz-writing-clickhouse-queries/references/clickhouse-logs-reference.md` — log table schema

The MCP server runs at `http://localhost:8000/mcp` (enabled in casting.yaml).
Authentication: pass header `SIGNOZ-API-KEY: <your-api-key>` on every request.
The API key comes from SigNoz UI -> Settings -> Service Accounts.

The MCP client should:
1. Connect to the SigNoz MCP server at `http://localhost:8000/mcp`
2. Use the MCP protocol (JSON-RPC over HTTP with SSE transport) to call SigNoz tools
3. Query for traces related to the anomaly's trace_id
4. Query for metrics (error rate, latency percentiles) for the agent service in the last 5 minutes
5. Query for related log entries
6. Return the correlated data to the policy engine for context-enriched decisions

Use `httpx` for HTTP requests. The MCP protocol uses Server-Sent Events (SSE) for streaming.
Read the MCP spec at https://modelcontextprotocol.io/ if needed, but the SigNoz skill files above contain the exact tool names and parameter schemas you need.

**Fallback:** If the MCP server is unavailable, query the SigNoz HTTP API directly:
- SigNoz API base: `http://localhost:8080/api`
- `GET /api/v1/traces/{traceId}` for trace data
- `GET /api/v3/query_range` for metrics
- Pass `SIGNOZ-API-KEY` header for auth
- Read `signoz-skills/plugins/signoz/skills/signoz-searching-docs/SKILL.md` to find the exact API docs pages

### Step 4.3: Trust Score Computation

Create `backend/tribunal/trust_score.py`:

Trust score per agent session is a weighted composite:

```
trust_score = (
    0.30 * cost_compliance +      # 1.0 if under budget, decreases linearly
    0.25 * behavioral_normalcy +   # 1.0 if no anomalies, decreases per anomaly
    0.25 * tool_call_validity +    # 1.0 if all tool calls valid, 0.0 if hallucinated
    0.20 * latency_health          # 1.0 if all within thresholds
)
```

Global trust score is the weighted average of all active session trust scores.

Trust scores are:
1. Stored in PostgreSQL with timestamps for trend analysis
2. Emitted via Socket.IO for real-time dashboard updates
3. Recorded as SigNoz metrics for dashboarding

### Step 4.4: Action Execution

Create `backend/tribunal/actions.py`:

When Tribunal decides on an action:

1. **Allow:** No intervention. Log the decision.
2. **Throttle:** Call `agent.throttle(delay_ms)` to slow the agent. Emit Socket.IO event.
3. **Kill:** Call `agent.kill()` to terminate the session. Emit Socket.IO event.
4. **Rollback:** Call `agent.rollback()` to restore last checkpoint. Emit Socket.IO event.
5. **Escalate:** Freeze the agent's current action, create an escalation record, emit Socket.IO event with full context for human review.

Every action is:
1. Logged as a SigNoz span with the policy, evidence, and action details
2. Stored in PostgreSQL as an Intervention record
3. Sent to Chronicle for incident recording

### Step 4.5: Verify Phase 4

- [ ] Trigger a loop anomaly and verify Tribunal evaluates the policy and takes action
- [ ] Trigger a blocked-tool anomaly and verify the agent is killed
- [ ] Trust scores update in real time and appear in PostgreSQL
- [ ] MCP client successfully queries SigNoz for correlated telemetry
- [ ] All Tribunal decisions appear as SigNoz spans

**Do not proceed to Phase 5 until all checks pass.**

---

## Phase 5: Chronicle (Replay + Audit Engine)

### Step 5.1: Incident Recording

Create `backend/chronicle/recorder.py`:

When Tribunal executes an action, Chronicle records a complete incident:

```python
@dataclass
class Incident:
    id: str
    timestamp: datetime
    session_id: str
    agent_id: str
    agent_type: str
    anomaly: AnomalyEvent
    policy_decision: PolicyDecision
    action_taken: str
    trust_score_before: float
    trust_score_after: float
    correlated_traces: list      # From SigNoz MCP query
    correlated_logs: list        # From SigNoz MCP query
    root_cause: str              # Generated explanation
    damage_estimate: float       # Estimated cost/impact if not intervened
    resolution_time_ms: float    # Time from detection to action
    timeline: list[TimelineEvent]  # Full step-by-step timeline
```

### Step 5.2: Decision Replay Builder

Create `backend/chronicle/replay.py`:

Builds the step-by-step timeline for an incident:

1. Fetch all spans for the agent session from SigNoz (via MCP or API)
2. Order chronologically
3. Annotate each span with: what the agent did, what Sentinel detected, what Tribunal decided
4. Generate a plain-English root cause explanation:
   - "The customer support agent entered a retrieval loop because the knowledge base returned empty results for 'refund policy for enterprise contracts.' After 4 identical queries consuming $1.80 in tokens, the agent attempted to recover by calling send_bulk_email with the entire customer list (12,400 recipients). Castellan's Sentinel detected both the loop anomaly and the unprecedented bulk action. Tribunal froze the email action per policy BULK_ACTION_LIMIT and escalated to human review. Estimated damage prevented: $34,200 in unintended emails."

This explanation is stored with the incident and displayed in the Chronicle UI.

### Step 5.3: PDF Export

Create `backend/chronicle/exporter.py`:

Uses ReportLab to generate a professional incident report PDF:
- Header with Castellan branding
- Incident summary (one paragraph)
- Timeline table
- Root cause analysis
- Policy that triggered
- Action taken
- Trust score impact
- Recommendations

Endpoint: `GET /api/chronicle/incidents/{id}/export`

### Step 5.4: Verify Phase 5

- [ ] Trigger an intervention and verify a complete incident record is created
- [ ] Decision replay timeline includes all agent steps with annotations
- [ ] Root cause explanation is generated and readable
- [ ] PDF export generates a downloadable report
- [ ] Incident is queryable via the API

**Do not proceed to Phase 6 until all checks pass.**

---

## Phase 6: Frontend — Landing Page

### Step 6.1: Landing Page Design

The landing page at `app/page.tsx` is the first thing judges see. It must communicate the product in under 20 seconds.

**Structure (top to bottom):**

1. **Navigation** — fixed, semi-transparent backdrop blur. Brand "Castellan." on left. Links: Problem, Architecture, Dashboard, SigNoz. CTA button "View Dashboard" on right. Nav background: `--bg-overlay`. No border-radius on the CTA button. Rectangular, gold background, dark text.

2. **Hero** — full viewport height. Centered layout. Eyebrow in `--font-mono` uppercase: "The Trust Layer for Autonomous AI". Headline in `--font-serif` at `--text-hero`: "Every autonomous decision, *accounted for.*" (italic on "accounted for" in `--accent` color). Subtext in `--font-sans` weight 300: "Castellan governs AI agents in real time. Detect anomalies, enforce policies, and intervene autonomously before failure becomes cost. Powered by SigNoz." Below that: an animated trust score ring (SVG circle with animated stroke-dashoffset, showing 96%). Below the ring: three metric cards in a row (Incidents Prevented: 12, Cost Saved: $8,420, Active Interventions: 2). Background: subtle radial gradient of `--accent-subtle` centered above the headline.

3. **Problem** — "The Problem" eyebrow. Headline: "AI agents are making decisions *no one can see.*" Four problem cards in a 2x2 grid: "Infinite loops burn money silently," "Hallucinated actions cause real damage," "No governance means no trust," "Post-mortems happen after the damage." Cards have top border only (1px `--border-subtle`), no background color, no border-radius. Each card has a serif title and sans body text.

4. **Live Intervention Demo** — "Live Intervention" eyebrow. Headline: "Watch Castellan *stop a crisis* before it starts." Below: a dark panel (`--bg-primary` on `--bg-secondary` background) showing a real-time intervention timeline. Six timeline events with timestamps, status dots (color-coded: normal gray, anomaly gold, critical red, resolved green), event descriptions, and status badges. This is the core wow moment. The timeline should animate in sequentially on scroll (use Framer Motion for staggered reveals). Events:
   - 14:32:01 — Agent invokes search_knowledge_base [Normal]
   - 14:32:03 — Repeated tool call detected, 4x identical params [Anomaly]
   - 14:32:08 — Cost acceleration: $0.40/sec, 12x baseline [Cost Alert]
   - 14:32:09 — Agent attempts to email 12,400 customers [Critical]
   - 14:32:09 — Tribunal: Action frozen, policy BULK_ACTION_LIMIT [Frozen]
   - 14:32:09 — Chronicle: Incident report generated, $34,200 prevented [Resolved]

5. **Architecture / Three Pillars** — "Architecture" eyebrow. Headline: "Three engines. One *trust layer.*" Three full-width cards side by side, separated by 2px gaps with `--accent-border` color showing through. Each card: icon (use a diamond, scales, and compass unicode character styled large), serif title (Sentinel, Tribunal, Chronicle), mono subtitle (Detection Engine, Governance Engine, Replay + Audit Engine), sans body description, and a row of mono capability tags at the bottom. Cards have zero border-radius, `--bg-primary` background, hover to `--bg-secondary`.

6. **Dashboard Preview** — "Executive Intelligence" eyebrow. Headline: "Not another dashboard. A *trust report.*" Below: a mockup of the actual dashboard (static preview of the Trust Overview page with the four metric cards, intervention timeline chart, and agent fleet status table). This should look like a screenshot of the real dashboard embedded in the landing page.

7. **SigNoz Integration** — "Powered by SigNoz" eyebrow. Headline: "SigNoz isn't a feature. It's the *foundation.*" Four feature descriptions in a 2x2 grid with top-border cards: OpenTelemetry GenAI instrumentation, SigNoz MCP Server integration, Custom dashboards and alert rules, Full trace correlation.

8. **Architecture Flow** — "System Flow" eyebrow. Headline: "From agent action to *autonomous governance.*" Horizontal flow diagram: AI Agent → OTel SDK → SigNoz → Sentinel → Tribunal → Action → Chronicle. Each node is a rectangular box with title and subtitle. Accent-colored borders on SigNoz and Castellan nodes. Arrows between nodes.

9. **CTA** — Large serif headline: "Your agents are making decisions *right now.*" Subtext + rectangular gold CTA button "Explore Castellan" linking to /dashboard.

10. **Footer** — Brand on left, links on right (GitHub, Documentation, SigNoz). Minimal. 1px top border.

### Step 6.2: Animations

Use Framer Motion for:
- Hero elements fade up on load (staggered 0.3s intervals)
- Trust score ring animation (stroke-dashoffset fills on load)
- Intervention timeline events animate in staggered on scroll (IntersectionObserver)
- Pillar cards have subtle hover elevation (background shift)
- Dashboard preview has a subtle parallax effect on scroll

Keep animations restrained. Every animation must communicate state or reveal content. No decorative bouncing or spinning.

### Step 6.3: Verify Phase 6

- [ ] Landing page loads without errors
- [ ] All sections render with correct typography, colors, and spacing
- [ ] Animations play correctly
- [ ] "View Dashboard" link navigates to /dashboard
- [ ] Page is responsive down to 375px width
- [ ] No Tailwind classes anywhere in the code
- [ ] No generic SaaS aesthetic. The page should feel editorial and cinematic.

---

## Phase 7: Frontend — Dashboard

### Step 7.1: Dashboard Shell

Create `app/dashboard/layout.tsx`:

The dashboard has a sidebar navigation on the left and a main content area. Reference the Latise.xyz dashboard layout but in dark mode with the editorial design system.

**Sidebar:**
- Width: 240px, fixed
- Background: `--bg-secondary`
- Top: "Castellan." brand in serif
- Navigation items with icons (use unicode or simple CSS icons, not an icon library):
  - Home (Trust Overview)
  - Agents (Fleet Management)
  - Chronicle (Incidents)
  - Policies (Governance)
  - Settings (SigNoz Connection)
- Active item: `--accent` text color with `--accent-subtle` background
- Bottom: connection status indicator showing "SigNoz Connected" with a green dot

**Main content area:**
- Background: `--bg-primary`
- Padding: 2rem
- Top bar with page title (serif) and breadcrumb (mono, small)

### Step 7.2: Trust Overview (`/dashboard`)

The default dashboard page. This is the executive view.

**Top row: four metric cards** in a horizontal grid:
- Trust Score: 96.2% (in `--accent` color, serif font, large)
- Incidents Prevented: 47 (in `--success` color)
- Cost Saved: $34.2k
- Active Agents: 24

Each card: `--bg-tertiary` background, no border-radius, mono label at top, large serif value, mono delta/trend below. Hover: background shifts to `--bg-elevated`.

**Middle row: two panels side by side:**
- Left (2/3 width): Intervention Timeline chart showing interventions over 24 hours. Use Recharts with custom styling matching the design system. Bar chart with `--accent` fill, `--danger` fill for spikes. Background: `--bg-tertiary`.
- Right (1/3 width): Agent Fleet Status table. Each row: agent name, status badge (Healthy/Throttled/Killed in color). Background: `--bg-tertiary`.

**Bottom row: Live Anomaly Feed.**
- Real-time stream of anomaly events from Socket.IO
- Each event: timestamp, agent name, detector type, severity badge, one-line description
- New events animate in from the top (Framer Motion)
- Background: `--bg-tertiary`

All data comes from the backend API via `lib/api.ts`. Use SWR or React Query for data fetching with automatic refresh. Socket.IO pushes real-time updates.

### Step 7.3: Agent Detail (`/dashboard/agents/[id]`)

Shows detailed view for a single agent:
- Agent info header: name, type, status, session ID, uptime
- Trust score ring (animated SVG)
- Live span stream: real-time feed of OTel spans from this agent
- Cost tracking: cumulative cost chart (Recharts line chart)
- Anomaly history: list of past anomalies with severity and timestamp
- Action buttons: Throttle, Kill, Rollback (these call the backend API)

### Step 7.4: Chronicle (`/dashboard/chronicle`)

**Incident list page:**
- Table of all incidents with columns: timestamp, agent, anomaly type, severity, action taken, trust impact, resolution time
- Click any row to open the decision replay

**Decision Replay page** (`/dashboard/chronicle/[id]`):
This is the signature feature. It shows:
- Incident summary header (serif title, mono metadata)
- Step-by-step timeline (identical structure to the landing page intervention demo, but with real data from the API)
- Each step shows: timestamp, what the agent did, what Sentinel detected, what Tribunal decided
- Color-coded status dots and badges
- Root cause explanation (serif text, editorial style)
- Damage estimate
- Export to PDF button

### Step 7.5: Policies (`/dashboard/policies`)

- List of active policies with name, description, status
- Click to expand and see full policy rules
- Edit policy values inline (this calls `PUT /api/policies/{id}`)
- Create new policy button
- Delete policy with confirmation

### Step 7.6: Real-time Updates

Create `lib/socket.ts`:

Connect to the backend Socket.IO server. Listen for events:
- `anomaly:new` — new anomaly detected, update the feed
- `intervention:new` — Tribunal took action, update agent status
- `trust:update` — trust score changed, update the metric card
- `agent:status` — agent status changed (healthy/throttled/killed)

### Step 7.7: Verify Phase 7

- [ ] Dashboard loads and displays real data from the backend
- [ ] Trust score updates in real time when anomalies are detected
- [ ] Agent fleet table shows correct statuses
- [ ] Chronicle shows real incidents with decision replay
- [ ] Policy editor can create, read, update policies
- [ ] Socket.IO real-time updates work
- [ ] All charts render with the design system colors
- [ ] Dashboard is responsive
- [ ] No generic/Tailwind aesthetics

---

## Phase 8: Demo Script + Documentation + Polish

### Step 8.1: Choreographed Demo

Create `docs/DEMO_SCRIPT.md`:

The demo must tell a story in under 3 minutes:

**0:00 — Landing Page**
Open Castellan. The hero communicates everything: "Every autonomous decision, accounted for." The trust score ring animates in. Scroll briefly to show the intervention demo section — this primes the judges for what they're about to see live.

**0:30 — Dashboard: Normal Operation**
Click "View Dashboard." The Trust Overview shows 96.2% trust score. Three agents are running (customer support, code review, data pipeline). All healthy. Cost is nominal. No anomalies.

**1:00 — Trigger the Incident**
Via a terminal command or a button in the UI, trigger the customer support agent's failure mode. The agent starts looping.

**1:15 — Watch It Unfold**
Live on the dashboard: the anomaly feed lights up. "Repeated tool call detected" appears in gold. Cost acceleration warning follows. Trust score starts dropping (96% → 88% → 74%). The agent's status changes from Healthy to Warning.

**1:30 — Castellan Intervenes**
The agent attempts to email 12,400 customers. Tribunal evaluates the policy, queries SigNoz via MCP for correlated traces, and kills the agent. Status changes to Killed. "Intervention: Action Frozen" appears in red. Trust score stabilizes.

**1:45 — Chronicle: The Full Story**
Navigate to Chronicle. Click the incident. The decision replay unfolds step by step. Root cause: "The knowledge base returned empty results, causing a retrieval loop. The agent attempted a bulk email as a recovery strategy." Estimated damage prevented: $34,200.

**2:15 — SigNoz Integration**
Open SigNoz in a separate tab. Show the traces for the same incident. Show the custom dashboard. Show the alert that fired. Show that Castellan itself is instrumented and visible in SigNoz. This proves deep integration, not surface-level usage.

**2:45 — Close**
Return to the landing page. "Every autonomous decision, accounted for." This is Castellan.

### Step 8.2: README.md

Create a comprehensive root `README.md`:

```markdown
# Castellan

**The Trust Layer for Autonomous AI**

Every autonomous decision, accounted for.

Castellan is an AI governance platform that detects anomalies in autonomous AI agent behavior, enforces policies, intervenes in real time, and provides complete decision replay and audit trails. Built on SigNoz for full observability.

## The Problem

AI agents are making autonomous decisions — chaining LLM calls, invoking tools, spending money — and nobody can see inside. When an agent loops, hallucates, or attempts an unauthorized action, you find out from a bill or a customer. Never from your infrastructure.

## The Solution

Castellan sits between your AI agents and production. Three engines work together:

- **Sentinel** detects agent-specific anomalies that generic APM misses: infinite loops, cost blowouts, hallucinated tool calls, goal drift, and latency cascades.
- **Tribunal** evaluates anomalies against governance policies, queries SigNoz via MCP for correlated telemetry, computes trust scores, and takes autonomous action: kill, throttle, rollback, or escalate.
- **Chronicle** records every intervention as a complete incident with step-by-step decision replay, root-cause explanation, and exportable audit reports.

## SigNoz Integration

SigNoz is the foundation, not a feature:

- OpenTelemetry GenAI semantic convention instrumentation for all agent activity
- SigNoz MCP Server integration for programmatic telemetry queries during policy evaluation
- Custom SigNoz dashboards for agent fleet health, cost attribution, and anomaly tracking
- SigNoz alert rules for budget thresholds, loop detection, and absent-data conditions
- Castellan itself is instrumented and observable in SigNoz (meta-observability)

## Tech Stack

[List full stack]

## Quick Start

[Docker compose setup instructions]

## Architecture

[Link to ARCHITECTURE.md]

## Demo

[Link to DEMO_SCRIPT.md or embedded video]

## Screenshots

[Embed actual screenshots of landing page, dashboard, chronicle, SigNoz dashboards]
```

### Step 8.3: Architecture Document

Create `docs/ARCHITECTURE.md` with:
- System architecture diagram (generate an image showing the flow)
- Component descriptions
- Data flow explanation
- SigNoz integration points
- OpenTelemetry span schema
- Policy engine design
- Trust score algorithm
- Database schema

### Step 8.4: SigNoz Integration Document

Create `docs/SIGNOZ_INTEGRATION.md` with:
- How Castellan uses each SigNoz feature
- OTel instrumentation details
- MCP integration walkthrough
- Dashboard configurations
- Alert rule configurations
- Why SigNoz is essential (not replaceable)

### Step 8.5: Social Media Content (Side Track)

Create 3-4 social media posts for X/Twitter documenting the build process:
- "Building Castellan — the trust layer for autonomous AI. Powered by @SigNozHQ. Every autonomous decision, accounted for. #AgentsOfSigNoz @wemakedevs"
- Screenshot of the dashboard with trust score
- Screenshot of a live intervention
- Architecture diagram

### Step 8.6: Final Polish Checklist

- [ ] All pages load without console errors
- [ ] All API endpoints return correct data
- [ ] Real-time WebSocket updates work
- [ ] SigNoz shows traces, metrics, logs, and dashboards
- [ ] PDF export works
- [ ] Demo script can be executed end to end without failures
- [ ] README is complete with screenshots
- [ ] Architecture document is thorough
- [ ] Code has no commented-out blocks, no TODO markers, no placeholder text
- [ ] The landing page makes judges understand Castellan in under 20 seconds
- [ ] The dashboard shows real data, not hardcoded values
- [ ] Everything works offline once SigNoz is running locally

---

## API Endpoints Reference

### Trust
- `GET /api/trust/overview` — global trust score, incident count, cost saved, active agents
- `GET /api/trust/history` — trust score trend data (24h, 7d)

### Agents
- `GET /api/agents` — list all agents with status and trust score
- `GET /api/agents/{id}` — agent detail with session history
- `POST /api/agents/{id}/trigger-failure` — trigger scripted failure mode (demo only)
- `POST /api/agents/{id}/kill` — manually kill an agent
- `POST /api/agents/{id}/throttle` — manually throttle an agent
- `POST /api/agents/{id}/rollback` — rollback to last checkpoint
- `POST /api/agents/start-fleet` — start all demo agents

### Sentinel
- `GET /api/anomalies` — list recent anomalies
- `GET /api/anomalies/{id}` — anomaly detail with evidence

### Chronicle
- `GET /api/chronicle/incidents` — list all incidents
- `GET /api/chronicle/incidents/{id}` — incident detail with timeline
- `GET /api/chronicle/incidents/{id}/replay` — decision replay data
- `GET /api/chronicle/incidents/{id}/export` — PDF export

### Policies
- `GET /api/policies` — list all policies
- `POST /api/policies` — create new policy
- `GET /api/policies/{id}` — get policy detail
- `PUT /api/policies/{id}` — update policy
- `DELETE /api/policies/{id}` — delete policy

### WebSocket Events (Socket.IO)
- `anomaly:new` — emitted when Sentinel detects an anomaly
- `intervention:new` — emitted when Tribunal takes action
- `trust:update` — emitted when trust score changes
- `agent:status` — emitted when agent status changes
- `span:new` — emitted for live span streaming (agent detail view)

---

## Database Schema

### agents
| Column | Type | Description |
|--------|------|-------------|
| id | UUID | Primary key |
| name | VARCHAR | Agent display name |
| type | VARCHAR | customer_support, code_reviewer, data_pipeline |
| status | VARCHAR | healthy, throttled, killed, paused |
| session_id | VARCHAR | Current session ID |
| trust_score | FLOAT | Current trust score |
| total_cost | FLOAT | Cumulative token cost |
| created_at | TIMESTAMP | |
| updated_at | TIMESTAMP | |

### anomalies
| Column | Type | Description |
|--------|------|-------------|
| id | UUID | Primary key |
| session_id | VARCHAR | Agent session |
| agent_id | UUID | FK to agents |
| detector | VARCHAR | Which detector fired |
| severity | VARCHAR | WARNING, CRITICAL |
| title | VARCHAR | One-line summary |
| description | TEXT | Full description |
| evidence | JSONB | Supporting data |
| recommended_action | VARCHAR | |
| trace_id | VARCHAR | SigNoz trace ID |
| span_id | VARCHAR | SigNoz span ID |
| created_at | TIMESTAMP | |

### incidents
| Column | Type | Description |
|--------|------|-------------|
| id | UUID | Primary key |
| session_id | VARCHAR | |
| agent_id | UUID | FK to agents |
| anomaly_id | UUID | FK to anomalies |
| policy_name | VARCHAR | Policy that triggered |
| action_taken | VARCHAR | kill, throttle, rollback, escalate |
| trust_before | FLOAT | |
| trust_after | FLOAT | |
| root_cause | TEXT | Generated explanation |
| damage_estimate | FLOAT | |
| resolution_ms | FLOAT | |
| timeline | JSONB | Step-by-step timeline |
| created_at | TIMESTAMP | |

### policies
| Column | Type | Description |
|--------|------|-------------|
| id | UUID | Primary key |
| name | VARCHAR | Policy name |
| description | TEXT | |
| rules | JSONB | Policy rules |
| is_active | BOOLEAN | |
| created_at | TIMESTAMP | |
| updated_at | TIMESTAMP | |

### trust_history
| Column | Type | Description |
|--------|------|-------------|
| id | UUID | Primary key |
| agent_id | UUID | FK to agents (NULL for global) |
| score | FLOAT | |
| recorded_at | TIMESTAMP | |

---

## Environment Variables

```env
# SigNoz (from Foundry install — these are the correct ports)
SIGNOZ_OTLP_ENDPOINT=http://localhost:4317      # gRPC OTLP ingestion
SIGNOZ_OTLP_HTTP_ENDPOINT=http://localhost:4318  # HTTP OTLP ingestion
SIGNOZ_MCP_URL=http://localhost:8000/mcp         # MCP server (enabled in casting.yaml)
SIGNOZ_UI_URL=http://localhost:8080              # SigNoz web UI
SIGNOZ_API_KEY=<your-service-account-api-key>    # From SigNoz UI -> Settings -> Service Accounts

# OpenTelemetry
OTEL_RESOURCE_ATTRIBUTES=service.name=castellan
OTEL_EXPORTER_OTLP_ENDPOINT=http://localhost:4317
OTEL_EXPORTER_OTLP_PROTOCOL=grpc

# Database (Castellan's own Postgres on port 5433, NOT SigNoz's on 5432)
DATABASE_URL=postgresql+asyncpg://castellan:castellan_dev@localhost:5433/castellan

# LLM (at least one required)
OPENAI_API_KEY=sk-...
# or
GOOGLE_API_KEY=...

# App
BACKEND_PORT=8001                               # Use 8001 to avoid conflict with SigNoz MCP on 8000
FRONTEND_PORT=3000
```

---

## Judging Criteria Coverage

For reference, here is exactly how Castellan addresses each criterion:

**1. Potential Impact:** Castellan solves the operational trust problem for production AI agents. Banks, healthcare, enterprise AI teams need to trust their autonomous systems. This has real PMF.

**2. Creativity & Innovation:** Moves beyond "observability dashboard" into autonomous governance. The Decision Replay (flight recorder for AI) is a feature nobody else will build. The trust score as hero metric is a category-defining choice.

**3. Technical Excellence:** Distributed system with OTel instrumentation, real-time anomaly detection, policy engine, MCP integration, WebSocket streaming, and a complete replay system. Clean architecture with separation of concerns. Integration tests prove the critical path works end to end.

**4. Best Use of SigNoz:** SigNoz is the foundation: OTel GenAI instrumentation, MCP server queries, custom dashboards, alert rules, saved Explorer views, trace correlation, SLO-aware observability setup (following signoz-setting-up-observability workflow), and meta-observability (Castellan observing itself). Removing SigNoz breaks Castellan entirely.

**5. User Experience:** Editorial, cinematic interface that opens with trust score and business outcomes, not raw telemetry. The intervention demo on the landing page communicates the entire product in 20 seconds. Every UI state is handled: loading, empty, error, success.

**6. Presentation Quality:** Choreographed demo script, comprehensive README with embedded screenshots, architecture diagrams, video demo recording, product one-pager, and a landing page that tells the story before the dashboard proves it.

---

## Gap-Filling: Items Most Hackathon Winners Include

### Integration Tests (Technical Excellence)

Create `backend/tests/test_critical_path.py`:

Write pytest tests for the full critical path:
1. Start an agent, verify spans appear in the backend
2. Trigger loop anomaly, verify Sentinel detects it and emits AnomalyEvent
3. Verify Tribunal evaluates the policy and returns correct action
4. Verify Chronicle records the incident with timeline
5. Verify trust score decreases after intervention

These tests prove to judges that the system actually works, not just looks good.

```bash
pip install pytest pytest-asyncio httpx
```

### UI State Handling (User Experience)

Every dashboard component must handle four states. Do not skip any:

1. **Loading** — skeleton placeholders matching the component's shape (not a spinner). Use CSS animation with `--bg-tertiary` pulsing to `--bg-elevated`.
2. **Empty** — clear message explaining why there's no data and what action to take. Example: "No incidents yet. Start the agent fleet to see Castellan in action." with a CTA button.
3. **Error** — explain what went wrong and how to fix it. Example: "Could not reach the backend at localhost:8001. Is the server running?" Never show raw error objects.
4. **Success** — the normal data display.

### Accessibility Baseline (User Experience)

- All interactive elements must have visible keyboard focus styles (2px `--accent` outline)
- Respect `prefers-reduced-motion` media query (disable all animations)
- All images and icons must have `alt` text or `aria-label`
- Color is never the sole indicator of status (always pair with text labels)
- Contrast ratio: `--text-primary` on `--bg-primary` must meet WCAG AA (4.5:1 minimum)

### Video Demo (Presentation Quality)

After the build is complete, record a 2-3 minute video walkthrough:
1. Screen-record the choreographed demo from DEMO_SCRIPT.md
2. Add minimal voiceover or text overlay explaining each moment
3. Upload to YouTube (unlisted) and embed in README
4. This is what most judges actually watch instead of cloning the repo

### Screenshots for README (Presentation Quality)

Take real screenshots of:
1. Landing page hero section
2. Dashboard Trust Overview
3. Live intervention moment (anomaly feed lighting up)
4. Chronicle decision replay
5. SigNoz dashboard showing Castellan traces
6. SigNoz alert rule firing

Embed all screenshots in the README under a "Screenshots" section. Judges who don't run the project will form their entire impression from these.

### Product One-Pager (Presentation Quality)

Create `docs/ONE_PAGER.md` — a single-page document that answers:
- What is Castellan? (one sentence)
- What problem does it solve? (one paragraph)
- How does it work? (three bullet points: Sentinel, Tribunal, Chronicle)
- How does it use SigNoz? (four bullet points)
- Who is it for? (list of buyer personas)
- What's the demo moment? (one sentence)

### SigNoz Observability Workflow (Best Use of SigNoz)

**IMPORTANT:** Read `signoz-skills/plugins/signoz/skills/signoz-setting-up-observability/SKILL.md` and follow its workflow for Castellan itself:
1. Define SLIs for Castellan (detection latency, false positive rate, intervention success rate)
2. Set up RED/USE exploration in SigNoz for the castellan service
3. Create focused dashboards following the skill's guidance
4. Create saved Explorer views for common investigation patterns
5. Set up burn-rate alerts for Castellan's own SLOs

This shows judges that you don't just pipe data into SigNoz — you follow SigNoz's own recommended observability best practices for your own service.

### Social Media Posts (Side Track)

Create at least 4 posts for X/Twitter during the build:
1. Day 1: "Building Castellan — the trust layer for autonomous AI. Powered by @SigNozHQ. #AgentsOfSigNoz @wemakedevs" + screenshot of landing page
2. Day 2: "Sentinel just caught its first runaway agent loop. 4 identical tool calls in 7 seconds. Killed before it could send 12,400 emails." + screenshot of intervention
3. Day 3: "Chronicle decision replay — watch an AI agent's entire reasoning unfold step by step, synced with @SigNozHQ traces." + screenshot of replay
4. Day 4: "Final build. Trust score: 96.2%. Incidents prevented: 47. Every autonomous decision, accounted for." + screenshot of dashboard

Tag @wemakedevs and @SigNozHQ on every post. Top 10 social posts win exclusive swag.

### Blog Post (Pre-Event Prize — AirPods/Beats)

**NOTE:** The pre-event blog prize deadline was July 19, which has passed. But writing a blog post ABOUT the build process after submission is still valuable for the social track and for judges who want to see your thinking process. Write it on Dev.to or Medium, not LinkedIn.

---

## Final Notes for the Agent

1. Build phase by phase. Test after each phase. Do not skip ahead.
2. Every file must be complete. No stubs, no TODOs, no "implement later."
3. The UI must feel like a premium product, not a hackathon project. No rounded corners on cards. No Tailwind patterns. Editorial typography with deliberate whitespace.
4. If you encounter an error, fix it before proceeding. Do not accumulate technical debt.
5. The demo flow (normal operation -> incident -> intervention -> replay) must work flawlessly end to end. This is the make-or-break moment for judges.
6. Keep the codebase clean. Consistent naming. Type safety throughout. No `any` types in TypeScript.
7. Reference the SigNoz skills repo at `./signoz-skills/` for any SigNoz-specific implementation questions. Read the specific SKILL.md files listed in the "Critical Skill Files You Must Read" table BEFORE implementing each phase.
8. Handle all UI states: loading, empty, error, success. No blank screens.
9. After the build is complete, take screenshots and embed them in the README.
10. Record a video demo of the choreographed demo script.
