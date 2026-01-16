import { useEffect, useMemo, useState } from "react";
import { Link, useSearchParams } from "react-router-dom";

export default function CaseFilesList() {
  const [params, setParams] = useSearchParams();

  const page = Number(params.get("page") || 1);
  const search = params.get("search") || "";

  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);

  const apiUrl = useMemo(() => {
    const usp = new URLSearchParams();
    if (search) usp.set("search", search);
    usp.set("page", String(page));
    return `/api/casefiles/?${usp.toString()}`;
  }, [page, search]);

  useEffect(() => {
    let cancelled = false;
    setLoading(true);

    fetch(apiUrl)
      .then((r) => r.json())
      .then((json) => {
        if (!cancelled) setData(json);
      })
      .catch(() => {
        if (!cancelled) setData({ count: 0, results: [] });
      })
      .finally(() => {
        if (!cancelled) setLoading(false);
      });

    return () => {
      cancelled = true;
    };
  }, [apiUrl]);

  const onSearchSubmit = (e) => {
    e.preventDefault();
    const form = new FormData(e.currentTarget);
    const q = (form.get("q") || "").toString();
    const next = {};
    if (q) next.search = q;
    // reset page à 1 quand on cherche
    setParams(next);
  };

  const goPage = (nextPage) => {
    const next = {};
    if (search) next.search = search;
    next.page = String(nextPage);
    setParams(next);
  };

  return (
    <div>
      <form onSubmit={onSearchSubmit} style={{ display: "flex", gap: 8, marginBottom: 16 }}>
        <input
          name="q"
          defaultValue={search}
          placeholder="Search (code, title, summary, location)..."
          style={{ flex: 1, padding: 10 }}
        />
        <button style={{ padding: "10px 14px" }}>Search</button>
      </form>

      {loading && <p>Loading...</p>}

      {!loading && data && (
        <>
          <p style={{ opacity: 0.8 }}>
            Total: <b>{data.count}</b>
          </p>

          <div style={{ display: "grid", gap: 10 }}>
            {data.results.map((c) => (
              <div key={c.id} style={{ border: "1px solid #ddd", borderRadius: 10, padding: 12 }}>
                <div style={{ display: "flex", justifyContent: "space-between", gap: 12 }}>
                  <div>
                    <div style={{ fontWeight: 700 }}>
                      <Link to={`/casefiles/${c.id}`}>{c.code}</Link> — {c.title}
                    </div>
                    <div style={{ opacity: 0.8, marginTop: 4 }}>
                      {c.season_ref} · Threat {c.threat_level} · {c.status} · {c.location_main}
                    </div>
                  </div>
                  <div style={{ opacity: 0.7 }}>{c.occurred_at}</div>
                </div>

                {c.tags?.length ? (
                  <div style={{ marginTop: 8, display: "flex", gap: 6, flexWrap: "wrap" }}>
                    {c.tags.map((t) => (
                      <span
                        key={t.id}
                        style={{
                          border: "1px solid #ccc",
                          borderRadius: 999,
                          padding: "2px 10px",
                          fontSize: 12,
                          opacity: 0.9,
                        }}
                      >
                        {t.name}
                      </span>
                    ))}
                  </div>
                ) : null}
              </div>
            ))}
          </div>

          <div style={{ display: "flex", gap: 8, justifyContent: "center", marginTop: 16 }}>
            <button disabled={page <= 1} onClick={() => goPage(page - 1)}>
              Prev
            </button>
            <span style={{ padding: "6px 10px" }}>Page {page}</span>
            <button disabled={!data.next} onClick={() => goPage(page + 1)}>
              Next
            </button>
          </div>
        </>
      )}
    </div>
  );
}
