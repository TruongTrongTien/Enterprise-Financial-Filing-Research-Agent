"use client";

import { FormEvent, useMemo, useState } from "react";
import { askQuestion, compareRiskFactors } from "@/lib/api";
import type { AnswerResponse, RiskComparisonResponse } from "@/lib/types";
import { AnswerPanel } from "./answer-panel";
import { ComparisonTable } from "./comparison-table";

type PendingAction = "question" | "comparison" | null;

const DEFAULT_QUESTION = "What supply chain risks are mentioned?";

export function ResearchWorkspace() {
  const [ticker, setTicker] = useState("AAPL");
  const [filingId, setFilingId] = useState("1");
  const [question, setQuestion] = useState(DEFAULT_QUESTION);
  const [baseFilingId, setBaseFilingId] = useState("1");
  const [comparisonFilingId, setComparisonFilingId] = useState("2");
  const [answer, setAnswer] = useState<AnswerResponse | null>(null);
  const [comparison, setComparison] = useState<RiskComparisonResponse | null>(null);
  const [error, setError] = useState("");
  const [pendingAction, setPendingAction] = useState<PendingAction>(null);

  const questionReady = useMemo(() => ticker.trim().length > 0 && filingId.trim().length > 0 && question.trim().length > 0, [ticker, filingId, question]);
  const comparisonReady = useMemo(
    () =>
      ticker.trim().length > 0 &&
      baseFilingId.trim().length > 0 &&
      comparisonFilingId.trim().length > 0,
    [ticker, baseFilingId, comparisonFilingId],
  );

  async function handleQuestionSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setError("");
    setPendingAction("question");

    try {
      const response = await askQuestion(ticker.trim(), Number(filingId), question.trim());
      setAnswer(response);
    } catch {
      setError("The question request failed. Check the backend service and the API base URL.");
    } finally {
      setPendingAction(null);
    }
  }

  async function handleComparisonSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setError("");
    setPendingAction("comparison");

    try {
      const response = await compareRiskFactors(ticker.trim(), Number(baseFilingId), Number(comparisonFilingId));
      setComparison(response);
    } catch {
      setError("The comparison request failed. Check the backend service and the API base URL.");
    } finally {
      setPendingAction(null);
    }
  }

  return (
    <main className="workspace-shell">
      <header className="workspace-header">
        <div>
          <h1 className="workspace-title">Filing Research Workspace</h1>
          <p className="workspace-subtitle">
            Single-company research workspace for citation-grounded Q&A and year-over-year risk comparison.
          </p>
        </div>

        <div className="workspace-meta" aria-label="Workspace context">
          <div>
            <strong>API base</strong>
            <span className="muted">{process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000"}</span>
          </div>
          <div>
            <strong>Backend contract</strong>
            <span className="muted">POST /questions, POST /comparisons/risk-factors</span>
          </div>
        </div>
      </header>

      <div className="banner">
        This workspace is wired for a controlled MVP flow. Filing IDs are entered manually because the filings list endpoint is not part of this task.
      </div>

      {error ? (
        <div className="status error" role="alert">
          {error}
        </div>
      ) : null}

      <div className="workspace-grid">
        <section className="panel" aria-labelledby="question-panel-title">
          <h2 id="question-panel-title">Filing Q&A</h2>
          <p className="panel-description">
            Ask a question against one filing and review the answer, confidence, limitations, and citations.
          </p>

          <form onSubmit={handleQuestionSubmit}>
            <div className="form-grid">
              <label className="field">
                <span>Ticker</span>
                <input value={ticker} onChange={(event) => setTicker(event.target.value)} placeholder="AAPL" />
              </label>

              <label className="field">
                <span>Filing ID</span>
                <input
                  type="number"
                  inputMode="numeric"
                  min="1"
                  step="1"
                  value={filingId}
                  onChange={(event) => setFilingId(event.target.value)}
                />
              </label>

              <div className="field">
                <span>Ready</span>
                <div className="pill-row">
                  <span className="pill">{questionReady ? "Yes" : "No"}</span>
                </div>
              </div>
            </div>

            <label className="field">
              <span>Question</span>
              <textarea value={question} onChange={(event) => setQuestion(event.target.value)} />
            </label>

            <div className="inline-actions">
              <button className="primary-button" type="submit" disabled={!questionReady || pendingAction !== null}>
                {pendingAction === "question" ? "Asking..." : "Ask question"}
              </button>
              <button
                className="secondary-button"
                type="button"
                onClick={() => {
                  setTicker("AAPL");
                  setFilingId("1");
                  setQuestion(DEFAULT_QUESTION);
                  setAnswer(null);
                  setError("");
                }}
              >
                Reset Q&A
              </button>
            </div>
          </form>

          <div className="result-block">
            {answer ? <AnswerPanel answer={answer} /> : <p className="muted">No answer loaded yet. Submit a question to populate this panel.</p>}
          </div>
        </section>

        <section className="panel" aria-labelledby="comparison-panel-title">
          <h2 id="comparison-panel-title">Year-over-year risk comparison</h2>
          <p className="panel-description">
            Compare the risk-factor signal between two filings for the same company.
          </p>

          <form onSubmit={handleComparisonSubmit}>
            <div className="form-grid">
              <label className="field">
                <span>Ticker</span>
                <input value={ticker} onChange={(event) => setTicker(event.target.value)} placeholder="AAPL" />
              </label>

              <label className="field">
                <span>Base Filing ID</span>
                <input
                  type="number"
                  inputMode="numeric"
                  min="1"
                  step="1"
                  value={baseFilingId}
                  onChange={(event) => setBaseFilingId(event.target.value)}
                />
              </label>

              <label className="field">
                <span>Comparison Filing ID</span>
                <input
                  type="number"
                  inputMode="numeric"
                  min="1"
                  step="1"
                  value={comparisonFilingId}
                  onChange={(event) => setComparisonFilingId(event.target.value)}
                />
              </label>
            </div>

            <div className="inline-actions">
              <button className="primary-button" type="submit" disabled={!comparisonReady || pendingAction !== null}>
                {pendingAction === "comparison" ? "Comparing..." : "Run comparison"}
              </button>
              <button
                className="secondary-button"
                type="button"
                onClick={() => {
                  setTicker("AAPL");
                  setBaseFilingId("1");
                  setComparisonFilingId("2");
                  setComparison(null);
                  setError("");
                }}
              >
                Reset comparison
              </button>
            </div>
          </form>

          <div className="result-block">
            {comparison ? (
              <ComparisonTable comparison={comparison} />
            ) : (
              <p className="muted">No comparison loaded yet. Run the comparison to populate this panel.</p>
            )}
          </div>
        </section>
      </div>
    </main>
  );
}
