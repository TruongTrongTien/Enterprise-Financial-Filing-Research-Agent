from fastapi import APIRouter

from app.schemas.questions import AnswerResponse, CitationResponse, QuestionRequest
from app.services.qa import answer_question

router = APIRouter(tags=["questions"])


@router.post("/questions", response_model=AnswerResponse)
def create_question(request: QuestionRequest) -> AnswerResponse:
    result = answer_question(request.question, [])
    return AnswerResponse(
        answer=result.answer,
        citations=[
            CitationResponse(
                chunk_id=citation.chunk_id,
                section_name=citation.section_name,
                source_url=citation.source_url,
            )
            for citation in result.citations
        ],
        confidence=result.confidence,
        limitations=result.limitations,
    )
