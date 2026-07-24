class HallucinationDetector:
    def analyze(self, span_data: dict) -> dict | None:
        """Analyzes spans for schema validation errors or hallucinated parameters."""
        attrs = span_data.get("attributes", {})
        
        is_schema_fail = attrs.get("schema.validation_failed", False)
        error_type = attrs.get("error.type", "")
        
        if is_schema_fail or error_type == "ValidationError":
            tool_name = attrs.get("gen_ai.tool.name", span_data.get("name"))
            params = attrs.get("gen_ai.tool.parameters", "{}")
            
            return {
                "detector": "hallucination",
                "severity": "CRITICAL",
                "title": "Tool Schema Hallucination Detected",
                "description": f"Agent hallucinated invalid parameters for tool '{tool_name}' violating Pydantic contract.",
                "evidence": {
                    "tool_name": tool_name,
                    "parameters": params,
                    "error_type": error_type
                },
                "recommended_action": "ESCALATE",
                "trace_id": span_data.get("context", {}).get("trace_id"),
                "span_id": span_data.get("context", {}).get("span_id"),
            }
        return None
