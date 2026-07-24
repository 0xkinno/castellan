from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import BaseModel
from backend.database import get_db
from backend.models import Policy
from backend.tribunal.policies import DEFAULT_POLICIES

router = APIRouter()

class PolicyUpdateRequest(BaseModel):
    name: str
    description: str = ""
    rules: dict
    is_active: bool = True

@router.get("/")
async def list_policies(db: AsyncSession = Depends(get_db)):
    """Lists active governance policies."""
    result = await db.execute(select(Policy))
    policies = result.scalars().all()
    if not policies:
        # Seed default policy
        def_pol = Policy(
            name="default_governance_policy",
            description=DEFAULT_POLICIES["default_governance_policy"]["description"],
            rules=DEFAULT_POLICIES["default_governance_policy"]["rules"],
            is_active=True
        )
        db.add(def_pol)
        await db.commit()
        await db.refresh(def_pol)
        policies = [def_pol]
        
    return [
        {
            "id": str(p.id),
            "name": p.name,
            "description": p.description,
            "rules": p.rules,
            "is_active": p.is_active,
            "created_at": p.created_at.isoformat()
        }
        for p in policies
    ]

@router.post("/")
async def create_or_update_policy(req: PolicyUpdateRequest, db: AsyncSession = Depends(get_db)):
    """Creates or updates a governance policy."""
    result = await db.execute(select(Policy).filter(Policy.name == req.name))
    policy = result.scalars().first()
    
    if policy:
        policy.description = req.description
        policy.rules = req.rules
        policy.is_active = req.is_active
    else:
        policy = Policy(
            name=req.name,
            description=req.description,
            rules=req.rules,
            is_active=req.is_active
        )
        db.add(policy)
        
    await db.commit()
    await db.refresh(policy)
    return {"status": "success", "policy_id": str(policy.id)}
