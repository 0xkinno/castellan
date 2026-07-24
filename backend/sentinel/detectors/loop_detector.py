from collections import defaultdict
import time

class LoopDetector:
    def __init__(self, threshold: int = 3, window_seconds: float = 30.0):
        self.threshold = threshold
        self.window_seconds = window_seconds
        # Storage: session_id -> list of (tool_name, params_str, timestamp)
        self.tool_history = defaultdict(list)

    def analyze(self, span_data: dict) -> dict | None:
        """Analyzes finished span for repetitive tool execution loops."""
        name = span_data.get("name", "")
        if not name.startswith("tool_call:"):
            return None
            
        tool_name = name.split("tool_call:", 1)[1]
        session_id = span_data.get("attributes", {}).get("agent.session_id", "default_session")
        params_str = span_data.get("attributes", {}).get("gen_ai.tool.parameters", "")
        now = time.time()
        
        # Clean up old entries outside window
        history = [item for item in self.tool_history[session_id] if now - item[2] <= self.window_seconds]
        history.append((tool_name, params_str, now))
        self.tool_history[session_id] = history
        
        # Count identical recent tool calls
        identical_count = sum(1 for t, p, _ in history if t == tool_name and p == params_str)
        
        if identical_count >= self.threshold:
            return {
                "detector": "loop",
                "severity": "CRITICAL",
                "title": "Infinite Tool Loop Detected",
                "description": f"Agent executed tool '{tool_name}' {identical_count} times recursively within {self.window_seconds}s.",
                "evidence": {
                    "tool_name": tool_name,
                    "parameters": params_str,
                    "count": identical_count,
                    "window_seconds": self.window_seconds
                },
                "recommended_action": "KILL",
                "trace_id": span_data.get("context", {}).get("trace_id"),
                "span_id": span_data.get("context", {}).get("span_id"),
            }
        return None
