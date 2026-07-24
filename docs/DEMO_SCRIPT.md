# Castellan — Hackathon Demo Script & Walkthrough

Welcome to **Castellan**, the real-time trust and governance layer for autonomous AI agents, built for the **Agents of SigNoz** hackathon.

---

## 1. Executive Summary & Problem

As AI agents transition from simple chatbots to autonomous execution systems (calling APIs, querying databases, running code), traditional monitoring falls short.
Agents experience unique failure modes:
1. **Infinite Tool Loops:** Recursive tool execution calling identical endpoints.
2. **Cost Acceleration Spikes:** Unbounded token usage burning thousands of dollars.
3. **Schema Hallucinations:** Parameter corruption causing catastrophic downstream execution failures.
4. **Behavioral Drift:** Deviation from expected multi-step workflows.

**Castellan** solves this by unifying **Sentinel** (real-time OpenTelemetry span anomaly detector), **Tribunal** (policy-driven autonomous governor), and **Chronicle** (visual decision replay and executive audit engine).

---

## 2. Step-by-Step Demo Walkthrough

### Step 1: Open the Landing Page
1. Navigate to [`http://localhost:3000`](http://localhost:3000).
2. Point out the dark editorial gold aesthetic and custom AI-generated artwork (`sentinel_art.jpg`, `tribunal_art.jpg`, `chronicle_art.jpg`).
3. Click through the **Interactive Live Intervention Timeline** to demonstrate 120ms intervention latency.
4. Click **Launch Governance Dashboard**.

### Step 2: Explore the Trust Overview Dashboard
1. Navigate to [`http://localhost:3000/dashboard`](http://localhost:3000/dashboard).
2. Note the **Global Trust Score (100%)**, Active Fleet Cards, and Live Sentinel Feed.
3. Click the **"⚡ Trigger Tool Loop"** simulation button.
4. Observe the immediate visual feedback:
   - Sentinel intercepts 3+ repetitive tool calls in real time.
   - Socket.IO emits a `CRITICAL` anomaly event to the feed.
   - Tribunal executes a `KILL` action on the Code Reviewer Agent.
   - Global Trust Score drops to 75%, and agent status switches to `KILLED`.

### Step 3: Inspect the Agent Fleet & Governance Override
1. Navigate to [`http://localhost:3000/dashboard/agents`](http://localhost:3000/dashboard/agents).
2. View the Code Reviewer agent status (`KILLED`).
3. Click **UNPAUSE / RESTORE** to override governance and restore the agent to `HEALTHY`.

### Step 4: Chronicle Decision Replay & Executive PDF Export
1. Navigate to [`http://localhost:3000/dashboard/chronicle`](http://localhost:3000/dashboard/chronicle).
2. View the recorded incident log.
3. Point out the **Prevented Loss (+$50.00)** calculation.
4. Click **PDF REPORT** to download the ReportLab executive audit PDF.

### Step 5: SigNoz Telemetry & MCP Correlation
1. Open [`http://localhost:8080`](http://localhost:8080) to inspect raw OpenTelemetry spans in SigNoz.
2. Search for service `castellan` in the Traces Explorer.
3. Observe trace spans carrying `gen_ai.tool.name`, `gen_ai.usage.total_tokens`, and `gen_ai.response.cost` semantic attributes.
