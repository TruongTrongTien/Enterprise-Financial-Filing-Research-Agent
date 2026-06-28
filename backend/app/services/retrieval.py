from dataclasses import dataclass


@dataclass(frozen=True)
class Citation:
    chunk_id: int
    section_name: str
    source_url: str


@dataclass(frozen=True)
class RetrievedChunk:
    chunk_id: int
    filing_id: int
    section_name: str
    text: str
    source_url: str
    score: float


def score_text(query: str, text: str) -> float:
    query_terms = {term.lower() for term in query.split() if len(term) > 2}
    text_terms = {term.lower().strip(".,;:()") for term in text.split()}
    if not query_terms:
        return 0.0
    return len(query_terms & text_terms) / len(query_terms)


def format_citation(chunk_id: int, section_name: str, source_url: str) -> Citation:
    return Citation(chunk_id=chunk_id, section_name=section_name, source_url=source_url)
