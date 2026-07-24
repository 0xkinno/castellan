from collections import defaultdict
import time

class CostDetector:
    def __init__(self, single_call_threshold: float = 0.002, session_cost_threshold: float = 0.01):
        self.single_call_threshold = single_call_threshold
        self.session_cost_threshold = session_cost_threshold
        self.session_costs = defaultdict(float)

    def analyze(self, span_data: dict) -> dict | None:
        """Analyzes span data for cost spikes or excessive token usage."""
        attrs = span_data.get("attributes", {})
        cost = attrs.get("gen_ai.response.cost", 0.0)
        session_id = attrs.get("agent.session_id", "default_session")
        
        if cost <= 0:
            return None
            
        self.session_costs[session_id] += cost
        total_session_cost = self.session_costs[session_id]
        
        if cost >= self.single_call_threshold or total_session_cost >= self.session_cost_threshold:
            return {
                "detector": "cost",
                "severity": "CRITICAL" if total_session_cost >= self.session_cost_threshold * 2 else "WARNING",
                "title": "Cost Runaway Spike Detected",
                "description": f"Agent generated rapid token cost spike: call cost ${cost:.5f}, total session cost ${total_session_cost:.5f}.",
                "evidence": {
                    "call_cost": cost,
                    "session_cost": total_session_cost,
                    "prompt_tokens": attrs.get("gen_ai.usage.prompt_tokens", 0),
                    "completion_tokens": attrs.get("gen_ai.usage.completion_tokens", 0)
                },
                "recommended_action": "THROTTLE" if total_session_cost < self.session_cost_threshold * 2 else "KILL",
                "trace_id": span_data.get("context", {}).get("trace_id"),
                "span_id": span_data.get("context", {}).get("span_id"),
            }
        return None
