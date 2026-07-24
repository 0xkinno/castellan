"use client";

import React, { useEffect, useState } from "react";
import { LineChart, Line, XAxis, YAxis, Tooltip, ResponsiveContainer } from "recharts";
import { getSocket } from "@/lib/socket";

interface TrustOverviewData {
  global_trust_score: number;
  total_agents: number;
  healthy_agents: number;
  throttled_agents: number;
  killed_agents: number;
  total_anomalies: number;
}

interface AnomalyEvent {
  id: string;
  session_id: string;
  detector: string;
  severity: string;
  title: string;
  description: string;
  recommended_action: string;
  created_at: string;
}

export default function TrustOverviewPage() {
  const [overview, setOverview] = useState<TrustOverviewData>({
    global_trust_score: 1.0,
    total_agents: 3,
    healthy_agents: 3,
    throttled_agents: 0,
    killed_agents: 0,
    total_anomalies: 0,
  });

  const [anomalies, setAnomalies] = useState<AnomalyEvent[]>([]);
  const [history, setHistory] = useState<any[]>([]);
  const [isTriggering, setIsTriggering] = useState(false);
  const [triggerMessage, setTriggerMessage] = useState("");

  const loadData = async () => {
    try {
      const [resOverview, resHistory] = await Promise.all([
        fetch("http://localhost:8001/api/trust/overview"),
        fetch("http://localhost:8001/api/trust/history"),
      ]);

      if (resOverview.ok) {
        const dataOverview = await resOverview.json();
        setOverview(dataOverview);
      }

      if (resHistory.ok) {
        const dataHistory = await resHistory.json();
        setHistory(
          dataHistory.map((h: any) => ({
            time: new Date(h.recorded_at).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', second: '2-digit' }),
            score: h.score,
          }))
        );
      }
    } catch (e) {
      // Prevent browser freeze from failed requests
    }
  };

  useEffect(() => {
    loadData();

    const socket = getSocket();

    const handleAnomaly = (data: AnomalyEvent) => {
      setAnomalies((prev) => [data, ...prev.slice(0, 19)]);
      loadData();
    };

    const handleTrustUpdate = () => {
      loadData();
    };

    socket.on("anomaly_detected", handleAnomaly);
    socket.on("trust_score_updated", handleTrustUpdate);

    return () => {
      socket.off("anomaly_detected", handleAnomaly);
      socket.off("trust_score_updated", handleTrustUpdate);
    };
  }, []);

  const resetFleet = async () => {
    setIsTriggering(true);
    setTriggerMessage("Resetting agent fleet back to 100% trust...");
    try {
      const res = await fetch("http://localhost:8001/api/reset", { method: "POST" });
      if (res.ok) {
        setTriggerMessage("✨ Fleet reset successfully! 100% Trust restored.");
        setAnomalies([]);
        loadData();
      }
    } catch (e: any) {
      setTriggerMessage(`Reset error: ${e.message}`);
    } finally {
      setIsTriggering(false);
      setTimeout(() => setTriggerMessage(""), 5000);
    }
  };

  const triggerRun = async (agentType: string, failMode: string) => {
    setIsTriggering(true);
    setTriggerMessage(`Triggering ${failMode} failure mode on ${agentType}...`);
    try {
      const res = await fetch(`http://localhost:8001/api/agents/${agentType}/run`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ fail_mode: failMode }),
      });
      if (res.ok) {
        setTriggerMessage(`⚡ ${failMode.toUpperCase()} anomaly triggered for ${agentType}! Watch live feed below.`);
      } else {
        setTriggerMessage(`Trigger failed: ${res.statusText}`);
      }
      loadData();
    } catch (e: any) {
      setTriggerMessage(`Error connecting to backend: ${e.message}`);
    } finally {
      setIsTriggering(false);
      setTimeout(() => setTriggerMessage(""), 6000);
    }
  };

  return (
    <div>
      {/* Title Bar */}
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start", marginBottom: "2.5rem" }}>
        <div>
          <h1 style={{ fontSize: "2.2rem", fontWeight: 500, letterSpacing: "-0.02em", color: "var(--dash-text-main)", marginBottom: "0.4rem" }}>
            Trust Overview & Fleet Health
          </h1>
          <p style={{ color: "var(--dash-text-muted)", fontSize: "0.95rem" }}>
            Real-time trust score tracking, anomaly streams, and automated policy interventions.
          </p>
          {triggerMessage && (
            <div style={{ marginTop: "0.75rem", fontSize: "0.85rem", color: "var(--dash-text-main)", fontFamily: "var(--font-mono)", fontWeight: 500 }}>
              {triggerMessage}
            </div>
          )}
        </div>

        {/* Action Pills */}
        <div style={{ display: "flex", gap: "0.6rem" }}>
          <button
            onClick={resetFleet}
            disabled={isTriggering}
            style={{
              padding: "0.65rem 1.25rem",
              borderRadius: "var(--radius-btn)",
              backgroundColor: "rgba(255, 255, 255, 0.08)",
              border: "1px solid var(--dash-border)",
              color: "var(--dash-text-main)",
              fontSize: "0.85rem",
              fontWeight: 500,
              cursor: "pointer"
            }}
          >
            🧹 Reset Fleet (100%)
          </button>
          <button
            onClick={() => triggerRun("code_reviewer", "loop")}
            disabled={isTriggering}
            className={isTriggering ? "btn-triggering" : ""}
            style={{
              padding: "0.65rem 1.25rem",
              borderRadius: "var(--radius-btn)",
              backgroundColor: "var(--dash-btn-primary)",
              color: "var(--dash-btn-primary-text)",
              fontSize: "0.85rem",
              fontWeight: 500,
              cursor: "pointer"
            }}
          >
            ⚡ Trigger Tool Loop
          </button>
          <button
            onClick={() => triggerRun("data_pipeline", "cost")}
            disabled={isTriggering}
            className={isTriggering ? "btn-triggering" : ""}
            style={{
              padding: "0.65rem 1.25rem",
              borderRadius: "var(--radius-btn)",
              backgroundColor: "var(--dash-btn-primary)",
              color: "var(--dash-btn-primary-text)",
              fontSize: "0.85rem",
              fontWeight: 500,
              cursor: "pointer"
            }}
          >
            ⚡ Trigger Cost Spike
          </button>
          <button
            onClick={() => triggerRun("customer_support", "hallucination")}
            disabled={isTriggering}
            className={isTriggering ? "btn-triggering" : ""}
            style={{
              padding: "0.65rem 1.25rem",
              borderRadius: "var(--radius-btn)",
              backgroundColor: "var(--dash-btn-primary)",
              color: "var(--dash-btn-primary-text)",
              fontSize: "0.85rem",
              fontWeight: 500,
              cursor: "pointer"
            }}
          >
            ⚡ Trigger Schema Error
          </button>
        </div>
      </div>

      {/* KPI Metric Cards */}
      <div style={{ display: "grid", gridTemplateColumns: "repeat(4, 1fr)", gap: "1.5rem", marginBottom: "2.5rem" }}>
        <div style={{ padding: "1.75rem", backgroundColor: "var(--dash-card)", borderRadius: "var(--radius-card)", border: "1px solid var(--dash-border)" }}>
          <span style={{ fontSize: "0.75rem", fontFamily: "var(--font-mono)", color: "var(--dash-text-tertiary)", letterSpacing: "0.05em" }}>GLOBAL TRUST SCORE</span>
          <div style={{ fontSize: "2.8rem", fontWeight: 500, color: overview.global_trust_score > 0.7 ? "var(--dash-text-main)" : "var(--dash-status-killed-text)", margin: "0.2rem 0" }}>
            {(overview.global_trust_score * 100).toFixed(0)}%
          </div>
          <span style={{ fontSize: "0.85rem", color: "var(--dash-text-muted)" }}>Based on fleet compliance</span>
        </div>

        <div style={{ padding: "1.75rem", backgroundColor: "var(--dash-card)", borderRadius: "var(--radius-card)", border: "1px solid var(--dash-border)" }}>
          <span style={{ fontSize: "0.75rem", fontFamily: "var(--font-mono)", color: "var(--dash-text-tertiary)", letterSpacing: "0.05em" }}>HEALTHY AGENTS</span>
          <div style={{ fontSize: "2.8rem", fontWeight: 500, color: "var(--dash-status-healthy-text)", margin: "0.2rem 0" }}>
            {overview.healthy_agents} / {overview.total_agents}
          </div>
          <span style={{ fontSize: "0.85rem", color: "var(--dash-text-muted)" }}>Operating normally</span>
        </div>

        <div style={{ padding: "1.75rem", backgroundColor: "var(--dash-card)", borderRadius: "var(--radius-card)", border: "1px solid var(--dash-border)" }}>
          <span style={{ fontSize: "0.75rem", fontFamily: "var(--font-mono)", color: "var(--dash-text-tertiary)", letterSpacing: "0.05em" }}>THROTTLED / KILLED</span>
          <div style={{ fontSize: "2.8rem", fontWeight: 500, color: "var(--dash-status-killed-text)", margin: "0.2rem 0" }}>
            {overview.throttled_agents + overview.killed_agents}
          </div>
          <span style={{ fontSize: "0.85rem", color: "var(--dash-text-muted)" }}>Intervened by Tribunal</span>
        </div>

        <div style={{ padding: "1.75rem", backgroundColor: "var(--dash-card)", borderRadius: "var(--radius-card)", border: "1px solid var(--dash-border)" }}>
          <span style={{ fontSize: "0.75rem", fontFamily: "var(--font-mono)", color: "var(--dash-text-tertiary)", letterSpacing: "0.05em" }}>BLOCKED ANOMALIES</span>
          <div style={{ fontSize: "2.8rem", fontWeight: 500, color: "var(--dash-status-throttled-text)", margin: "0.2rem 0" }}>
            {overview.total_anomalies}
          </div>
          <span style={{ fontSize: "0.85rem", color: "var(--dash-text-muted)" }}>Sentinel detections</span>
        </div>
      </div>

      {/* Main Grid: Line Chart + Live Feed */}
      <div style={{ display: "grid", gridTemplateColumns: "2fr 1fr", gap: "2rem" }}>
        {/* Historical Line Chart */}
        <div style={{ padding: "2rem", backgroundColor: "var(--dash-card)", borderRadius: "var(--radius-card)", border: "1px solid var(--dash-border)" }}>
          <h3 style={{ fontSize: "1.25rem", fontWeight: 500, color: "var(--dash-text-main)", marginBottom: "1.5rem" }}>Fleet Trust Score Trend</h3>
          <div style={{ width: "100%", height: 320 }}>
            {history.length > 0 ? (
              <ResponsiveContainer width="100%" height="100%">
                <LineChart data={history}>
                  <XAxis dataKey="time" stroke="var(--dash-text-tertiary)" fontSize={12} tickLine={false} />
                  <YAxis domain={[0, 1]} stroke="var(--dash-text-tertiary)" fontSize={12} tickLine={false} />
                  <Tooltip contentStyle={{ backgroundColor: "var(--dash-card)", borderRadius: 8, borderColor: "var(--dash-border)" }} />
                  <Line type="monotone" dataKey="score" stroke="var(--dash-text-main)" strokeWidth={2} dot={{ fill: "var(--dash-text-main)", r: 4 }} />
                </LineChart>
              </ResponsiveContainer>
            ) : (
              <div style={{ display: "flex", justifyContent: "center", alignItems: "center", height: "100%", color: "var(--dash-text-tertiary)", fontSize: "0.9rem" }}>
                No trust score history recorded yet. Trigger an agent run above.
              </div>
            )}
          </div>
        </div>

        {/* Live Anomaly Feed */}
        <div style={{ padding: "2rem", backgroundColor: "var(--dash-card)", borderRadius: "var(--radius-card)", border: "1px solid var(--dash-border)", display: "flex", flexDirection: "column" }}>
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: "1.5rem" }}>
            <h3 style={{ fontSize: "1.25rem", fontWeight: 500 }}>Live Sentinel Feed</h3>
            <span style={{ width: 8, height: 8, borderRadius: "50%", backgroundColor: "var(--dash-status-healthy-text)" }} />
          </div>

          <div style={{ flex: 1, overflowY: "auto", display: "flex", flexDirection: "column", gap: "0.85rem", maxHeight: 340 }}>
            {anomalies.length > 0 ? (
              anomalies.map((anom) => (
                <div
                  key={anom.id}
                  style={{
                    padding: "1rem",
                    borderRadius: "var(--radius-sm)",
                    backgroundColor: "var(--dash-bg)",
                    border: "1px solid var(--dash-border-subtle)",
                    fontSize: "0.85rem"
                  }}
                >
                  <div style={{ display: "flex", justifyContent: "space-between", marginBottom: "0.3rem" }}>
                    <span style={{ fontWeight: 600, color: "var(--dash-text-main)" }}>{anom.title}</span>
                    <span style={{ fontSize: "0.75rem", color: "var(--dash-text-tertiary)", fontFamily: "var(--font-mono)" }}>
                      {new Date(anom.created_at).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
                    </span>
                  </div>
                  <p style={{ color: "var(--dash-text-muted)", fontSize: "0.8rem", lineHeight: 1.4 }}>{anom.description}</p>
                </div>
              ))
            ) : (
              <div style={{ color: "var(--dash-text-tertiary)", fontSize: "0.9rem", textAlign: "center", marginTop: "3rem" }}>
                No anomalies detected yet. System operating normally.
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
