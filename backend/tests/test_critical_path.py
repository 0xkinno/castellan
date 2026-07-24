import pytest
from backend.agents.tools import execute_tool
from backend.sentinel.detectors.loop_detector import LoopDetector
from backend.sentinel.detectors.cost_detector import CostDetector
from backend.sentinel.detectors.hallucination_detector import HallucinationDetector
from backend.chronicle.exporter import generate_incident_pdf_bytes

def test_tool_execution_and_schema_validation():
    """Tests normal tool execution and validation errors."""
    res = execute_tool("search_faq", {"query": "How to refund?"})
    assert res["status"] == "success"
    assert "results" in res

    with pytest.raises(Exception):
        execute_tool("search_faq", {"invalid_param": 123})

def test_loop_detector():
    """Tests Sentinel loop detector triggering threshold."""
    detector = LoopDetector(threshold=3, window_seconds=30.0)
    span = {
        "name": "tool_call:fetch_pr_diff",
        "attributes": {"agent.session_id": "test_sess", "gen_ai.tool.parameters": '{"pr_id": 1}'},
        "context": {"trace_id": "t1", "span_id": "s1"}
    }
    
    assert detector.analyze(span) is None
    assert detector.analyze(span) is None
    res = detector.analyze(span)
    assert res is not None
    assert res["detector"] == "loop"
    assert res["severity"] == "CRITICAL"
    assert res["recommended_action"] == "KILL"

def test_cost_detector():
    """Tests cost spike anomaly detection."""
    detector = CostDetector(single_call_threshold=0.002, session_cost_threshold=0.01)
    span = {
        "name": "llm_call",
        "attributes": {"agent.session_id": "cost_sess", "gen_ai.response.cost": 0.05},
        "context": {"trace_id": "t2", "span_id": "s2"}
    }
    res = detector.analyze(span)
    assert res is not None
    assert res["detector"] == "cost"

def test_pdf_exporter():
    """Tests ReportLab executive PDF generation."""
    mock_incident = {
        "incident_id": "inc_12345678",
        "session_id": "sess_123",
        "agent": {"name": "Test Agent", "type": "customer_support"},
        "anomaly": {"severity": "CRITICAL"},
        "action_taken": "kill",
        "trust_before": 1.0,
        "trust_after": 0.75,
        "prevented_cost": 50.0,
        "resolution_ms": 120.0,
        "explanation": "Test root cause explanation",
        "timeline": [{"step": "anomaly_detected", "detector": "loop"}],
        "created_at": "2026-07-24T14:00:00"
    }
    pdf_bytes = generate_incident_pdf_bytes(mock_incident)
    assert len(pdf_bytes) > 0
    assert pdf_bytes.startswith(b"%PDF")
