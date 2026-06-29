from app.agents.answer_writer import AnswerWriter
from app.agents.citation_verifier import CitationVerifier
from app.agents.trace import TraceRecorder


def test_answer_writer_uses_comparison_tool_output() -> None:
    writer = AnswerWriter()

    answer = writer.write(
        [
            {
                "tool_name": "compare_risk_factors",
                "output": {
                    "themes": [
                        {
                            "theme": "artificial intelligence",
                            "classification": "added",
                            "summary": "AI regulation appears as a new risk.",
                            "citations": [
                                {
                                    "chunk_id": 2,
                                    "section_name": "Risk Factors",
                                    "source_url": "sample-data/filings/AAPL-2023-10K-risk-factors.txt",
                                }
                            ],
                        }
                    ],
                    "limitations": [],
                },
            }
        ]
    )

    assert "artificial intelligence" in answer.message
    assert answer.citations[0]["chunk_id"] == 2


def test_citation_verifier_marks_answer_without_citations_unsupported() -> None:
    verifier = CitationVerifier()

    result = verifier.verify("Unsupported answer", [])

    assert result.status == "unsupported"
    assert result.warnings == ["No citations were returned for the answer."]


def test_trace_recorder_assigns_step_indexes() -> None:
    recorder = TraceRecorder()

    recorder.record("planner", "FakePlanner", {"message": "hello"}, {"decision": "tool_call"}, "completed")
    recorder.record("tool", "search_filing", {"ticker": "AAPL"}, {"chunks": []}, "completed")

    assert recorder.entries[0].step_index == 1
    assert recorder.entries[1].step_index == 2
