"use client";

import React, { useEffect, useState } from "react";
import Image from "next/image";

interface AgentItem {
  id: string;
  name: string;
  type: string;
  status: string;
  trust_score: number;
  total_cost: number;
}

export default function AgentFleetPage() {
  const [agents, setAgents] = useState<AgentItem[]>([]);

  const fetchAgents = async () => {
    try {
      const res = await fetch("http://localhost:8001/api/agents/");
      if (res.ok) {
        const data = await res.json();
        setAgents(data);
      }
    } catch (e) {
      console.error("Failed to fetch agent fleet:", e);
    }
  };

  useEffect(() => {
    fetchAgents();
  }, []);

  const updateStatus = async (agentId: string, newStatus: string) => {
    try {
      await fetch(`http://localhost:8001/api/agents/${agentId}/status`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ status: newStatus }),
      });
      fetchAgents();
    } catch (e) {
      console.error("Failed to update agent status:", e);
    }
  };

  const getAvatar = (idx: number) => (idx % 2 === 0 ? "/avatar_1.jpg" : "/avatar_2.jpg");

  return (
    <div>
      <div style={{ marginBottom: "2.5rem" }}>
        <h1 style={{ fontSize: "2.2rem", fontWeight: 500, letterSpacing: "-0.02em", color: "var(--dash-text-main)", marginBottom: "0.4rem" }}>
          AI Agent Fleet
        </h1>
        <p style={{ color: "var(--dash-text-muted)", fontSize: "0.95rem" }}>
          Manage active AI agent sessions and apply manual intervention overrides.
        </p>
      </div>

      <div style={{ display: "grid", gridTemplateColumns: "repeat(3, 1fr)", gap: "2rem" }}>
        {agents.map((agent, idx) => (
          <div
            key={agent.id}
            style={{
              backgroundColor: "var(--dash-card)",
              borderRadius: "var(--radius-card)",
              border: "1px solid var(--dash-border)",
              padding: "2rem",
              display: "flex",
              flexDirection: "column",
              justifyContent: "space-between"
            }}
          >
            <div>
              <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: "1.25rem" }}>
                <div style={{ display: "flex", alignItems: "center", gap: "0.75rem" }}>
                  <div style={{ position: "relative", width: 40, height: 40, borderRadius: "50%", overflow: "hidden" }}>
                    <Image src={getAvatar(idx)} alt="Agent Avatar" fill style={{ objectFit: "cover" }} />
                  </div>
                  <div>
                    <h3 style={{ fontSize: "1.2rem", fontWeight: 600, color: "var(--dash-text-main)" }}>{agent.name}</h3>
                    <span style={{ fontSize: "0.75rem", fontFamily: "var(--font-mono)", color: "var(--dash-text-tertiary)" }}>{agent.type.toUpperCase()}</span>
                  </div>
                </div>

                <span style={{
                  fontSize: "0.75rem",
                  padding: "0.25rem 0.75rem",
                  borderRadius: "var(--radius-btn)",
                  backgroundColor: agent.status === "healthy" ? "var(--dash-status-healthy-bg)" : agent.status === "throttled" ? "var(--dash-status-throttled-bg)" : "var(--dash-status-killed-bg)",
                  color: agent.status === "healthy" ? "var(--dash-status-healthy-text)" : agent.status === "throttled" ? "var(--dash-status-throttled-text)" : "var(--dash-status-killed-text)",
                  fontWeight: 600,
                  textTransform: "uppercase"
                }}>
                  {agent.status}
                </span>
              </div>

              <div style={{
                padding: "1rem",
                borderRadius: "var(--radius-sm)",
                backgroundColor: "var(--dash-bg)",
                border: "1px solid var(--dash-border-subtle)",
                marginBottom: "1.75rem",
                display: "flex",
                justifyContent: "space-between"
              }}>
                <div>
                  <div style={{ color: "var(--dash-text-tertiary)", fontSize: "0.75rem" }}>TRUST SCORE</div>
                  <div style={{ color: "var(--dash-text-main)", fontWeight: 600, fontSize: "1.1rem" }}>{(agent.trust_score * 100).toFixed(0)}%</div>
                </div>
                <div>
                  <div style={{ color: "var(--dash-text-tertiary)", fontSize: "0.75rem" }}>ESTIMATED COST</div>
                  <div style={{ color: "var(--dash-text-main)", fontWeight: 600, fontSize: "1.1rem" }}>${agent.total_cost.toFixed(4)}</div>
                </div>
              </div>
            </div>

            {/* Dark Espresso Action Buttons */}
            <div style={{ display: "flex", gap: "0.5rem" }}>
              {agent.status !== "healthy" && (
                <button
                  onClick={() => updateStatus(agent.id, "healthy")}
                  style={{ flex: 1, padding: "0.6rem", borderRadius: "var(--radius-btn)", backgroundColor: "var(--dash-btn-primary)", color: "var(--dash-btn-primary-text)", fontSize: "0.8rem", fontWeight: 500 }}
                >
                  RESTORE
                </button>
              )}
              {agent.status !== "throttled" && (
                <button
                  onClick={() => updateStatus(agent.id, "throttled")}
                  style={{ flex: 1, padding: "0.6rem", borderRadius: "var(--radius-btn)", backgroundColor: "var(--dash-bg)", border: "1px solid var(--dash-border)", color: "var(--dash-text-main)", fontSize: "0.8rem", fontWeight: 500 }}
                >
                  THROTTLE
                </button>
              )}
              {agent.status !== "killed" && (
                <button
                  onClick={() => updateStatus(agent.id, "killed")}
                  style={{ flex: 1, padding: "0.6rem", borderRadius: "var(--radius-btn)", backgroundColor: "var(--dash-status-killed-bg)", border: "1px solid var(--dash-status-killed-text)", color: "var(--dash-status-killed-text)", fontSize: "0.8rem", fontWeight: 600 }}
                >
                  KILL
                </button>
              )}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
