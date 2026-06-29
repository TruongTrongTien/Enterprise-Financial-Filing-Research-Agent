from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    conversation_id: str | None = None
    message: str = Field(min_length=1)


class ChatCitation(BaseModel):
    chunk_id: int
    section_name: str
    source_url: str


class ChatVerification(BaseModel):
    status: str
    warnings: list[str]


class ChatTraceEntry(BaseModel):
    step_index: int
    step_type: str
    name: str
    status: str
    input_json: dict[str, object] = Field(default_factory=dict)
    output_json: dict[str, object] = Field(default_factory=dict)
    duration_ms: int = 0


class ChatMemorySnapshot(BaseModel):
    ticker: str | None = None
    company_name: str | None = None
    selected_filing_ids: list[int] = Field(default_factory=list)
    selected_years: list[int] = Field(default_factory=list)
    selected_sections: list[str] = Field(default_factory=list)
    last_tool_name: str | None = None
    last_retrieved_chunk_ids: list[int] = Field(default_factory=list)
    unresolved_question: str | None = None


class ChatResponse(BaseModel):
    conversation_id: str
    assistant_message: str
    citations: list[ChatCitation]
    verification: ChatVerification
    technical_trace: list[ChatTraceEntry]
    memory: ChatMemorySnapshot
    limitations: list[str]
