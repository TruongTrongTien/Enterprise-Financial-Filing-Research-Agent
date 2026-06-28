from dataclasses import dataclass

from app.services.retrieval import Citation, RetrievedChunk, format_citation


@dataclass(frozen=True)
class AnswerResult:
    answer: str
    citations: list[Citation]
    confidence: str
    limitations: list[str]


def answer_question(question: str, chunks: list[RetrievedChunk]) -> AnswerResult:
    if not chunks:
        return AnswerResult(
            answer="I do not have enough filing evidence to answer this question.",
            citations=[],
            confidence="low",
            limitations=["No relevant filing chunks were retrieved."],
        )

    selected = sorted(chunks, key=lambda chunk: chunk.score, reverse=True)[:3]
    evidence_sentence = selected[0].text.split(".")[0].strip()
    citations = [
        format_citation(chunk.chunk_id, chunk.section_name, chunk.source_url)
        for chunk in selected
    ]
    return AnswerResult(
        answer=f"Based on the retrieved filing evidence, {evidence_sentence}.",
        citations=citations,
        confidence="medium",
        limitations=[],
    )
