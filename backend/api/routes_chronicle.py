from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from backend.database import get_db
from backend.models import Incident
from backend.chronicle.replay import get_incident_replay
from backend.chronicle.exporter import generate_incident_pdf_bytes

router = APIRouter()

@router.get("/incidents")
async def list_incidents(db: AsyncSession = Depends(get_db)):
    """Lists recorded governance incidents (limited to 50)."""
    result = await db.execute(select(Incident).order_by(Incident.created_at.desc()).limit(50))
    incidents = result.scalars().all()
    
    return [
        {
            "id": str(inc.id),
            "session_id": inc.session_id,
            "agent_id": str(inc.agent_id),
            "anomaly_id": str(inc.anomaly_id),
            "policy_name": inc.policy_name,
            "action_taken": inc.action_taken,
            "trust_before": inc.trust_before,
            "trust_after": inc.trust_after,
            "root_cause": inc.root_cause,
            "damage_estimate": inc.damage_estimate,
            "created_at": inc.created_at.isoformat()
        }
        for inc in incidents
    ]

@router.get("/incidents/{incident_id}")
async def get_incident_replay_endpoint(incident_id: str, db: AsyncSession = Depends(get_db)):
    """Retrieves full decision replay timeline and root-cause analysis for an incident."""
    replay_data = await get_incident_replay(incident_id, db)
    if "error" in replay_data:
        raise HTTPException(status_code=404, detail=replay_data["error"])
    return replay_data

@router.get("/incidents/{incident_id}/pdf")
async def download_incident_pdf(incident_id: str, db: AsyncSession = Depends(get_db)):
    """Generates and returns downloadable PDF audit report."""
    replay_data = await get_incident_replay(incident_id, db)
    if "error" in replay_data:
        raise HTTPException(status_code=404, detail=replay_data["error"])
        
    pdf_bytes = generate_incident_pdf_bytes(replay_data)
    
    return Response(
        content=pdf_bytes,
        media_type="application/pdf",
        headers={
            "Content-Disposition": f"attachment; filename=castellan_incident_{incident_id[:8]}.pdf"
        }
    )
