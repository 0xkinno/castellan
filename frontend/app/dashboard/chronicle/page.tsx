"use client";

import React, { useEffect, useState } from "react";

interface IncidentItem {
  id: string;
  session_id: string;
  policy_name: string;
  action_taken: string;
  trust_before: number;
  trust_after: number;
  root_cause: string;
  damage_estimate: number;
  created_at: string;
}

export default function ChroniclePage() {
  const [incidents, setIncidents] = useState<IncidentItem[]>([]);

  const fetchIncidents = async () => {
    try {
      const res = await fetch("http://localhost:8001/api/chronicle/incidents");
      if (res.ok) {
        const data = await res.json();
        setIncidents(data);
      }
    } catch (e) {
      console.error("Failed to fetch incidents:", e);
    }
  };

  useEffect(() => {
    fetchIncidents();
  }, []);

  return (
    <div>
      <div style={{ marginBottom: "2.5rem" }}>
        <h1 style={{ fontSize: "2.2rem", fontWeight: 500, letterSpacing: "-0.02em", color: "var(--dash-text-main)", marginBottom: "0.4rem" }}>
          Chronicle Incident Log & Audit Replay
        </h1>
        <p style={{ color: "var(--dash-text-muted)", fontSize: "0.95rem" }}>
          Complete historical log of intercepted agent anomalies, root causes, and prevented financial damage.
        </p>
      </div>

      <div style={{ backgroundColor: "var(--dash-card)", borderRadius: "var(--radius-card)", border: "1px solid var(--dash-border)", overflow: "hidden" }}>
        <table style={{ width: "100%", borderCollapse: "collapse", textAlign: "left", fontSize: "0.9rem" }}>
          <thead>
            <tr style={{ backgroundColor: "var(--dash-bg)", borderBottom: "1px solid var(--dash-border)", color: "var(--dash-text-tertiary)", fontFamily: "var(--font-mono)", fontSize: "0.75rem" }}>
              <th style={{ padding: "1.2rem 1.5rem" }}>INCIDENT ID</th>
              <th style={{ padding: "1.2rem 1.5rem" }}>INTERVENTION</th>
              <th style={{ padding: "1.2rem 1.5rem" }}>TRUST IMPACT</th>
              <th style={{ padding: "1.2rem 1.5rem" }}>ROOT CAUSE ANALYSIS</th>
              <th style={{ padding: "1.2rem 1.5rem" }}>PREVENTED LOSS</th>
              <th style={{ padding: "1.2rem 1.5rem" }}>TIMESTAMP</th>
              <th style={{ padding: "1.2rem 1.5rem" }}>REPORT</th>
            </tr>
          </thead>
          <tbody>
            {incidents.length > 0 ? (
              incidents.map((inc) => (
                <tr key={inc.id} style={{ borderBottom: "1px solid var(--dash-border-subtle)" }}>
                  <td style={{ padding: "1.2rem 1.5rem", fontFamily: "var(--font-mono)", fontSize: "0.85rem", color: "var(--dash-text-main)" }}>
                    {inc.id.slice(0, 8)}...
                  </td>
                  <td style={{ padding: "1.2rem 1.5rem" }}>
                    <span style={{
                      padding: "0.25rem 0.75rem",
                      borderRadius: "var(--radius-btn)",
                      fontSize: "0.75rem",
                      fontWeight: 600,
                      backgroundColor: inc.action_taken.toLowerCase() === "kill" ? "var(--dash-status-killed-bg)" : "var(--dash-status-throttled-bg)",
                      color: inc.action_taken.toLowerCase() === "kill" ? "var(--dash-status-killed-text)" : "var(--dash-status-throttled-text)",
                      textTransform: "uppercase"
                    }}>
                      {inc.action_taken}
                    </span>
                  </td>
                  <td style={{ padding: "1.2rem 1.5rem", fontFamily: "var(--font-mono)" }}>
                    {(inc.trust_before * 100).toFixed(0)}% → <span style={{ color: "var(--dash-status-killed-text)" }}>{(inc.trust_after * 100).toFixed(0)}%</span>
                  </td>
                  <td style={{ padding: "1.2rem 1.5rem", color: "var(--dash-text-muted)", maxWidth: 320 }}>
                    {inc.root_cause}
                  </td>
                  <td style={{ padding: "1.2rem 1.5rem", color: "var(--dash-status-healthy-text)", fontWeight: 600, fontFamily: "var(--font-mono)" }}>
                    +${inc.action_taken.toLowerCase() === "kill" ? "50.00" : "15.00"}
                  </td>
                  <td style={{ padding: "1.2rem 1.5rem", fontSize: "0.85rem", color: "var(--dash-text-tertiary)", fontFamily: "var(--font-mono)" }}>
                    {new Date(inc.created_at).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
                  </td>
                  <td style={{ padding: "1.2rem 1.5rem" }}>
                    <a
                      href={`http://localhost:8001/api/chronicle/incidents/${inc.id}/pdf`}
                      target="_blank"
                      rel="noreferrer"
                      style={{
                        padding: "0.5rem 1rem",
                        borderRadius: "var(--radius-btn)",
                        backgroundColor: "var(--dash-btn-primary)",
                        color: "var(--dash-btn-primary-text)",
                        fontSize: "0.8rem",
                        fontWeight: 500,
                        display: "inline-block"
                      }}
                    >
                      PDF Report
                    </a>
                  </td>
                </tr>
              ))
            ) : (
              <tr>
                <td colSpan={7} style={{ padding: "4rem", textAlign: "center", color: "var(--dash-text-tertiary)" }}>
                  No governance incidents recorded yet. Trigger a failure mode from the Trust Overview dashboard.
                </td>
              </tr>
            )}
          </tbody>
        </table>
      </div>
    </div>
  );
}
