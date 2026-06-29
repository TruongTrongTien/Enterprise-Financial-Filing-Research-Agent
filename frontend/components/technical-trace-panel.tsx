import type { ChatTraceEntry } from "@/lib/types";

type TechnicalTracePanelProps = {
  trace: ChatTraceEntry[];
};

export function TechnicalTracePanel({ trace }: TechnicalTracePanelProps) {
  return (
    <aside className="side-panel" aria-label="Technical trace">
      <h2>Technical trace</h2>
      {trace.length === 0 ? (
        <p className="muted">Trace appears after the first response.</p>
      ) : (
        <ol className="trace-list">
          {trace.map((entry) => (
            <li key={entry.step_index}>
              <strong>
                {entry.step_index}. {entry.step_type}: {entry.name}
              </strong>
              <span className="pill">{entry.status}</span>
              <pre>{JSON.stringify(entry.output_json, null, 2)}</pre>
            </li>
          ))}
        </ol>
      )}
    </aside>
  );
}
