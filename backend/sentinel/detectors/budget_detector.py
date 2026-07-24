from collections import defaultdict

class BudgetDetector:
    def __init__(self, session_budget_limit: float = 0.05):
        self.session_budget_limit = session_budget_limit
        self.session_costs = defaultdict(float)

    def analyze(self, span_data: dict) -> dict | None:
        """Analyzes cumulative session spending against hard budget limit."""
        attrs = span_data.get("attributes", {})
        cost = attrs.get("gen_ai.response.cost", 0.0)
        session_id = attrs.get("agent.session_id", "default_session")
        
        if cost <= 0:
            return None
            
        self.session_costs[session_id] += cost
        total_session_cost = self.session_costs[session_id]
        
        if total_session_cost >= self.session_budget_limit:
            return {
                "detector": "budget",
                "severity": "CRITICAL",
                "title": "Session Budget Ceiling Exceeded",
                "description": f"Cumulative session cost ${total_session_cost:.5f} breached max ceiling of ${self.session_budget_limit:.5f}.",
                "evidence": {
                    "session_cost": total_session_cost,
                    "budget_limit": self.session_budget_limit
                },
                "recommended_action": "KILL",
                "trace_id": span_data.get("context", {}).get("trace_id"),
                "span_id": span_data.get("context", {}).get("span_id"),
            }
        return None
