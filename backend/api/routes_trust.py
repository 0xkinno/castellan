from fastapi import APIRouter, Depends
from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from backend.database import get_db
from backend.models import Agent, TrustHistory, Anomaly

router = APIRouter()

@router.get("/overview")
async def get_trust_overview(db: AsyncSession = Depends(get_db)):
    """Computes global trust score and summary metrics across active agents."""
    agents_res = await db.execute(select(Agent).limit(50))
    agents = agents_res.scalars().all()
    
    if not agents:
        return {
            "global_trust_score": 1.0,
            "total_agents": 0,
            "healthy_agents": 0,
            "throttled_agents": 0,
            "killed_agents": 0,
            "total_anomalies": 0
        }
        
    global_score = sum(a.trust_score for a in agents) / len(agents) if agents else 1.0
    healthy = sum(1 for a in agents if a.status == "healthy")
    throttled = sum(1 for a in agents if a.status == "throttled")
    killed = sum(1 for a in agents if a.status == "killed")
    
    anomalies_res = await db.execute(select(Anomaly).limit(50))
    anomalies = anomalies_res.scalars().all()
    
    return {
        "global_trust_score": round(global_score, 2),
        "total_agents": len(agents),
        "healthy_agents": healthy,
        "throttled_agents": throttled,
        "killed_agents": killed,
        "total_anomalies": len(anomalies)
    }

@router.get("/history")
async def get_trust_history(db: AsyncSession = Depends(get_db)):
    """Retrieves chronological trust score history limited to 50 records."""
    result = await db.execute(select(TrustHistory).order_by(TrustHistory.recorded_at.asc()).limit(50))
    history = result.scalars().all()
    
    return [
        {
            "id": str(h.id),
            "agent_id": str(h.agent_id) if h.agent_id else None,
            "score": h.score,
            "recorded_at": h.recorded_at.isoformat()
        }
        for h in history
    ]
