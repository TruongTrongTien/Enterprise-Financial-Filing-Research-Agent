import type { AnswerResponse } from "@/lib/types";

type AnswerPanelProps = {
  answer: AnswerResponse;
};

export function AnswerPanel({ answer }: AnswerPanelProps) {
  return (
    <section className="result-card" aria-label="Question answer">
      <div className="result-heading">
        <h3>Answer</h3>
        <span className="pill">Confidence: {answer.confidence}</span>
      </div>

      <p className="answer-text">{answer.answer}</p>

      {answer.limitations.length > 0 ? (
        <div>
          <h4>Limitations</h4>
          <ul className="list">
            {answer.limitations.map((limitation) => (
              <li key={limitation}>{limitation}</li>
            ))}
          </ul>
        </div>
      ) : null}

      {answer.citations.length > 0 ? (
        <div>
          <h4>Citations</h4>
          <ul className="citation-list">
            {answer.citations.map((citation) => (
              <li key={`${citation.chunk_id}-${citation.source_url}`}>
                <a className="citation-link" href={citation.source_url} target="_blank" rel="noreferrer">
                  <span className="pill">Chunk {citation.chunk_id}</span>
                  <span>{citation.section_name}</span>
                </a>
              </li>
            ))}
          </ul>
        </div>
      ) : (
        <p className="muted">No citations were returned for this answer.</p>
      )}
    </section>
  );
}
