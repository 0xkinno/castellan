from sqlalchemy.future import select
from backend.models import Agent, TrustHistory

async def update_agent_trust_score(agent_id, severity: str, db_session, sio=None) -> tuple[float, float]:
    """Updates agent trust score, clamps between 0.0 and 1.0, and records history."""
    result = await db_session.execute(select(Agent).filter(Agent.id == agent_id))
    agent = result.scalars().first()
    
    if not agent:
        return 1.0, 1.0
        
    trust_before = agent.trust_score
    penalty = 0.25 if severity == "CRITICAL" else 0.10
    
    trust_after = max(0.0, min(1.0, trust_before - penalty))
    agent.trust_score = trust_after
    
    # Add Trust History record
    history = TrustHistory(agent_id=agent.id, score=trust_after)
    db_session.add(history)
    await db_session.commit()
    await db_session.refresh(agent)
    
    # Emit Socket.IO event for real-time dashboard UI
    if sio:
        try:
            await sio.emit("trust_score_updated", {
                "agent_id": str(agent.id),
                "agent_name": agent.name,
                "trust_before": trust_before,
                "trust_after": trust_after,
                "penalty": penalty
            })
        except Exception as e:
            print(f"Error emitting trust score Socket.IO event: {e}")
            
    return trust_before, trust_after
