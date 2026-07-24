class LatencyDetector:
    def __init__(self, threshold_ms: float = 5000.0):
        self.threshold_ms = threshold_ms

    def analyze(self, span_data: dict) -> dict | None:
        """Analyzes span duration for latency degradation or timeouts."""
        start_time = span_data.get("start_time", 0)
        end_time = span_data.get("end_time", 0)
        
        if not start_time or not end_time:
            return None
            
        # Nanoseconds to milliseconds
        duration_ms = (end_time - start_time) / 1_000_000.0
        
        if duration_ms >= self.threshold_ms:
            tool_or_span_name = span_data.get("name", "operation")
            
            return {
                "detector": "latency",
                "severity": "WARNING" if duration_ms < 8000 else "CRITICAL",
                "title": "Latency Degradation Spike Detected",
                "description": f"Operation '{tool_or_span_name}' took {duration_ms:.1f}ms, exceeding maximum threshold of {self.threshold_ms}ms.",
                "evidence": {
                    "operation_name": tool_or_span_name,
                    "duration_ms": duration_ms,
                    "threshold_ms": self.threshold_ms
                },
                "recommended_action": "THROTTLE",
                "trace_id": span_data.get("context", {}).get("trace_id"),
                "span_id": span_data.get("context", {}).get("span_id"),
            }
        return None
