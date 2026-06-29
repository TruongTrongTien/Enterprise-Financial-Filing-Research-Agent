import type { AnswerResponse, ChatResponse, RiskComparisonResponse } from "./types";

const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

async function requestJson<T>(path: string, body: Record<string, unknown>): Promise<T> {
  const response = await fetch(`${API_BASE_URL}${path}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });

  if (!response.ok) {
    throw new Error(`Request to ${path} failed`);
  }

  return (await response.json()) as T;
}

export async function askQuestion(ticker: string, filingId: number, question: string): Promise<AnswerResponse> {
  return requestJson<AnswerResponse>("/questions", {
    ticker,
    filing_id: filingId,
    question,
  });
}

export async function compareRiskFactors(
  ticker: string,
  baseFilingId: number,
  comparisonFilingId: number,
): Promise<RiskComparisonResponse> {
  return requestJson<RiskComparisonResponse>("/comparisons/risk-factors", {
    ticker,
    base_filing_id: baseFilingId,
    comparison_filing_id: comparisonFilingId,
  });
}

export async function sendChatMessage(conversationId: string | null, message: string): Promise<ChatResponse> {
  return requestJson<ChatResponse>("/chat", {
    conversation_id: conversationId,
    message,
  });
}
