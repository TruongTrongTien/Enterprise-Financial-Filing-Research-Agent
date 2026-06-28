import type { RiskComparisonResponse } from "@/lib/types";

type ComparisonTableProps = {
  comparison: RiskComparisonResponse;
};

export function ComparisonTable({ comparison }: ComparisonTableProps) {
  return (
    <section className="result-card" aria-label="Risk factor comparison">
      <div className="result-heading">
        <h3>Year-over-year risk comparison</h3>
        <span className="pill">{comparison.themes.length} themes</span>
      </div>

      {comparison.limitations.length > 0 ? (
        <div>
          <h4>Limitations</h4>
          <ul className="list">
            {comparison.limitations.map((limitation) => (
              <li key={limitation}>{limitation}</li>
            ))}
          </ul>
        </div>
      ) : null}

      {comparison.themes.length > 0 ? (
        <div className="table-wrap">
          <table className="comparison-table">
            <thead>
              <tr>
                <th>Theme</th>
                <th>Classification</th>
                <th>Summary</th>
                <th>Citations</th>
              </tr>
            </thead>
            <tbody>
              {comparison.themes.map((theme) => (
                <tr key={`${theme.theme}-${theme.classification}`}>
                  <td>{theme.theme}</td>
                  <td>{theme.classification}</td>
                  <td>{theme.summary}</td>
                  <td>
                    {theme.citations.length > 0 ? (
                      <ul>
                        {theme.citations.map((citation) => (
                          <li key={`${citation.chunk_id}-${citation.source_url}`}>
                            <a href={citation.source_url} target="_blank" rel="noreferrer">
                              Chunk {citation.chunk_id}: {citation.section_name}
                            </a>
                          </li>
                        ))}
                      </ul>
                    ) : (
                      <span className="muted">No citations returned</span>
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      ) : (
        <p className="muted">No risk themes were returned for this comparison yet.</p>
      )}
    </section>
  );
}
