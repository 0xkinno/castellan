"use client";

import React, { useState } from "react";
import Image from "next/image";
import Link from "next/link";
import { motion } from "framer-motion";
import { useTheme } from "@/lib/theme";

export default function LandingPage() {
  const [activeStep, setActiveStep] = useState(0);
  const { theme, toggleTheme } = useTheme();

  const timelineSteps = [
    {
      time: "00:00.000",
      title: "Agent Session Initiated",
      description: "Code Reviewer Agent commences pull request audit. OpenTelemetry spans recorded.",
      badge: "OTel Trace",
      badgeColor: "#7C8C74"
    },
    {
      time: "00:01.240",
      title: "Tool Call Loop Intercepted",
      description: "Sentinel LoopDetector flags 3 consecutive identical tool calls ('fetch_pr_diff') within 30s.",
      badge: "Sentinel Anomaly",
      badgeColor: "#D97706"
    },
    {
      time: "00:01.360",
      title: "Autonomous Intervention",
      description: "Tribunal evaluates governance policy. Agent status updated to 'killed'. Session safely halted.",
      badge: "Tribunal Action",
      badgeColor: "#DC2626"
    },
    {
      time: "00:01.480",
      title: "Chronicle Replay Logged",
      description: "Decision timeline saved to PostgreSQL. $50.00 in runaway LLM billing prevented. PDF report generated.",
      badge: "Chronicle Audit",
      badgeColor: "#059669"
    }
  ];

  return (
    <div style={{ background: "var(--landing-glow)", color: "var(--landing-text-main)", minHeight: "100vh" }}>
      {/* Top Header */}
      <header style={{
        display: "flex",
        justifyContent: "space-between",
        alignItems: "center",
        padding: "1.5rem 4rem",
        backgroundColor: "rgba(19, 27, 18, 0.75)",
        backdropFilter: "blur(16px)",
        position: "sticky",
        top: 0,
        zIndex: 50,
        borderBottom: "1px solid var(--landing-border)"
      }}>
        <div style={{ display: "flex", alignItems: "center", gap: "0.75rem" }}>
          <div style={{ width: 10, height: 10, borderRadius: "50%", backgroundColor: "var(--landing-accent)" }} />
          <span style={{ fontFamily: "var(--font-sans)", fontWeight: 600, fontSize: "1.35rem", letterSpacing: "-0.02em" }}>
            Castellan
          </span>
        </div>

        <nav style={{ display: "flex", gap: "2rem", alignItems: "center", fontSize: "0.95rem", color: "var(--landing-text-muted)" }}>
          <a href="#pillars">Pillars</a>
          <a href="#intervention">Intervention</a>
          <a href="http://localhost:8080" target="_blank" rel="noreferrer">SigNoz UI ↗</a>
          
          {/* Half-Moon / Sun Dark Mode Toggle Symbol */}
          <button
            onClick={toggleTheme}
            title="Switch Dark / Light Mode"
            style={{
              padding: "0.5rem 0.8rem",
              borderRadius: "var(--radius-btn)",
              border: "1px solid var(--landing-border)",
              backgroundColor: "rgba(255, 255, 255, 0.05)",
              fontSize: "1.1rem",
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
              transition: "transform 0.2s ease"
            }}
          >
            {theme === "dark" ? "🌙" : "☀️"}
          </button>

          <Link
            href="/dashboard"
            style={{
              padding: "0.7rem 1.4rem",
              backgroundColor: "var(--landing-text-main)",
              color: "var(--landing-bg)",
              borderRadius: "var(--radius-btn)",
              fontWeight: 500,
              fontSize: "0.9rem"
            }}
          >
            Enter Dashboard
          </Link>
        </nav>
      </header>

      {/* Hero Section */}
      <section style={{
        padding: "5rem 4rem 4rem",
        maxWidth: 1300,
        margin: "0 auto",
        display: "grid",
        gridTemplateColumns: "1.1fr 1fr",
        gap: "4rem",
        alignItems: "center"
      }}>
        <div>
          <div style={{
            display: "inline-flex",
            alignItems: "center",
            gap: "0.5rem",
            padding: "0.4rem 1rem",
            borderRadius: "var(--radius-btn)",
            backgroundColor: "rgba(200, 169, 126, 0.12)",
            border: "1px solid rgba(200, 169, 126, 0.25)",
            color: "var(--landing-accent)",
            fontSize: "0.85rem",
            marginBottom: "2rem"
          }}>
            <span style={{ width: 6, height: 6, borderRadius: "50%", backgroundColor: "var(--landing-accent)" }} />
            SIGNOZ OPENTELEMETRY NATIVE
          </div>

          <h1 style={{
            fontSize: "clamp(3rem, 5vw, 4.8rem)",
            lineHeight: 1.05,
            fontWeight: 500,
            letterSpacing: "-0.03em",
            marginBottom: "1.75rem"
          }}>
            Every agent decision, <br />
            <span style={{ color: "var(--landing-accent)", fontStyle: "italic", fontWeight: 400 }}>governed in real time.</span>
          </h1>

          <p style={{
            fontSize: "1.15rem",
            color: "var(--landing-text-muted)",
            lineHeight: 1.6,
            marginBottom: "2.5rem",
            maxWidth: 540
          }}>
            Castellan is the autonomous trust layer for AI. Intercept tool loops, token runaway spikes, and schema hallucinations in milliseconds before cost becomes failure.
          </p>

          <div style={{ display: "flex", gap: "1rem", alignItems: "center" }}>
            <Link
              href="/dashboard"
              style={{
                padding: "0.95rem 2.2rem",
                backgroundColor: "var(--landing-text-main)",
                color: "var(--landing-bg)",
                borderRadius: "var(--radius-btn)",
                fontWeight: 600,
                fontSize: "0.95rem",
                display: "inline-block"
              }}
            >
              Get started
            </Link>

            <a
              href="http://localhost:8080"
              target="_blank"
              rel="noreferrer"
              style={{
                padding: "0.95rem 2.2rem",
                borderRadius: "var(--radius-btn)",
                border: "1px solid var(--landing-border)",
                backgroundColor: "rgba(255, 255, 255, 0.05)",
                color: "var(--landing-text-main)",
                fontSize: "0.95rem"
              }}
            >
              View SigNoz Traces ↗
            </a>
          </div>
        </div>

        {/* Hero Editorial Photo */}
        <motion.div
          initial={{ opacity: 0, scale: 0.96 }}
          animate={{ opacity: 1, scale: 1 }}
          transition={{ duration: 0.8, ease: [0.22, 0.61, 0.36, 1] }}
          style={{
            position: "relative",
            height: 520,
            borderRadius: 24,
            overflow: "hidden",
            border: "1px solid var(--landing-border)",
            boxShadow: "0 24px 48px -12px rgba(0,0,0,0.5)"
          }}
        >
          <Image
            src="/hero_editorial.jpg"
            alt="Human professional collaborating with humanoid robot"
            fill
            style={{ objectFit: "cover" }}
            priority
          />
        </motion.div>
      </section>

      {/* Live 120ms Intervention Demo */}
      <section id="intervention" style={{ padding: "6rem 4rem", borderTop: "1px solid var(--landing-border)" }}>
        <div style={{ maxWidth: 1200, margin: "0 auto" }}>
          <div style={{ textAlign: "center", marginBottom: "3.5rem" }}>
            <h2 style={{ fontSize: "2.5rem", fontWeight: 500, letterSpacing: "-0.02em", marginBottom: "0.75rem" }}>
              Autonomous Intervention in <span style={{ color: "var(--landing-accent)" }}>120ms</span>
            </h2>
            <p style={{ color: "var(--landing-text-muted)", fontSize: "1.05rem" }}>
              Click through the execution lifecycle to inspect how Castellan halts runaway agents.
            </p>
          </div>

          <div style={{ display: "grid", gridTemplateColumns: "1fr 1.5fr", gap: "2.5rem" }}>
            <div style={{ display: "flex", flexDirection: "column", gap: "1rem" }}>
              {timelineSteps.map((step, idx) => (
                <button
                  key={idx}
                  onClick={() => setActiveStep(idx)}
                  style={{
                    padding: "1.5rem",
                    borderRadius: 16,
                    textAlign: "left",
                    backgroundColor: activeStep === idx ? "rgba(200, 169, 126, 0.12)" : "rgba(255, 255, 255, 0.03)",
                    border: activeStep === idx ? "1px solid var(--landing-accent)" : "1px solid var(--landing-border)",
                    transition: "all 0.25s cubic-bezier(0.22, 0.61, 0.36, 1)"
                  }}
                >
                  <div style={{ display: "flex", justifyContent: "space-between", marginBottom: "0.5rem" }}>
                    <span style={{ fontFamily: "var(--font-mono)", fontSize: "0.8rem", color: "var(--landing-text-muted)" }}>{step.time}</span>
                    <span style={{ fontSize: "0.75rem", padding: "0.15rem 0.5rem", borderRadius: 4, border: `1px solid ${step.badgeColor}`, color: step.badgeColor }}>
                      {step.badge}
                    </span>
                  </div>
                  <h4 style={{ fontSize: "1.1rem", fontWeight: 500, color: "var(--landing-text-main)" }}>{step.title}</h4>
                </button>
              ))}
            </div>

            <div style={{
              padding: "3rem",
              borderRadius: 24,
              backgroundColor: "rgba(255, 255, 255, 0.03)",
              border: "1px solid var(--landing-border)",
              display: "flex",
              flexDirection: "column",
              justifyContent: "center"
            }}>
              <span style={{ fontFamily: "var(--font-mono)", fontSize: "0.85rem", color: "var(--landing-accent)", marginBottom: "0.75rem" }}>
                STEP 0{activeStep + 1} // TIMESTAMP: {timelineSteps[activeStep].time}
              </span>
              <h3 style={{ fontSize: "2rem", fontWeight: 500, marginBottom: "1rem" }}>{timelineSteps[activeStep].title}</h3>
              <p style={{ fontSize: "1.1rem", color: "var(--landing-text-muted)", lineHeight: 1.7, marginBottom: "2rem" }}>
                {timelineSteps[activeStep].description}
              </p>
              <div style={{
                padding: "1.25rem",
                borderRadius: 12,
                backgroundColor: "rgba(0,0,0,0.4)",
                fontFamily: "var(--font-mono)",
                fontSize: "0.85rem",
                color: "var(--landing-text-muted)",
                border: "1px solid var(--landing-border)"
              }}>
                <div>GOVERNANCE_STATUS: ACTIVE</div>
                <div>INTERVENTION_LATENCY: 120ms</div>
                <div>PREVENTED_DAMAGE: $50.00</div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* System Pillars with Mouse Hover Glow (.pillar-card) */}
      <section id="pillars" style={{ padding: "6rem 4rem" }}>
        <div style={{ maxWidth: 1200, margin: "0 auto" }}>
          <div style={{ textAlign: "center", marginBottom: "4rem" }}>
            <h2 style={{ fontSize: "2.5rem", fontWeight: 500, letterSpacing: "-0.02em", marginBottom: "0.5rem" }}>The Three Engines</h2>
            <p style={{ color: "var(--landing-text-muted)" }}>Detect, decide, and explain every autonomous action.</p>
          </div>

          <div style={{ display: "grid", gridTemplateColumns: "repeat(3, 1fr)", gap: "2.5rem" }}>
            {/* Sentinel Engine */}
            <div className="pillar-card" style={{ padding: "2.5rem", borderRadius: 20, backgroundColor: "rgba(255, 255, 255, 0.03)", border: "1px solid var(--landing-border)" }}>
              <span style={{ fontFamily: "var(--font-mono)", fontSize: "0.8rem", color: "var(--landing-accent)" }}>01 / ANOMALY DETECTION</span>
              <h3 style={{ fontSize: "1.5rem", margin: "0.75rem 0 1rem", fontWeight: 500 }}>Sentinel Engine</h3>
              <p style={{ color: "var(--landing-text-muted)", fontSize: "0.95rem", lineHeight: 1.6 }}>
                Consumes OpenTelemetry spans in real-time. Detects tool loops, cost spikes, schema hallucinations, and behavioral drift.
              </p>
            </div>

            {/* Tribunal Engine */}
            <div className="pillar-card" style={{ padding: "2.5rem", borderRadius: 20, backgroundColor: "rgba(255, 255, 255, 0.03)", border: "1px solid var(--landing-border)" }}>
              <span style={{ fontFamily: "var(--font-mono)", fontSize: "0.8rem", color: "var(--landing-accent)" }}>02 / GOVERNANCE ENGINE</span>
              <h3 style={{ fontSize: "1.5rem", margin: "0.75rem 0 1rem", fontWeight: 500 }}>Tribunal Engine</h3>
              <p style={{ color: "var(--landing-text-muted)", fontSize: "0.95rem", lineHeight: 1.6 }}>
                Evaluates anomalies against YAML policies. Automatically executes Kill, Throttle, Rollback, or Escalate actions.
              </p>
            </div>

            {/* Chronicle Engine */}
            <div className="pillar-card" style={{ padding: "2.5rem", borderRadius: 20, backgroundColor: "rgba(255, 255, 255, 0.03)", border: "1px solid var(--landing-border)" }}>
              <span style={{ fontFamily: "var(--font-mono)", fontSize: "0.8rem", color: "var(--landing-accent)" }}>03 / REPLAY & AUDIT</span>
              <h3 style={{ fontSize: "1.5rem", margin: "0.75rem 0 1rem", fontWeight: 500 }}>Chronicle Engine</h3>
              <p style={{ color: "var(--landing-text-muted)", fontSize: "0.95rem", lineHeight: 1.6 }}>
                Reconstructs visual decision replays with plain-English root causes and exports downloadable executive PDF reports.
              </p>
            </div>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer style={{
        padding: "3.5rem 4rem",
        borderTop: "1px solid var(--landing-border)",
        display: "flex",
        justifyContent: "space-between",
        alignItems: "center",
        fontSize: "0.9rem",
        color: "var(--landing-text-muted)"
      }}>
        <div>Castellan — Agents of SigNoz Hackathon</div>
        <Link href="/dashboard" style={{ color: "var(--landing-accent)" }}>Enter Governance Dashboard →</Link>
      </footer>
    </div>
  );
}
