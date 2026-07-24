from collections import defaultdict

# Baseline expected tool sequences per agent type
BASELINE_SEQUENCES = {
    "customer_support": ["search_faq", "database_query", "send_email"],
    "code_reviewer": ["fetch_pr_diff", "comment_on_pr", "approve_pr"],
    "data_pipeline": ["fetch_data_batch", "transform_records", "save_to_warehouse"],
}

def jaccard_similarity(seq1: list, seq2: list) -> float:
    set1, set2 = set(seq1), set(seq2)
    if not set1 and not set2:
        return 1.0
    intersection = len(set1.intersection(set2))
    union = len(set1.union(set2))
    return intersection / union if union > 0 else 0.0

class DriftDetector:
    def __init__(self):
        self.session_sequences = defaultdict(list)

    def analyze(self, span_data: dict) -> dict | None:
        """Analyzes tool call sequence drift against baseline expected workflows."""
        name = span_data.get("name", "")
        if not name.startswith("tool_call:"):
            return None
            
        tool_name = name.split("tool_call:", 1)[1]
        attrs = span_data.get("attributes", {})
        session_id = attrs.get("agent.session_id", "default_session")
        
        # Determine agent type from session ID or attributes
        agent_type = "customer_support"
        if session_id.startswith("cr-"):
            agent_type = "code_reviewer"
        elif session_id.startswith("dp-"):
            agent_type = "data_pipeline"
            
        self.session_sequences[session_id].append(tool_name)
        current_seq = self.session_sequences[session_id]
        expected_seq = BASELINE_SEQUENCES.get(agent_type, [])
        
        if len(current_seq) >= 3:
            similarity = jaccard_similarity(current_seq, expected_seq)
            if similarity < 0.4:
                return {
                    "detector": "drift",
                    "severity": "WARNING",
                    "title": "Behavioral Sequence Drift Detected",
                    "description": f"Tool execution sequence {current_seq} drifted significantly from expected baseline {expected_seq} (similarity: {similarity:.2f}).",
                    "evidence": {
                        "current_sequence": current_seq,
                        "expected_sequence": expected_seq,
                        "similarity_score": similarity
                    },
                    "recommended_action": "THROTTLE",
                    "trace_id": span_data.get("context", {}).get("trace_id"),
                    "span_id": span_data.get("context", {}).get("span_id"),
                }
        return None
