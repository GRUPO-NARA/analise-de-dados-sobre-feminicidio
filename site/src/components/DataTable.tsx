"use client";

import { useId, useMemo, useState, type ReactNode } from "react";
import { normalize } from "@/lib/text";

type Props = {
  head: ReactNode[];
  align: (string | null)[];
  rows: ReactNode[][];
  keys: string[][];
};

// Números em pt-BR: "1.504", "44,4%", "15,8% / 67,4%" → usa o primeiro número da célula.
function parseNum(s: string): number | null {
  const m = /-?\d{1,3}(?:\.\d{3})+(?:,\d+)?|-?\d+(?:,\d+)?/.exec(s);
  return m ? Number(m[0].replace(/\./g, "").replace(",", ".")) : null;
}

const startsWithNumber = (s: string) => /^[~≈<>+−\-–]?\s*(R\$\s*)?\d/.test(s);

export default function DataTable({ head, align, rows, keys }: Props) {
  const [sort, setSort] = useState<{ col: number; dir: 1 | -1 } | null>(null);
  const [query, setQuery] = useState("");
  const filterId = useId();

  const numeric = useMemo(
    () =>
      head.map((_, c) => {
        const vals = keys.map((r) => r[c] ?? "").filter((v) => v && v !== "—" && v !== "-");
        return vals.length > 0 && vals.filter(startsWithNumber).length / vals.length >= 0.6;
      }),
    [head, keys],
  );

  const order = useMemo(() => {
    let idx = rows.map((_, i) => i);
    const q = normalize(query.trim());
    if (q) idx = idx.filter((i) => normalize(keys[i].join(" ")).includes(q));
    if (sort) {
      const { col, dir } = sort;
      idx = [...idx].sort((a, b) => {
        const ka = keys[a][col] ?? "";
        const kb = keys[b][col] ?? "";
        if (numeric[col]) {
          const na = parseNum(ka);
          const nb = parseNum(kb);
          if (na === null && nb === null) return 0;
          if (na === null) return 1;
          if (nb === null) return -1;
          return (na - nb) * dir;
        }
        return ka.localeCompare(kb, "pt-BR", { numeric: true, sensitivity: "base" }) * dir;
      });
    }
    return idx;
  }, [rows, keys, query, sort, numeric]);

  const sortable = rows.length >= 3;
  const filterable = rows.length >= 6;

  function toggle(col: number) {
    setSort((s) => {
      if (!s || s.col !== col) return { col, dir: numeric[col] ? -1 : 1 };
      if (s.dir === (numeric[col] ? -1 : 1)) return { col, dir: s.dir === 1 ? -1 : 1 };
      return null;
    });
  }

  return (
    <div className="table-block">
      {filterable && (
        <div className="table-tools">
          <label htmlFor={filterId} className="sr-only">
            Filtrar linhas da tabela
          </label>
          <input
            id={filterId}
            type="search"
            placeholder="Filtrar linhas…"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
          />
          <span className="table-count">
            {order.length === rows.length ? `${rows.length} linhas` : `${order.length} de ${rows.length} linhas`}
          </span>
        </div>
      )}
      <div className="table-wrap">
        <table>
          <thead>
            <tr>
              {head.map((h, c) => {
                const active = sort?.col === c;
                const ariaSort = active ? (sort!.dir === 1 ? "ascending" : "descending") : undefined;
                const style = align[c] ? { textAlign: align[c] as "left" | "right" | "center" } : undefined;
                return (
                  <th key={c} style={style} aria-sort={ariaSort} className={numeric[c] ? "num" : undefined}>
                    {sortable ? (
                      <button type="button" className="sort-btn" onClick={() => toggle(c)}>
                        <span>{h}</span>
                        <span className={`sort-ind${active ? " on" : ""}`} aria-hidden>
                          {active ? (sort!.dir === 1 ? "▲" : "▼") : "↕"}
                        </span>
                      </button>
                    ) : (
                      h
                    )}
                  </th>
                );
              })}
            </tr>
          </thead>
          <tbody>
            {order.map((i) => (
              <tr key={i}>
                {rows[i].map((cell, c) => (
                  <td
                    key={c}
                    style={align[c] ? { textAlign: align[c] as "left" | "right" | "center" } : undefined}
                    className={numeric[c] ? "num" : undefined}
                  >
                    {cell}
                  </td>
                ))}
              </tr>
            ))}
            {order.length === 0 && (
              <tr>
                <td colSpan={head.length} className="empty">
                  Nenhuma linha contém “{query}”.
                </td>
              </tr>
            )}
          </tbody>
        </table>
      </div>
    </div>
  );
}
