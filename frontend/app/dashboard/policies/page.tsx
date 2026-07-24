"use client";

import React, { useEffect, useState } from "react";

export default function PoliciesPage() {
  const [rulesJson, setRulesJson] = useState("{}");
  const [description, setDescription] = useState("");
  const [saveStatus, setSaveStatus] = useState("");

  const fetchPolicy = async () => {
    try {
      const res = await fetch("http://localhost:8001/api/policies/");
      if (res.ok) {
        const data = await res.json();
        if (data.length > 0) {
          setRulesJson(JSON.stringify(data[0].rules, null, 2));
          setDescription(data[0].description);
        }
      }
    } catch (e) {
      console.error("Failed to fetch policy:", e);
    }
  };

  useEffect(() => {
    fetchPolicy();
  }, []);

  const handleSave = async () => {
    setSaveStatus("Saving...");
    try {
      const parsedRules = JSON.parse(rulesJson);
      const res = await fetch("http://localhost:8001/api/policies/", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          name: "default_governance_policy",
          description: description,
          rules: parsedRules,
          is_active: true
        })
      });
      if (res.ok) {
        setSaveStatus("Policy saved successfully!");
      } else {
        setSaveStatus("Error saving policy.");
      }
    } catch (e) {
      setSaveStatus("Invalid JSON format!");
    }
  };

  return (
    <div>
      <div style={{ marginBottom: "2.5rem" }}>
        <h1 style={{ fontSize: "2.2rem", fontWeight: 500, letterSpacing: "-0.02em", color: "var(--dash-text-main)", marginBottom: "0.4rem" }}>
          Policy Governance Administration
        </h1>
        <p style={{ color: "var(--dash-text-muted)", fontSize: "0.95rem" }}>
          Configure real-time threshold limits, enforcement actions, and escalation policies for agent detectors.
        </p>
      </div>

      <div style={{ backgroundColor: "var(--dash-card)", borderRadius: "var(--radius-card)", border: "1px solid var(--dash-border)", padding: "2.5rem", maxWidth: 850 }}>
        <div style={{ marginBottom: "1.75rem" }}>
          <label style={{ display: "block", fontSize: "0.8rem", color: "var(--dash-text-tertiary)", marginBottom: "0.5rem", fontFamily: "var(--font-mono)" }}>POLICY NAME</label>
          <input
            value="default_governance_policy"
            disabled
            style={{ width: "100%", padding: "0.85rem", borderRadius: "var(--radius-sm)", backgroundColor: "var(--dash-bg)", border: "1px solid var(--dash-border)", color: "var(--dash-text-muted)", fontFamily: "var(--font-mono)", fontSize: "0.9rem" }}
          />
        </div>

        <div style={{ marginBottom: "1.75rem" }}>
          <label style={{ display: "block", fontSize: "0.8rem", color: "var(--dash-text-tertiary)", marginBottom: "0.5rem", fontFamily: "var(--font-mono)" }}>DESCRIPTION</label>
          <input
            value={description}
            onChange={(e) => setDescription(e.target.value)}
            style={{ width: "100%", padding: "0.85rem", borderRadius: "var(--radius-sm)", backgroundColor: "var(--dash-bg)", border: "1px solid var(--dash-border)", color: "var(--dash-text-main)", fontSize: "0.95rem" }}
          />
        </div>

        <div style={{ marginBottom: "2.5rem" }}>
          <label style={{ display: "block", fontSize: "0.8rem", color: "var(--dash-text-tertiary)", marginBottom: "0.5rem", fontFamily: "var(--font-mono)" }}>RULES DEFINITION (JSON / YAML)</label>
          <textarea
            value={rulesJson}
            onChange={(e) => setRulesJson(e.target.value)}
            rows={12}
            style={{ width: "100%", padding: "1rem", borderRadius: "var(--radius-sm)", backgroundColor: "var(--dash-bg)", border: "1px solid var(--dash-border)", color: "var(--dash-text-main)", fontFamily: "var(--font-mono)", fontSize: "0.85rem", lineHeight: 1.5 }}
          />
        </div>

        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <button
            onClick={handleSave}
            style={{
              padding: "0.85rem 2.2rem",
              borderRadius: "var(--radius-btn)",
              backgroundColor: "var(--dash-btn-primary)",
              color: "var(--dash-btn-primary-text)",
              fontWeight: 500,
              fontSize: "0.9rem"
            }}
          >
            Save Policy Rules
          </button>

          {saveStatus && (
            <span style={{ fontSize: "0.85rem", color: saveStatus.includes("successfully") ? "var(--dash-status-healthy-text)" : "var(--dash-status-killed-text)", fontFamily: "var(--font-mono)" }}>
              {saveStatus}
            </span>
          )}
        </div>
      </div>
    </div>
  );
}
