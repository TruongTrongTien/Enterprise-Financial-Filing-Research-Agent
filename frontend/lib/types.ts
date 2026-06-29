export type Citation = {
  chunk_id: number;
  section_name: string;
  source_url: string;
};

export type AnswerResponse = {
  answer: string;
  citations: Citation[];
  confidence: string;
  limitations: string[];
};

export type RiskTheme = {
  theme: string;
  classification: string;
  summary: string;
  citations: Citation[];
};

export type RiskComparisonResponse = {
  themes: RiskTheme[];
  limitations: string[];
};

export type ChatVerification = {
  status: string;
  warnings: string[];
};

export type ChatTraceEntry = {
  step_index: number;
  step_type: string;
  name: string;
  status: string;
  input_json: Record<string, unknown>;
  output_json: Record<string, unknown>;
  duration_ms: number;
};

export type ChatMemorySnapshot = {
  ticker: string | null;
  company_name: string | null;
  selected_filing_ids: number[];
  selected_years: number[];
  selected_sections: string[];
  last_tool_name: string | null;
  last_retrieved_chunk_ids: number[];
  unresolved_question: string | null;
};

export type ChatResponse = {
  conversation_id: string;
  assistant_message: string;
  citations: Citation[];
  verification: ChatVerification;
  technical_trace: ChatTraceEntry[];
  memory: ChatMemorySnapshot;
  limitations: string[];
};

export type ChatTurn = {
  role: "user" | "assistant";
  content: string;
  response?: ChatResponse;
};
