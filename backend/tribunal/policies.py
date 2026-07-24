import yaml
import json
from sqlalchemy.future import select
from backend.models import Policy, Incident, Agent
from backend.tribunal.trust_score import update_agent_trust_score
from backend.tribunal.actions import execute_governance_action

DEFAULT_POLICIES = {
    "default_governance_policy": {
        "description": "Standard automated governance policy for Castellan agents",
        "rules": {
            "loop": {"action": "KILL", "severity": "CRITICAL"},
            "cost": {"action": "THROTTLE", "severity": "WARNING", "escalate_to": "KILL"},
            "hallucination": {"action": "ESCALATE", "severity": "CRITICAL"},
            "drift": {"action": "THROTTLE", "severity": "WARNING"},
            "latency": {"action": "THROTTLE", "severity": "WARNING"},
            "budget": {"action": "KILL", "severity": "CRITICAL"},
        }
    }
}

async def get_active_policy(db_session) -> dict:
    """Fetches active policy from DB or returns default fallback policy."""
    result = await db_session.execute(select(Policy).filter(Policy.is_active == True))
    policy_row = result.scalars().first()
    
    if policy_row and policy_row.rules:
        return policy_row.rules
    return DEFAULT_POLICIES["default_governance_policy"]["rules"]

async def process_governance_intervention(anomaly, db_session, sio=None):
    """Evaluates an anomaly against active policies, executes mitigation actions, and records incidents."""
    policy_rules = await get_active_policy(db_session)
    detector_type = anomaly.detector
    
    # Determine action from policy rules or recommended action fallback
    rule_config = policy_rules.get(detector_type, {})
    action = rule_config.get("action", anomaly.recommended_action)
    
    # 1. Update Trust Score
    trust_before, trust_after = await update_agent_trust_score(
        agent_id=anomaly.agent_id,
        severity=anomaly.severity,
        db_session=db_session,
        sio=sio
    )
    
    # 2. Execute Governance Action (KILL, THROTTLE, ROLLBACK, ESCALATE)
    action_result = await execute_governance_action(
        agent_id=anomaly.agent_id,
        action=action,
        db_session=db_session,
        sio=sio
    )
    
    # 3. Construct Root Cause & Damage Estimate
    root_cause = f"Sentinel detected '{anomaly.title}'. {anomaly.description}"
    damage_estimate = anomaly.evidence.get("session_cost", 0.0) if anomaly.detector in ["cost", "budget"] else 0.05
    
    # 4. Record Incident in PostgreSQL
    timeline = [
        {"step": "anomaly_detected", "detector": anomaly.detector, "severity": anomaly.severity, "trace_id": anomaly.trace_id},
        {"step": "trust_score_updated", "trust_before": trust_before, "trust_after": trust_after},
        {"step": "governance_action_executed", "action": action, "result": action_result}
    ]
    
    incident = Incident(
        session_id=anomaly.session_id,
        agent_id=anomaly.agent_id,
        anomaly_id=anomaly.id,
        policy_name="default_governance_policy",
        action_taken=action.lower(),
        trust_before=trust_before,
        trust_after=trust_after,
        root_cause=root_cause,
        damage_estimate=damage_estimate,
        resolution_ms=120.0,
        timeline=timeline
    )
    
    db_session.add(incident)
    await db_session.commit()
    await db_session.refresh(incident)
    
    # 5. Emit Socket.IO incident created event
    if sio:
        try:
            await sio.emit("incident_created", {
                "id": str(incident.id),
                "session_id": incident.session_id,
                "agent_id": str(incident.agent_id),
                "action_taken": incident.action_taken,
                "trust_before": incident.trust_before,
                "trust_after": incident.trust_after,
                "root_cause": incident.root_cause,
                "created_at": incident.created_at.isoformat()
            })
        except Exception as e:
            print(f"Error emitting Socket.IO incident event: {e}")
            
    print(f"[TRIBUNAL GOVERNANCE INTERVENTION] Action '{action}' executed for Agent {anomaly.agent_id}")
    return incident
