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
