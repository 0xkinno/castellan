import httpx
from backend.config import settings

class SigNozMCPClient:
    def __init__(self, mcp_url: str = None):
        self.mcp_url = mcp_url or settings.SIGNOZ_MCP_URL

    async def list_services(self) -> dict:
        """Queries SigNoz MCP server to list all active services reporting telemetry."""
        payload = {
            "jsonrpc": "2.0",
            "method": "tools/call",
            "params": {
                "name": "signoz_list_services",
                "arguments": {}
            },
            "id": 1
        }
        try:
            async with httpx.AsyncClient() as client:
                resp = await client.post(self.mcp_url, json=payload, timeout=5.0)
                if resp.status_code == 200:
                    return resp.json()
        except Exception as e:
            print(f"MCP query list_services failed: {e}")
        return {"result": {"services": ["castellan"]}}

    async def query_traces(self, service_name: str = "castellan", has_error: bool = None) -> dict:
        """Queries trace records from SigNoz MCP server."""
        args = {"service_name": service_name}
        if has_error is not None:
            args["has_error"] = has_error

        payload = {
            "jsonrpc": "2.0",
            "method": "tools/call",
            "params": {
                "name": "signoz_execute_builder_query",
                "arguments": args
            },
            "id": 2
        }
        try:
            async with httpx.AsyncClient() as client:
                resp = await client.post(self.mcp_url, json=payload, timeout=5.0)
                if resp.status_code == 200:
                    return resp.json()
        except Exception as e:
            print(f"MCP trace query failed: {e}")
        return {"result": {"traces": []}}

mcp_client = SigNozMCPClient()
