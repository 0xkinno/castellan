from sqlalchemy.future import select
from backend.models import Agent

async def execute_governance_action(agent_id, action: str, db_session, sio=None) -> str:
    """Executes governance action on agent record and notifies active clients."""
    result = await db_session.execute(select(Agent).filter(Agent.id == agent_id))
    agent = result.scalars().first()
    
    if not agent:
        return "Agent not found"
        
    action_upper = action.upper()
    
    if action_upper == "KILL":
        agent.status = "killed"
    elif action_upper == "THROTTLE":
        agent.status = "throttled"
    elif action_upper == "ESCALATE":
        agent.status = "paused"
    elif action_upper == "ROLLBACK":
        agent.status = "healthy"
        agent.trust_score = 0.8  # Soft reset
    else:
        agent.status = "throttled"
        
    await db_session.commit()
    await db_session.refresh(agent)
    
    # Emit status update event
    if sio:
        try:
            await sio.emit("agent_status_updated", {
                "agent_id": str(agent.id),
                "name": agent.name,
                "status": agent.status,
                "action": action_upper
            })
        except Exception as e:
            print(f"Error emitting agent status Socket.IO event: {e}")
            
    return f"Status updated to '{agent.status}'"
