from pydantic import BaseModel, Field


class QuestionRequest(BaseModel):
    ticker: str = Field(min_length=1)
    filing_id: int
    question: str = Field(min_length=1)


class CitationResponse(BaseModel):
    chunk_id: int
    section_name: str
    source_url: str


class AnswerResponse(BaseModel):
    answer: str
    citations: list[CitationResponse]
    confidence: str
    limitations: list[str]
