from pydantic import BaseModel, Field

from app.schemas.questions import CitationResponse


class RiskComparisonRequest(BaseModel):
    ticker: str = Field(min_length=1)
    base_filing_id: int
    comparison_filing_id: int


class RiskThemeResponse(BaseModel):
    theme: str
    classification: str
    summary: str
    citations: list[CitationResponse]


class RiskComparisonResponse(BaseModel):
    themes: list[RiskThemeResponse]
    limitations: list[str]
