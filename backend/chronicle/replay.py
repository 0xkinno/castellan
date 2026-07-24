import uuid
from sqlalchemy.future import select
from backend.models import Incident, Anomaly, Agent

async def get_incident_replay(incident_id: str, db_session) -> dict:
    """Reconstructs the full step-by-step decision replay timeline for an incident."""
    try:
        inc_uuid = uuid.UUID(incident_id)
    except ValueError:
        return {"error": "Invalid Incident UUID"}
        
    result = await db_session.execute(select(Incident).filter(Incident.id == inc_uuid))
    incident = result.scalars().first()
    if not incident:
        return {"error": "Incident not found"}
        
    anomaly_res = await db_session.execute(select(Anomaly).filter(Anomaly.id == incident.anomaly_id))
    anomaly = anomaly_res.scalars().first()
    
    agent_res = await db_session.execute(select(Agent).filter(Agent.id == incident.agent_id))
    agent = agent_res.scalars().first()
    
    # Calculate prevented financial damage
    prevented_cost = 50.0 if incident.action_taken.lower() == "kill" else 15.0
    
    explanation = (
        f"At {incident.created_at.strftime('%H:%M:%S UTC')}, Agent '{agent.name if agent else 'Unknown'}' "
        f"triggered a {incident.action_taken.upper()} intervention due to a {anomaly.detector if anomaly else 'security'} anomaly. "
        f"{incident.root_cause} Tribunal intervention prevented an estimated ${prevented_cost:.2f} in runaway LLM billing and downstream system damage."
    )
    
    return {
        "incident_id": str(incident.id),
        "session_id": incident.session_id,
        "agent": {
            "id": str(agent.id) if agent else None,
            "name": agent.name if agent else "Unknown",
            "type": agent.type if agent else "unknown"
        },
        "anomaly": {
            "id": str(anomaly.id) if anomaly else None,
            "title": anomaly.title if anomaly else "Anomaly",
            "detector": anomaly.detector if anomaly else "unknown",
            "severity": anomaly.severity if anomaly else "CRITICAL",
            "evidence": anomaly.evidence if anomaly else {}
        },
        "action_taken": incident.action_taken,
        "trust_before": incident.trust_before,
        "trust_after": incident.trust_after,
        "damage_estimate": incident.damage_estimate,
        "prevented_cost": prevented_cost,
        "resolution_ms": incident.resolution_ms,
        "explanation": explanation,
        "timeline": incident.timeline,
        "created_at": incident.created_at.isoformat()
    }
