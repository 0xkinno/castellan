"use client";

import React from "react";
import Link from "next/link";
import Image from "next/image";
import { usePathname } from "next/navigation";
import { useTheme } from "@/lib/theme";

export default function DashboardLayout({ children }: { children: React.ReactNode }) {
  const pathname = usePathname();
  const { theme, toggleTheme } = useTheme();

  const navItems = [
    { label: "Trust Overview", path: "/dashboard" },
    { label: "Agent Fleet", path: "/dashboard/agents" },
    { label: "Chronicle Replays", path: "/dashboard/chronicle" },
    { label: "Policy Governance", path: "/dashboard/policies" },
  ];

  return (
    <div style={{ display: "flex", minHeight: "100vh", backgroundColor: "var(--dash-bg)", color: "var(--dash-text-main)" }}>
      {/* Sidebar Navigation */}
      <aside style={{
        width: 270,
        backgroundColor: "var(--dash-sidebar)",
        borderRight: "1px solid var(--dash-border)",
        padding: "2rem 1.5rem",
        display: "flex",
        flexDirection: "column",
        justifyContent: "space-between"
      }}>
        <div>
          {/* Logo */}
          <div style={{ display: "flex", alignItems: "center", gap: "0.75rem", marginBottom: "2.5rem" }}>
            <div style={{ width: 10, height: 10, borderRadius: "50%", backgroundColor: "var(--dash-text-main)" }} />
            <span style={{ fontWeight: 600, fontSize: "1.3rem", letterSpacing: "-0.02em", color: "var(--dash-text-main)" }}>
              Castellan
            </span>
          </div>

          {/* Navigation Links */}
          <nav style={{ display: "flex", flexDirection: "column", gap: "0.4rem" }}>
            {navItems.map((item) => {
              const isActive = pathname === item.path;
              return (
                <Link
                  key={item.path}
                  href={item.path}
                  style={{
                    padding: "0.75rem 1.25rem",
                    borderRadius: "var(--radius-btn)",
                    backgroundColor: isActive ? "var(--dash-btn-primary)" : "transparent",
                    color: isActive ? "var(--dash-btn-primary-text)" : "var(--dash-text-muted)",
                    fontSize: "0.9rem",
                    fontWeight: isActive ? 500 : 400,
                    transition: "all 0.15s ease",
                    display: "flex",
                    alignItems: "center",
                    gap: "0.75rem"
                  }}
                >
                  {item.label}
                </Link>
              );
            })}
          </nav>
        </div>

        {/* User Profile & System Status */}
        <div>
          {/* Return to Landing Page Button */}
          <Link
            href="/"
            style={{
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
              gap: "0.5rem",
              padding: "0.75rem",
              borderRadius: "var(--radius-btn)",
              border: "1px solid var(--dash-border)",
              backgroundColor: "var(--dash-card)",
              color: "var(--dash-text-main)",
              fontSize: "0.85rem",
              fontWeight: 500,
              marginBottom: "1.25rem"
            }}
          >
            ← Return to Landing Page
          </Link>

          <div style={{
            padding: "1rem",
            borderRadius: "var(--radius-card)",
            backgroundColor: "var(--dash-card)",
            border: "1px solid var(--dash-border)",
            fontSize: "0.8rem",
            display: "flex",
            alignItems: "center",
            gap: "0.75rem"
          }}>
            <div style={{ position: "relative", width: 36, height: 36, borderRadius: "50%", overflow: "hidden" }}>
              <Image src="/avatar_male.jpg" alt="User Profile Avatar" fill style={{ objectFit: "cover" }} />
            </div>
            <div>
              <div style={{ fontWeight: 600, color: "var(--dash-text-main)" }}>kinnoski</div>
              <div style={{ fontSize: "0.75rem", color: "var(--dash-text-tertiary)" }}>kinnoski@castellan.io</div>
            </div>
          </div>
        </div>
      </aside>

      {/* Main Content Area */}
      <main style={{ flex: 1, display: "flex", flexDirection: "column" }}>
        {/* Top Header */}
        <header style={{
          padding: "1.25rem 3rem",
          borderBottom: "1px solid var(--dash-border)",
          backgroundColor: "var(--dash-card)",
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center"
        }}>
          <div style={{ display: "flex", alignItems: "center", gap: "1rem" }}>
            <span style={{ fontSize: "0.85rem", color: "var(--dash-text-tertiary)", fontFamily: "var(--font-mono)" }}>
              GOVERNANCE MODE: AUTONOMOUS_INTERVENTION
            </span>
          </div>

          <div style={{ display: "flex", gap: "1rem", alignItems: "center" }}>
            {/* Half-Moon / Sun Theme Toggle */}
            <button
              onClick={toggleTheme}
              title="Switch Dark / Light Mode"
              style={{
                padding: "0.4rem 0.8rem",
                borderRadius: "var(--radius-btn)",
                border: "1px solid var(--dash-border)",
                backgroundColor: "var(--dash-bg)",
                fontSize: "1.1rem"
              }}
            >
              {theme === "dark" ? "🌙" : "☀️"}
            </button>

            <Link
              href="/"
              style={{
                fontSize: "0.85rem",
                color: "var(--dash-text-muted)",
                padding: "0.4rem 0.9rem",
                borderRadius: "var(--radius-btn)",
                border: "1px solid var(--dash-border)",
                backgroundColor: "var(--dash-bg)"
              }}
            >
              ← Back to Landing
            </Link>
            <a
              href="http://localhost:8080"
              target="_blank"
              rel="noreferrer"
              style={{
                fontSize: "0.85rem",
                color: "var(--dash-text-main)",
                padding: "0.4rem 0.9rem",
                borderRadius: "var(--radius-btn)",
                border: "1px solid var(--dash-border)",
                backgroundColor: "var(--dash-bg)"
              }}
            >
              SigNoz UI ↗
            </a>
          </div>
        </header>

        <div style={{ padding: "3rem", flex: 1 }}>
          {children}
        </div>
      </main>
    </div>
  );
}
