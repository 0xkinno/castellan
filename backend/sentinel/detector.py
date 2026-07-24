import asyncio
import uuid
from sqlalchemy.future import select
from backend.database import async_session
from backend.models import Agent, Anomaly
from backend.telemetry.setup import sentinel_queue
from backend.sentinel.detectors.loop_detector import LoopDetector
from backend.sentinel.detectors.cost_detector import CostDetector
from backend.sentinel.detectors.hallucination_detector import HallucinationDetector
from backend.sentinel.detectors.drift_detector import DriftDetector
from backend.sentinel.detectors.latency_detector import LatencyDetector
from backend.sentinel.detectors.budget_detector import BudgetDetector

# Instantiate detectors
detectors = [
    LoopDetector(),
    CostDetector(),
    HallucinationDetector(),
    DriftDetector(),
    LatencyDetector(),
    BudgetDetector(),
]

async def process_span(span_data: dict, sio=None):
    """Feeds a single span through all detectors and records/emits anomalies."""
    session_id = span_data.get("attributes", {}).get("agent.session_id", "default_session")
    agent_id_str = span_data.get("attributes", {}).get("agent.id")
    
    for detector in detectors:
        anomaly_data = detector.analyze(span_data)
        if anomaly_data:
            print(f"[SENTINEL ANOMALY DETECTED] [{anomaly_data['detector'].upper()}]: {anomaly_data['title']}")
            
            async with async_session() as db:
                agent_uuid = None
                if agent_id_str:
                    try:
                        agent_uuid = uuid.UUID(agent_id_str)
                    except ValueError:
                        pass
                        
                if not agent_uuid:
                    # Fallback lookup agent by session type
                    agent_type = "customer_support"
                    if session_id.startswith("cr-"):
                        agent_type = "code_reviewer"
                    elif session_id.startswith("dp-"):
                        agent_type = "data_pipeline"
                    
                    res = await db.execute(select(Agent).filter(Agent.type == agent_type))
                    agent_row = res.scalars().first()
                    if agent_row:
                        agent_uuid = agent_row.id
                    else:
                        new_agent = Agent(name="Default Agent", type=agent_type, status="healthy")
                        db.add(new_agent)
                        await db.commit()
                        await db.refresh(new_agent)
                        agent_uuid = new_agent.id

                # Save Anomaly record in PostgreSQL
                anomaly_record = Anomaly(
                    session_id=session_id,
                    agent_id=agent_uuid,
                    detector=anomaly_data["detector"],
                    severity=anomaly_data["severity"],
                    title=anomaly_data["title"],
                    description=anomaly_data["description"],
                    evidence=anomaly_data["evidence"],
                    recommended_action=anomaly_data["recommended_action"],
                    trace_id=anomaly_data.get("trace_id"),
                    span_id=anomaly_data.get("span_id")
                )
                db.add(anomaly_record)
                await db.commit()
                await db.refresh(anomaly_record)
                
                # Emit Socket.IO event to frontend dashboard
                payload = {
                    "id": str(anomaly_record.id),
                    "session_id": session_id,
                    "agent_id": str(agent_uuid),
                    "detector": anomaly_data["detector"],
                    "severity": anomaly_data["severity"],
                    "title": anomaly_data["title"],
                    "description": anomaly_data["description"],
                    "evidence": anomaly_data["evidence"],
                    "recommended_action": anomaly_data["recommended_action"],
                    "created_at": anomaly_record.created_at.isoformat()
                }
                
                if sio:
                    try:
                        await sio.emit("anomaly_detected", payload)
                    except Exception as e:
                        print(f"Error emitting Socket.IO anomaly event: {e}")
                        
                # Invoke Tribunal governance engine to process intervention
                try:
                    from backend.tribunal.policies import process_governance_intervention
                    await process_governance_intervention(anomaly_record, db, sio=sio)
                except Exception as e:
                    print(f"Error executing governance intervention: {e}")

async def start_sentinel_worker(sio=None):
    """Background task loop consuming spans from the OTel sentinel queue."""
    print("[SENTINEL] Sentinel Anomaly Detection Worker active and watching telemetry queue...")
    while True:
        try:
            span_data = await sentinel_queue.get()
            await process_span(span_data, sio=sio)
            sentinel_queue.task_done()
        except asyncio.CancelledError:
            break
        except Exception as e:
            print(f"Error in Sentinel worker loop: {e}")
            await asyncio.sleep(0.1)
