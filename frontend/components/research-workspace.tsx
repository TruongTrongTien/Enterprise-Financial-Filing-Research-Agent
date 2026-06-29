"use client";

import { FormEvent, useMemo, useState } from "react";
import { sendChatMessage } from "@/lib/api";
import type { ChatMemorySnapshot, ChatTraceEntry, ChatTurn } from "@/lib/types";
import { ChatThread } from "./chat-thread";
import { MemoryPanel } from "./memory-panel";
import { TechnicalTracePanel } from "./technical-trace-panel";

const DEFAULT_MESSAGE = "Compare Apple's AI risk language between 2022 and 2023.";

export function ResearchWorkspace() {
  const [conversationId, setConversationId] = useState<string | null>(null);
  const [message, setMessage] = useState(DEFAULT_MESSAGE);
  const [turns, setTurns] = useState<ChatTurn[]>([]);
  const [trace, setTrace] = useState<ChatTraceEntry[]>([]);
  const [memory, setMemory] = useState<ChatMemorySnapshot | null>(null);
  const [error, setError] = useState("");
  const [isPending, setIsPending] = useState(false);

  const ready = useMemo(() => message.trim().length > 0 && !isPending, [message, isPending]);

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (!ready) {
      return;
    }

    const userMessage = message.trim();
    setError("");
    setIsPending(true);
    setTurns((current) => [...current, { role: "user", content: userMessage }]);

    try {
      const response = await sendChatMessage(conversationId, userMessage);
      setConversationId(response.conversation_id);
      setTrace(response.technical_trace);
      setMemory(response.memory);
      setTurns((current) => [
        ...current,
        { role: "assistant", content: response.assistant_message, response },
      ]);
      setMessage("");
    } catch {
      setError("The chat request failed. Check the backend service and the API base URL.");
    } finally {
      setIsPending(false);
    }
  }

  return (
    <main className="workspace-shell">
      <header className="workspace-header">
        <div>
          <h1 className="workspace-title">Filing Analyst Chat</h1>
          <p className="workspace-subtitle">
            LLM-planned tool-using agent with citations, memory, and technical trace.
          </p>
        </div>
        <div className="workspace-meta" aria-label="Workspace context">
          <div>
            <strong>API base</strong>
            <span className="muted">{process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000"}</span>
          </div>
          <div>
            <strong>Backend contract</strong>
            <span className="muted">POST /chat</span>
          </div>
        </div>
      </header>

      {error ? (
        <div className="status error" role="alert">
          {error}
        </div>
      ) : null}

      <div className="chat-layout">
        <section className="chat-panel" aria-label="Analyst chat">
          <ChatThread turns={turns} />
          <form className="composer" onSubmit={handleSubmit}>
            <textarea value={message} onChange={(event) => setMessage(event.target.value)} />
            <button className="primary-button" type="submit" disabled={!ready}>
              {isPending ? "Thinking..." : "Send"}
            </button>
          </form>
        </section>

        <div className="agent-sidebars">
          <TechnicalTracePanel trace={trace} />
          <MemoryPanel memory={memory} />
        </div>
      </div>
    </main>
  );
}
