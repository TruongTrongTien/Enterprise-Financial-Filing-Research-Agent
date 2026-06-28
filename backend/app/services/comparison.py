from dataclasses import dataclass
from typing import Iterable

from app.services.retrieval import Citation, RetrievedChunk, format_citation


@dataclass(frozen=True)
class RiskTheme:
    theme: str
    classification: str
    summary: str
    citations: list[Citation]


THEME_TERMS: dict[str, set[str]] = {
    "supply chain": {"supply", "chain", "logistics", "manufacturing"},
    "artificial intelligence": {"artificial", "intelligence", "ai"},
    "privacy regulation": {"privacy", "regulation", "compliance"},
}


def _normalize_words(text: str) -> set[str]:
    return {word.lower().strip(".,;:()[]{}") for word in text.split()}


def _detect_themes(chunks: list[RetrievedChunk]) -> dict[str, list[RetrievedChunk]]:
    detected: dict[str, list[RetrievedChunk]] = {}
    for chunk in chunks:
        words = _normalize_words(chunk.text)
        for theme, terms in THEME_TERMS.items():
            if words & terms:
                detected.setdefault(theme, []).append(chunk)
    return detected


def _build_citations(chunks: Iterable[RetrievedChunk]) -> list[Citation]:
    return [
        format_citation(chunk.chunk_id, chunk.section_name, chunk.source_url)
        for chunk in list(chunks)[:2]
    ]


def compare_risk_factors(
    base_chunks: list[RetrievedChunk],
    comparison_chunks: list[RetrievedChunk],
) -> list[RiskTheme]:
    base_themes = _detect_themes(base_chunks)
    comparison_themes = _detect_themes(comparison_chunks)
    all_themes = sorted(set(base_themes) | set(comparison_themes))

    results: list[RiskTheme] = []
    for theme in all_themes:
        if theme not in base_themes:
            classification = "added"
            source_chunks = comparison_themes[theme]
        elif theme not in comparison_themes:
            classification = "removed"
            source_chunks = base_themes[theme]
        else:
            classification = "changed"
            source_chunks = comparison_themes[theme]

        results.append(
            RiskTheme(
                theme=theme,
                classification=classification,
                summary=f"{theme} is classified as {classification} in the comparison.",
                citations=_build_citations(source_chunks),
            )
        )

    return results
