"use client";

import { useState } from "react";
import type { ChatTraceEntry } from "@/lib/types";

type TechnicalTracePanelProps = {
  trace: ChatTraceEntry[];
  isPending: boolean;
};

export function TechnicalTracePanel({ trace, isPending }: TechnicalTracePanelProps) {
  const [expanded, setExpanded] = useState<Set<number>>(() => new Set([1]));

  function toggle(index: number) {
    setExpanded((current) => {
      const next = new Set(current);
      if (next.has(index)) next.delete(index);
      else next.add(index);
      return next;
    });
  }

  function expandAll() {
    setExpanded(new Set(trace.map((s) => s.step_index)));
  }

  function collapseAll() {
    setExpanded(new Set());
  }

  return (
    <section aria-label="Technical trace">
      <div style={{ display: "flex", alignItems: "center", justifyContent: "space-between", marginBottom: 8 }}>
        <h2 className="section-label" style={{ margin: 0 }}>Technical Trace</h2>
        {trace.length > 0 ? (
          <div style={{ display: "flex", gap: 8 }}>
            <button type="button" className="trace-step-duration" onClick={expandAll} style={{ textDecoration: "underline" }}>
              Expand all
            </button>
            <button type="button" className="trace-step-duration" onClick={collapseAll} style={{ textDecoration: "underline" }}>
              Collapse all
            </button>
          </div>
        ) : null}
      </div>

      {trace.length === 0 && !isPending ? (
        <p className="empty-state">Steps will appear here when the agent runs.</p>
      ) : (
        <ol className="trace-list">
          {trace.map((entry) => {
            const isOpen = expanded.has(entry.step_index);
            return (
              <li key={entry.step_index} className="trace-step-card">
                <button
                  type="button"
                  className="trace-step-summary"
                  aria-expanded={isOpen}
                  onClick={() => toggle(entry.step_index)}
                >
                  <span className="trace-step-index">{entry.step_index}</span>
                  <span className="trace-step-info">
                    <span className="trace-step-name">{entry.name || entry.step_type}</span>
                    <span className="trace-step-type">{entry.step_type}</span>
                  </span>
                  <span className="trace-step-meta">
                    <span className={`pill-status ${pillVariant(entry.status)}`}>{entry.status}</span>
                    {entry.duration_ms > 0 ? (
                      <span className="trace-step-duration">{formatMs(entry.duration_ms)}</span>
                    ) : null}
                    <svg className="trace-step-caret" viewBox="0 0 16 16" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
                      <path d="M6 4l4 4-4 4" />
                    </svg>
                  </span>
                </button>
                {isOpen ? (
                  <div className="trace-step-body">
                    <div className="trace-step-body-section">
                      <span className="trace-step-body-label">Input</span>
                      <pre>{formatJson(entry.input_json)}</pre>
                    </div>
                    <div className="trace-step-body-section">
                      <span className="trace-step-body-label">Output</span>
                      <pre>{formatJson(entry.output_json)}</pre>
                    </div>
                  </div>
                ) : null}
              </li>
            );
          })}
          {isPending ? (
            <li className="trace-step-card">
              <div className="trace-step-summary" style={{ pointerEvents: "none" }}>
                <span className="trace-step-index">…</span>
                <span className="trace-step-info">
                  <span className="trace-step-name muted">Running…</span>
                  <span className="trace-step-type">pending</span>
                </span>
                <span className="trace-step-meta">
                  <span className="pill-status info">running</span>
                </span>
              </div>
            </li>
          ) : null}
        </ol>
      )}
    </section>
  );
}

function pillVariant(status: string): string {
  const s = status.toLowerCase();
  if (s.includes("error") || s.includes("fail")) return "error";
  if (s.includes("done") || s.includes("ok") || s.includes("success") || s.includes("completed")) return "success";
  if (s.includes("running") || s.includes("pending")) return "info";
  return "neutral";
}

function formatMs(ms: number): string {
  if (!Number.isFinite(ms)) return "";
  if (ms < 1000) return `${ms}ms`;
  return `${(ms / 1000).toFixed(1)}s`;
}

function formatJson(value: Record<string, unknown> | undefined | null): string {
  try {
    if (!value || (typeof value === "object" && Object.keys(value).length === 0)) {
      return "—";
    }
    return JSON.stringify(value, null, 2);
  } catch {
    return "—";
  }
}
