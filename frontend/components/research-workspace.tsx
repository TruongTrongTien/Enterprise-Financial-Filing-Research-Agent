"use client";

import { FormEvent, KeyboardEvent, useMemo, useState } from "react";
import { sendChatMessage } from "@/lib/api";
import type { ChatMemorySnapshot, ChatTraceEntry, ChatTurn } from "@/lib/types";
import { ChatThread } from "./chat-thread";
import { MemoryPanel } from "./memory-panel";
import { TechnicalTracePanel } from "./technical-trace-panel";

const API_BASE = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

type RightTab = "trace" | "memory";

type Conversation = {
  /** Stable local id used as React key and active-selection id. */
  id: string;
  /** Server-issued conversation id once the backend has responded at least once. */
  serverId: string | null;
  title: string;
  turns: ChatTurn[];
  trace: ChatTraceEntry[];
  memory: ChatMemorySnapshot | null;
  startedAt: number;
};

function newLocalId(): string {
  // Only called on user action (client side), so non-deterministic input is safe.
  if (typeof crypto !== "undefined" && "randomUUID" in crypto) {
    return crypto.randomUUID();
  }
  return `local-${Date.now()}-${Math.random().toString(16).slice(2)}`;
}

export function ResearchWorkspace() {
  const [message, setMessage] = useState("");
  const [errorTurn, setErrorTurn] = useState<string | null>(null);
  const [isPending, setIsPending] = useState(false);
  const [leftCollapsed, setLeftCollapsed] = useState(false);
  const [rightCollapsed, setRightCollapsed] = useState(false);
  const [rightTab, setRightTab] = useState<RightTab>("trace");

  // Conversations are created lazily — never during initial render — to keep
  // SSR output deterministic and avoid hydration mismatch.
  const [conversations, setConversations] = useState<Conversation[]>([]);
  const [activeId, setActiveId] = useState<string | null>(null);

  const active = useMemo(
    () => (activeId ? conversations.find((c) => c.id === activeId) ?? null : null),
    [conversations, activeId],
  );

  const ready = useMemo(() => message.trim().length > 0 && !isPending, [message, isPending]);
  const memoryCount = useMemo(() => countMemory(active?.memory ?? null), [active]);

  const historyForList = useMemo(
    () => [...conversations].sort((a, b) => b.startedAt - a.startedAt),
    [conversations],
  );

  async function submit() {
    if (!ready) return;
    const userMessage = message.trim();
    setErrorTurn(null);
    setIsPending(true);
    setMessage("");

    let currentId = activeId;
    if (!currentId) {
      // Lazily create the conversation on the first message.
      const created: Conversation = {
        id: newLocalId(),
        serverId: null,
        title: truncate(userMessage, 64),
        turns: [{ role: "user", content: userMessage }],
        trace: [],
        memory: null,
        startedAt: Date.now(),
      };
      currentId = created.id;
      setConversations((all) => [...all, created]);
      setActiveId(created.id);
    } else {
      // Append user turn to the existing active conversation.
      setConversations((all) =>
        all.map((c) =>
          c.id === currentId
            ? {
                ...c,
                title: c.turns.length === 0 ? truncate(userMessage, 64) : c.title,
                turns: [...c.turns, { role: "user", content: userMessage }],
              }
            : c,
        ),
      );
    }

    const serverIdForRequest = conversations.find((c) => c.id === currentId)?.serverId ?? null;

    try {
      const response = await sendChatMessage(serverIdForRequest, userMessage);
      setConversations((all) =>
        all.map((c) =>
          c.id === currentId
            ? {
                ...c,
                serverId: response.conversation_id,
                trace: response.technical_trace,
                memory: response.memory,
                turns: [
                  ...c.turns,
                  { role: "assistant", content: response.assistant_message, response },
                ],
              }
            : c,
        ),
      );
    } catch {
      setErrorTurn("Couldn't reach the API. Check the backend service and the API base URL.");
    } finally {
      setIsPending(false);
    }
  }

  function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    void submit();
  }

  function handleKeyDown(event: KeyboardEvent<HTMLTextAreaElement>) {
    if (event.key === "Enter" && !event.shiftKey) {
      event.preventDefault();
      void submit();
    }
  }

  function startNewConversation() {
    // Don't create any state here — a conversation is created lazily when the
    // user actually sends a message.
    setActiveId(null);
    setMessage("");
    setErrorTurn(null);
  }

  function selectConversation(id: string) {
    setActiveId(id);
    setErrorTurn(null);
  }

  return (
    <main
      className={`app-shell ${leftCollapsed ? "left-collapsed" : ""} ${rightCollapsed ? "right-collapsed" : ""}`}
    >
      <aside className={`rail-left ${leftCollapsed ? "collapsed" : ""}`} aria-label="Conversations">
        <div className="rail-left-header">
          {!leftCollapsed ? (
            <div className="brand">
              <span className="brand-dot" aria-hidden />
              <span className="brand-text">Filing Analyst</span>
            </div>
          ) : (
            <span className="brand-dot" aria-hidden />
          )}
          <button
            type="button"
            className="rail-toggle"
            onClick={() => setLeftCollapsed((v) => !v)}
            aria-label={leftCollapsed ? "Expand left sidebar" : "Collapse left sidebar"}
            title={leftCollapsed ? "Expand" : "Collapse"}
          >
            <ChevronIcon direction={leftCollapsed ? "right" : "left"} />
          </button>
        </div>

        {!leftCollapsed ? (
          <div className="rail-left-body">
            <button type="button" className="new-conversation" onClick={startNewConversation}>
              <PlusIcon /> New Conversation
            </button>

            <div className="recent-section">
              <div className="recent-label">History</div>
              {historyForList.length === 0 ? (
                <p className="empty-state-dark">No conversations yet. Send a message to start.</p>
              ) : (
                <ul className="recent-list" aria-label="Conversation history">
                  {historyForList.map((c) => {
                    const isActive = c.id === activeId;
                    return (
                      <li key={c.id}>
                        <button
                          type="button"
                          className={`recent-item ${isActive ? "active" : ""}`}
                          onClick={() => selectConversation(c.id)}
                          title={c.title}
                        >
                          <span className="recent-item-meta">
                            <span className={`recent-status ${isActive ? "active" : ""}`} aria-hidden />
                            <span className="recent-time">{formatTime(c.startedAt)}</span>
                          </span>
                          <span className="recent-question">{c.title}</span>
                          <span className="recent-stats">
                            <span title="Turns">{c.turns.length} turns</span>
                            {c.trace.length > 0 ? <span title="Trace steps">· {c.trace.length} steps</span> : null}
                          </span>
                        </button>
                      </li>
                    );
                  })}
                </ul>
              )}
            </div>
          </div>
        ) : (
          <div className="rail-left-body">
            <button
              type="button"
              className="new-conversation"
              onClick={startNewConversation}
              aria-label="New conversation"
              style={{ padding: 8 }}
            >
              <PlusIcon />
            </button>
            <div style={{ flex: 1 }} />
          </div>
        )}

        <div className="user-chip">
          <span className="user-avatar" aria-hidden>
            ?
          </span>
          {!leftCollapsed ? (
            <span className="user-text">
              <span className="user-name">Anonymous</span>
              <span className="user-role">Local session</span>
            </span>
          ) : null}
        </div>
      </aside>

      <section className="center" aria-label="Filing Analyst Chat">
        <header className="center-header">
          <div>
            <h1>Filing Analyst</h1>
            <p>Citation-grounded chat over US 10-K filings.</p>
            <p className="center-header-id">
              <span className="muted">Conversation</span>
              <code className="conv-id">{conversationIdLabel(active)}</code>
              {active ? (
                <button
                  type="button"
                  className="copy-id"
                  onClick={() => {
                    const id = active.serverId ?? active.id;
                    if (id && navigator.clipboard) void navigator.clipboard.writeText(id);
                  }}
                  title="Copy conversation id"
                  aria-label="Copy conversation id"
                >
                  <CopyIcon />
                </button>
              ) : null}
            </p>
          </div>
          <div style={{ display: "flex", alignItems: "center", gap: 12 }}>
            <span className="pill-status success" aria-label="Backend status">
              <span aria-hidden style={{ marginRight: 6 }}>●</span> Online
            </span>
            {rightCollapsed ? (
              <button
                type="button"
                className="rail-toggle on-light"
                onClick={() => setRightCollapsed(false)}
                aria-label="Show agent context"
                title="Show agent context"
              >
                <ChevronIcon direction="left" />
              </button>
            ) : null}
          </div>
        </header>

        <div className="thread">
          <div className="thread-inner">
            <ChatThread turns={active?.turns ?? []} isPending={isPending} errorTurn={errorTurn} />
          </div>
        </div>

        <form className="composer" onSubmit={handleSubmit}>
          <div className="composer-inner">
            <textarea
              aria-label="Message"
              placeholder="Ask about a filing… try: Compare risk factors for MSFT 2022 vs 2023"
              value={message}
              onChange={(event) => setMessage(event.target.value)}
              onKeyDown={handleKeyDown}
            />
            <div className="composer-row">
              <span className="composer-meta">API · {API_BASE}</span>
              <button type="submit" className="send-button" disabled={!ready}>
                {isPending ? "Thinking…" : "Send"}
              </button>
            </div>
          </div>
        </form>
      </section>

      {!rightCollapsed ? (
        <aside className="rail-right" aria-label="Agent context">
          <div className="rail-right-tabs" role="tablist">
            <button
              role="tab"
              type="button"
              aria-selected={rightTab === "trace"}
              className={`rail-tab ${rightTab === "trace" ? "active" : ""}`}
              onClick={() => setRightTab("trace")}
            >
              Trace
              {(active?.trace.length ?? 0) > 0 ? (
                <span className="rail-tab-badge">{active!.trace.length}</span>
              ) : null}
            </button>
            <button
              role="tab"
              type="button"
              aria-selected={rightTab === "memory"}
              className={`rail-tab ${rightTab === "memory" ? "active" : ""}`}
              onClick={() => setRightTab("memory")}
            >
              Memory
              {memoryCount > 0 ? <span className="rail-tab-badge">{memoryCount}</span> : null}
            </button>
            <button
              type="button"
              className="rail-toggle on-light right-collapse"
              onClick={() => setRightCollapsed(true)}
              aria-label="Collapse right sidebar"
              title="Collapse"
            >
              <ChevronIcon direction="right" />
            </button>
          </div>
          <div className="rail-right-body">
            {rightTab === "trace" ? (
              <TechnicalTracePanel trace={active?.trace ?? []} isPending={isPending} />
            ) : (
              <MemoryPanel memory={active?.memory ?? null} />
            )}
          </div>
        </aside>
      ) : null}
    </main>
  );
}

