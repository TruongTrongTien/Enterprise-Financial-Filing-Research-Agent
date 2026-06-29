import type { ChatMemorySnapshot } from "@/lib/types";

type MemoryPanelProps = {
  memory: ChatMemorySnapshot | null;
};

export function MemoryPanel({ memory }: MemoryPanelProps) {
  return (
    <aside className="side-panel" aria-label="Memory context">
      <h2>Memory context</h2>
      {!memory ? (
        <p className="muted">Memory context appears after a chat response.</p>
      ) : (
        <dl className="memory-list">
          <dt>Ticker</dt>
          <dd>{memory.ticker ?? "Not set"}</dd>
          <dt>Years</dt>
          <dd>{memory.selected_years.length ? memory.selected_years.join(", ") : "Not set"}</dd>
          <dt>Filings</dt>
          <dd>{memory.selected_filing_ids.length ? memory.selected_filing_ids.join(", ") : "Not set"}</dd>
          <dt>Last tool</dt>
          <dd>{memory.last_tool_name ?? "Not set"}</dd>
          <dt>Chunks</dt>
          <dd>{memory.last_retrieved_chunk_ids.length ? memory.last_retrieved_chunk_ids.join(", ") : "Not set"}</dd>
        </dl>
      )}
    </aside>
  );
}
