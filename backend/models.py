import uuid
from datetime import datetime
from sqlalchemy import Column, String, Float, DateTime, Boolean, ForeignKey, Text
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
from backend.database import Base

class Agent(Base):
    __tablename__ = "agents"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String, nullable=False)
    type = Column(String, nullable=False)  # customer_support, code_reviewer, data_pipeline
    status = Column(String, nullable=False, default="healthy")  # healthy, throttled, killed, paused
    session_id = Column(String, nullable=True)
    trust_score = Column(Float, default=1.0)
    total_cost = Column(Float, default=0.0)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    anomalies = relationship("Anomaly", back_populates="agent")
    incidents = relationship("Incident", back_populates="agent")
    trust_history = relationship("TrustHistory", back_populates="agent")

class Anomaly(Base):
    __tablename__ = "anomalies"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    session_id = Column(String, nullable=False)
    agent_id = Column(UUID(as_uuid=True), ForeignKey("agents.id"), nullable=False)
    detector = Column(String, nullable=False)  # loop, cost, hallucination, drift, latency, budget
    severity = Column(String, nullable=False)  # WARNING, CRITICAL
    title = Column(String, nullable=False)
    description = Column(Text, nullable=False)
    evidence = Column(JSONB, nullable=False)  # JSON structure containing span data, parameters, etc.
    recommended_action = Column(String, nullable=False)  # THROTTLE, KILL, ROLLBACK, ESCALATE
    trace_id = Column(String, nullable=True)
    span_id = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    agent = relationship("Agent", back_populates="anomalies")
    incident = relationship("Incident", back_populates="anomaly", uselist=False)

class Incident(Base):
    __tablename__ = "incidents"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    session_id = Column(String, nullable=False)
    agent_id = Column(UUID(as_uuid=True), ForeignKey("agents.id"), nullable=False)
    anomaly_id = Column(UUID(as_uuid=True), ForeignKey("anomalies.id"), nullable=False)
    policy_name = Column(String, nullable=False)
    action_taken = Column(String, nullable=False)  # kill, throttle, rollback, escalate
    trust_before = Column(Float, nullable=False)
    trust_after = Column(Float, nullable=False)
    root_cause = Column(Text, nullable=False)
    damage_estimate = Column(Float, default=0.0)
    resolution_ms = Column(Float, default=0.0)
    timeline = Column(JSONB, nullable=False)  # Chronological list of steps/spans leading to incident
    created_at = Column(DateTime, default=datetime.utcnow)

    agent = relationship("Agent", back_populates="incidents")
    anomaly = relationship("Anomaly", back_populates="incident")

class Policy(Base):
    __tablename__ = "policies"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String, unique=True, nullable=False)
    description = Column(Text, nullable=True)
    rules = Column(JSONB, nullable=False)  # dict of governance rules (e.g. thresholds, limits)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class TrustHistory(Base):
    __tablename__ = "trust_history"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    agent_id = Column(UUID(as_uuid=True), ForeignKey("agents.id"), nullable=True)  # Nullable for global score
    score = Column(Float, nullable=False)
    recorded_at = Column(DateTime, default=datetime.utcnow)

    agent = relationship("Agent", back_populates="trust_history")
