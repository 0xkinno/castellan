import asyncio
import socketio
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from backend.config import settings
from backend.database import engine, Base, get_db
from backend import models
from backend.telemetry.setup import init_telemetry

# Create FastAPI app
app = FastAPI(
    title="Castellan Governance API",
    description="The Trust Layer for Autonomous AI Agents",
    version="1.0.0"
)

# CORS middleware config
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create Socket.IO server
sio = socketio.AsyncServer(async_mode="asgi", cors_allowed_origins="*")
sio_app = socketio.ASGIApp(sio, other_asgi_app=app)

@app.on_event("startup")
async def startup_event():
    # Initialize database tables asynchronously
    try:
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
    except Exception as e:
        print(f"Database tables already present: {e}")
    
    # Initialize OTel Telemetry
    init_telemetry(app=app, engine=engine)
    
    # Start Sentinel background worker
    from backend.sentinel.detector import start_sentinel_worker
    asyncio.create_task(start_sentinel_worker(sio=sio))
    print("Database tables initialized, OTel telemetry active, and Sentinel worker running")

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "castellan"}

@app.post("/api/reset")
async def reset_database(db: AsyncSession = Depends(get_db)):
    """Truncates anomalies, incidents, and trust_history tables and resets canonical 3 agents back to 100% trust."""
    try:
        await db.execute(text("TRUNCATE TABLE anomalies, incidents, trust_history RESTART IDENTITY CASCADE;"))
        await db.execute(text("UPDATE agents SET trust_score = 1.0, status = 'healthy', total_cost = 0.0;"))
        await db.commit()
        return {"status": "success", "message": "Database reset successfully. Fleet restored to 100% trust."}
    except Exception as e:
        await db.rollback()
        return {"status": "error", "message": str(e)}

from backend.api.routes_agents import router as agents_router
from backend.api.routes_policies import router as policies_router
from backend.api.routes_trust import router as trust_router
from backend.api.routes_chronicle import router as chronicle_router

app.include_router(agents_router, prefix="/api/agents", tags=["Agents"])
app.include_router(policies_router, prefix="/api/policies", tags=["Policies"])
app.include_router(trust_router, prefix="/api/trust", tags=["Trust"])
app.include_router(chronicle_router, prefix="/api/chronicle", tags=["Chronicle"])