function conversationIdLabel(c: Conversation | null): string {
  if (!c) return "— not started";
  if (c.serverId) return c.serverId;
  return `${c.id} (local)`;
}

function countMemory(memory: ChatMemorySnapshot | null): number {
  if (!memory) return 0;
  let n = 0;
  if (memory.ticker) n++;
  if (memory.selected_filing_ids.length) n++;
  if (memory.selected_years.length) n++;
  if (memory.last_tool_name) n++;
  if (memory.last_retrieved_chunk_ids.length) n++;
  return n;
}

function truncate(s: string, max: number): string {
  if (s.length <= max) return s;
  return s.slice(0, max - 1).trimEnd() + "…";
}

function formatTime(ms: number): string {
  const d = new Date(ms);
  const hh = String(d.getHours()).padStart(2, "0");
  const mm = String(d.getMinutes()).padStart(2, "0");
  return `${hh}:${mm}`;
}

function ChevronIcon({ direction }: { direction: "left" | "right" }) {
  return (
    <svg viewBox="0 0 16 16" width="16" height="16" fill="none" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" strokeLinejoin="round">
      {direction === "left" ? <path d="M10 4l-4 4 4 4" /> : <path d="M6 4l4 4-4 4" />}
    </svg>
  );
}

function PlusIcon() {
  return (
    <svg width="14" height="14" viewBox="0 0 16 16" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round">
      <path d="M8 3v10M3 8h10" />
    </svg>
  );
}

function CopyIcon() {
  return (
    <svg width="12" height="12" viewBox="0 0 16 16" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
      <rect x="5" y="5" width="9" height="9" rx="1.5" />
      <path d="M11 5V3.5A1.5 1.5 0 0 0 9.5 2h-6A1.5 1.5 0 0 0 2 3.5v6A1.5 1.5 0 0 0 3.5 11H5" />
    </svg>
  );
}
