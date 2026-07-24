import json
import httpx
import os
from backend.config import settings

DASHBOARD_PAYLOAD = {
    "title": "Castellan Agent Governance",
    "description": "Real-time trust, cost, and RED performance metrics for autonomous AI agents.",
    "tags": ["castellan", "governance", "ai-agents"],
    "data": {
        "title": "Castellan Agent Governance",
        "description": "Real-time trust, cost, and RED performance metrics for autonomous AI agents.",
        "tags": ["castellan", "governance", "ai-agents"],
        "variables": [
            {
                "name": "agent_name",
                "type": "textbox",
                "label": "Agent Name",
                "defaultValue": "",
                "description": "Filter by specific agent name"
            }
        ],
        "widgets": [
            {
                "id": "kpi_sessions",
                "name": "Total Agent Sessions",
                "description": "Cumulative number of agent execution sessions",
                "type": "value",
                "query": "SELECT count() as value FROM signoz_traces.signoz_index_v2 WHERE serviceName = 'castellan' AND name LIKE 'agent_session:%'",
                "layout": {"x": 0, "y": 0, "w": 4, "h": 2}
            },
            {
                "id": "kpi_cost",
                "name": "Total Accumulated Cost",
                "description": "Cumulative LLM token costs in USD",
                "type": "value",
                "query": "SELECT sum(value) as value FROM signoz_metrics.samples WHERE metric_name = 'gen_ai_token_cost'",
                "layout": {"x": 4, "y": 0, "w": 4, "h": 2}
            },
            {
                "id": "kpi_errors",
                "name": "Total Blocked Anomalies",
                "description": "Total count of security anomalies intercepted",
                "type": "value",
                "query": "SELECT count() as value FROM signoz_traces.signoz_index_v2 WHERE serviceName = 'castellan' AND hasError = true",
                "layout": {"x": 8, "y": 0, "w": 4, "h": 2}
            },
            {
                "id": "graph_rate",
                "name": "Agent Execution Rate",
                "description": "Requests per second (Rps)",
                "type": "time_series",
                "query": "SELECT toStartOfInterval(timestamp, INTERVAL 1 MINUTE) as time, count() / 60 as value FROM signoz_traces.signoz_index_v2 WHERE serviceName = 'castellan' GROUP BY time ORDER BY time",
                "layout": {"x": 0, "y": 2, "w": 6, "h": 4}
            },
            {
                "id": "graph_latency",
                "name": "Agent Execution Latency (p95)",
                "description": "95th percentile latency of agent sessions",
                "type": "time_series",
                "query": "SELECT toStartOfInterval(timestamp, INTERVAL 1 MINUTE) as time, quantile(0.95)(durationNano) / 1000000 as value FROM signoz_traces.signoz_index_v2 WHERE serviceName = 'castellan' GROUP BY time ORDER BY time",
                "layout": {"x": 6, "y": 2, "w": 6, "h": 4}
            },
            {
                "id": "graph_cost",
                "name": "LLM Token Cost Over Time",
                "description": "Cost acceleration chart in USD",
                "type": "time_series",
                "query": "SELECT toStartOfInterval(timestamp, INTERVAL 1 MINUTE) as time, sum(value) as value FROM signoz_metrics.samples WHERE metric_name = 'gen_ai_token_cost' GROUP BY time ORDER BY time",
                "layout": {"x": 0, "y": 6, "w": 12, "h": 4}
            }
        ],
        "layout": [
            {"widgetId": "kpi_sessions", "x": 0, "y": 0, "w": 4, "h": 2},
            {"widgetId": "kpi_cost", "x": 4, "y": 0, "w": 4, "h": 2},
            {"widgetId": "kpi_errors", "x": 8, "y": 0, "w": 4, "h": 2},
            {"widgetId": "graph_rate", "x": 0, "y": 2, "w": 6, "h": 4},
            {"widgetId": "graph_latency", "x": 6, "y": 2, "w": 6, "h": 4},
            {"widgetId": "graph_cost", "x": 0, "y": 6, "w": 12, "h": 4}
        ]
    }
}

async def provision_dashboards():
    """Provisions the Castellan dashboard in SigNoz or exports to file if offline."""
    print("Provisioning Castellan dashboards...")
    
    # Ensure directories exist
    os.makedirs("docs", exist_ok=True)
    
    # Save a local JSON copy for reference or manual import
    with open("docs/castellan_dashboard.json", "w") as f:
        json.dump(DASHBOARD_PAYLOAD, f, indent=2)
    print("Exported local dashboard template to docs/castellan_dashboard.json")

    if not settings.SIGNOZ_API_KEY:
        print("SIGNOZ_API_KEY is not set. Skipping automatic SigNoz UI synchronization.")
        print("To load, you can import 'docs/castellan_dashboard.json' in your SigNoz UI Dashboard tab.")
        return False
        
    url = f"{settings.SIGNOZ_UI_URL}/api/v1/dashboards"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {settings.SIGNOZ_API_KEY}"
    }
    
    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(url, json=DASHBOARD_PAYLOAD, headers=headers, timeout=10.0)
            if response.status_code in [200, 201]:
                print("Dashboard successfully provisioned in SigNoz UI!")
                return True
            else:
                print(f"Failed to provision dashboard in SigNoz (HTTP {response.status_code}): {response.text}")
                return False
    except Exception as e:
        print(f"Error provisioning dashboard in SigNoz: {e}")
        return False

if __name__ == "__main__":
    import asyncio
    asyncio.run(provision_dashboards())
