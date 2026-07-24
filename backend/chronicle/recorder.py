import uuid
from sqlalchemy.future import select
from backend.models import Incident, Anomaly

async def record_incident(session_id: str, agent_id: str, anomaly_id: str, policy_name: str, action_taken: str, trust_before: float, trust_after: float, root_cause: str, damage_estimate: float, timeline: list, db_session) -> Incident:
    """Stores a complete governance incident record in PostgreSQL."""
    incident = Incident(
        session_id=session_id,
        agent_id=uuid.UUID(agent_id),
        anomaly_id=uuid.UUID(anomaly_id),
        policy_name=policy_name,
        action_taken=action_taken,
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
    return incident
