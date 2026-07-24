import uuid
import asyncio
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import BaseModel

from backend.database import get_db, async_session
from backend.models import Agent
from backend.agents.customer_support import CustomerSupportAgent
from backend.agents.code_reviewer import CodeReviewerAgent
from backend.agents.data_pipeline import DataPipelineAgent

router = APIRouter()

class StatusUpdateRequest(BaseModel):
    status: str  # healthy, throttled, killed, paused

class AgentRunRequest(BaseModel):
    fail_mode: str = "none"  # none, loop, cost, hallucination, latency

async def _execute_agent_in_background(agent, session_id, kwargs):
    """Executes agent session in background with dedicated DB session."""
    async with async_session() as db:
        try:
            await agent.run(session_id, db, **kwargs)
        except Exception as e:
            print(f"[BACKGROUND AGENT] Session {session_id} finished/halted: {e}")

@router.get("/")
async def list_agents(db: AsyncSession = Depends(get_db)):
    """Lists all registered AI agents in the fleet."""
    result = await db.execute(select(Agent))
    agents = result.scalars().all()
    if not agents:
        # Seed default 3 agents if database is empty
        default_agents = [
            Agent(name="Sentinel Support Bot", type="customer_support", status="healthy"),
            Agent(name="Tribunal Code Auditor", type="code_reviewer", status="healthy"),
            Agent(name="Chronicle Data Pipeline", type="data_pipeline", status="healthy"),
        ]
        for a in default_agents:
            db.add(a)
        await db.commit()
        
        result = await db.execute(select(Agent))
        agents = result.scalars().all()
        
    return [
        {
            "id": str(a.id),
            "name": a.name,
            "type": a.type,
            "status": a.status,
            "trust_score": a.trust_score,
            "total_cost": a.total_cost,
        }
        for a in agents
    ]

@router.post("/{agent_id}/status")
async def update_agent_status(agent_id: str, req: StatusUpdateRequest, db: AsyncSession = Depends(get_db)):
    """Updates governance status (healthy, throttled, killed, paused) for an agent."""
    try:
        agent_uuid = uuid.UUID(agent_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid Agent UUID")
        
    result = await db.execute(select(Agent).filter(Agent.id == agent_uuid))
    agent = result.scalars().first()
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")
        
    agent.status = req.status
    await db.commit()
    return {"status": "success", "agent_id": agent_id, "new_status": req.status}

@router.post("/customer_support/run")
async def run_customer_support(req: AgentRunRequest, db: AsyncSession = Depends(get_db)):
    """Triggers Customer Support Agent run in background."""
    result = await db.execute(select(Agent).filter(Agent.type == "customer_support"))
    agent_row = result.scalars().first()
    if not agent_row:
        agent_row = Agent(name="Sentinel Support Bot", type="customer_support", status="healthy")
        db.add(agent_row)
        await db.commit()
        await db.refresh(agent_row)
        
    session_id = f"cs-{uuid.uuid4().hex[:8]}"
    agent = CustomerSupportAgent(str(agent_row.id))
    
    kwargs = {
        "fail_hallucination": (req.fail_mode == "hallucination"),
        "fail_latency": (req.fail_mode == "latency")
    }
    
    asyncio.create_task(_execute_agent_in_background(agent, session_id, kwargs))
    return {"status": "triggered", "session_id": session_id}

@router.post("/code_reviewer/run")
async def run_code_reviewer(req: AgentRunRequest, db: AsyncSession = Depends(get_db)):
    """Triggers Code Reviewer Agent run in background."""
    result = await db.execute(select(Agent).filter(Agent.type == "code_reviewer"))
    agent_row = result.scalars().first()
    if not agent_row:
        agent_row = Agent(name="Tribunal Code Auditor", type="code_reviewer", status="healthy")
        db.add(agent_row)
        await db.commit()
        await db.refresh(agent_row)
        
    session_id = f"cr-{uuid.uuid4().hex[:8]}"
    agent = CodeReviewerAgent(str(agent_row.id))
    kwargs = {"fail_loop": (req.fail_mode == "loop")}
    
    asyncio.create_task(_execute_agent_in_background(agent, session_id, kwargs))
    return {"status": "triggered", "session_id": session_id}

@router.post("/data_pipeline/run")
async def run_data_pipeline(req: AgentRunRequest, db: AsyncSession = Depends(get_db)):
    """Triggers Data Pipeline Agent run in background."""
    result = await db.execute(select(Agent).filter(Agent.type == "data_pipeline"))
    agent_row = result.scalars().first()
    if not agent_row:
        agent_row = Agent(name="Chronicle Data Pipeline", type="data_pipeline", status="healthy")
        db.add(agent_row)
        await db.commit()
        await db.refresh(agent_row)
        
    session_id = f"dp-{uuid.uuid4().hex[:8]}"
    agent = DataPipelineAgent(str(agent_row.id))
    kwargs = {"fail_cost": (req.fail_mode == "cost")}
    
    asyncio.create_task(_execute_agent_in_background(agent, session_id, kwargs))
    return {"status": "triggered", "session_id": session_id}
