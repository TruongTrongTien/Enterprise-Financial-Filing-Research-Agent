from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class VerificationResult:
    status: str
    warnings: list[str]


class CitationVerifier:
    def verify(self, answer: str, citations: list[dict[str, object]]) -> VerificationResult:
        if not citations:
            return VerificationResult(
                status="unsupported",
                warnings=["No citations were returned for the answer."],
            )
        if len(answer.split()) > 80 and len(citations) == 1:
            return VerificationResult(
                status="partially_supported",
                warnings=["The answer is broad but has only one citation."],
            )
        return VerificationResult(status="supported", warnings=[])
