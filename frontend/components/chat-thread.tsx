import type { ChatTurn } from "@/lib/types";

type ChatThreadProps = {
  turns: ChatTurn[];
};

export function ChatThread({ turns }: ChatThreadProps) {
  if (turns.length === 0) {
    return <p className="muted">No chat messages yet. Ask a filing research question to begin.</p>;
  }

  return (
    <div className="chat-thread" aria-label="Chat thread">
      {turns.map((turn, index) => (
        <article className={`chat-message ${turn.role}`} key={`${turn.role}-${index}`}>
          <div className="chat-role">{turn.role === "user" ? "User" : "Analyst agent"}</div>
          <p>{turn.content}</p>
          {turn.response ? (
            <div className="chat-evidence">
              <span className="pill">Verification: {turn.response.verification.status}</span>
              {turn.response.citations.length > 0 ? (
                <ul className="citation-list">
                  {turn.response.citations.map((citation) => (
                    <li key={`${citation.chunk_id}-${citation.source_url}`}>
                      <span className="pill">Chunk {citation.chunk_id}</span>
                      <span>{citation.section_name}</span>
                    </li>
                  ))}
                </ul>
              ) : (
                <p className="muted">No citations returned.</p>
              )}
            </div>
          ) : null}
        </article>
      ))}
    </div>
  );
}
