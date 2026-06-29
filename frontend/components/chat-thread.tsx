import type { ChatTurn, Citation } from "@/lib/types";

type ChatThreadProps = {
  turns: ChatTurn[];
  isPending: boolean;
  errorTurn: string | null;
};

const INTRO = "Hi, I'm your filing analyst. Ask me about any US public-company 10-K. I'll plan tool calls, cite the source filing, and show my work in the side panel.";

export function ChatThread({ turns, isPending, errorTurn }: ChatThreadProps) {
  return (
    <>
      {turns.length === 0 ? (
        <article className="chat-turn-assistant">
          <p className="chat-turn-prose">{INTRO}</p>
        </article>
      ) : null}

      {turns.map((turn, index) =>
        turn.role === "user" ? (
          <article className="chat-turn-user" key={`u-${index}`}>
            <p className="chat-turn-prose">{turn.content}</p>
          </article>
        ) : (
          <AssistantTurn key={`a-${index}`} turn={turn} />
        ),
      )}

      {isPending ? (
        <article className="chat-turn-assistant pending" aria-live="polite">
          <span>
            <span className="pending-dot" /> Thinking…
          </span>
        </article>
      ) : null}

      {errorTurn ? (
        <article className="chat-turn-assistant error" role="alert">
          <p className="chat-turn-prose">{errorTurn}</p>
        </article>
      ) : null}
    </>
  );
}

function AssistantTurn({ turn }: { turn: ChatTurn }) {
  const response = turn.response;

  return (
    <article className="chat-turn-assistant">
      <p className="chat-turn-prose">{turn.content}</p>

      {response && response.citations.length > 0 ? <InlineCitationStrip citations={response.citations} /> : null}

      {response && response.limitations.length > 0 ? (
        <div className="assistant-limitations">
          <h4>Limitations</h4>
          <ul>
            {response.limitations.map((limitation) => (
              <li key={limitation}>{limitation}</li>
            ))}
          </ul>
        </div>
      ) : null}

      {response ? (
        <div style={{ display: "flex", gap: 8, flexWrap: "wrap" }}>
          <ConfidencePill status={response.verification.status} />
        </div>
      ) : null}
    </article>
  );
}

function ConfidencePill({ status }: { status: string }) {
  const lower = status.toLowerCase();
  const variant = lower.includes("ok") || lower.includes("success") || lower.includes("verified") ? "success" : "info";
  return (
    <span className={`pill-status ${variant}`}>
      Verification · {status}
    </span>
  );
}

function InlineCitationStrip({ citations }: { citations: Citation[] }) {
  return (
    <div className="assistant-citations">
      <h4>Citations</h4>
      <ul>
        {citations.map((c) => (
          <li key={`${c.chunk_id}-${c.source_url}`}>
            <a className="citation-chip" href={c.source_url} target="_blank" rel="noreferrer">
              {c.section_name || `Chunk ${c.chunk_id}`}
            </a>
          </li>
        ))}
      </ul>
    </div>
  );
}
