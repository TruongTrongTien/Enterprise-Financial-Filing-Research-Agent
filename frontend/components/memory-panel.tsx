import type { ChatMemorySnapshot } from "@/lib/types";

type MemoryPanelProps = {
  memory: ChatMemorySnapshot | null;
};

export function MemoryPanel({ memory }: MemoryPanelProps) {
  return (
    <section aria-label="Memory">
      <h2 className="section-label">Memory</h2>
      <dl className="memory-list">
        <Row label="Current Ticker" value={memory?.ticker ?? null} tickerChip />
        <Row
          label="Active Filings"
          value={memory && memory.selected_filing_ids.length ? memory.selected_filing_ids.join(", ") : null}
        />
        <Row
          label="Years"
          value={memory && memory.selected_years.length ? memory.selected_years.join(", ") : null}
        />
        <Row label="Last Tool" value={memory?.last_tool_name ?? null} />
        <Row
          label="Pinned Citations"
          value={memory && memory.last_retrieved_chunk_ids.length ? String(memory.last_retrieved_chunk_ids.length) : null}
        />
      </dl>
    </section>
  );
}

function Row({ label, value, tickerChip = false }: { label: string; value: string | null; tickerChip?: boolean }) {
  return (
    <div className="memory-row">
      <dt className="memory-label">{label}</dt>
      <dd className="memory-value">
        {value === null ? <span className="muted">—</span> : tickerChip ? (
          <span className="ticker-chip on-light">{value}</span>
        ) : (
          value
        )}
      </dd>
    </div>
  );
}
