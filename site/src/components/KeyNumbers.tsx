"use client";

import Link from "next/link";
import { Fragment, useMemo, useState } from "react";
import type { KeyNumber, SourceInfo } from "@/lib/content";

/** Só negrito: as células da tabela de números usam **x**. */
function Bold({ text }: { text: string }) {
  return (
    <>
      {text.split("**").map((part, i) => (i % 2 ? <strong key={i}>{part}</strong> : <Fragment key={i}>{part}</Fragment>))}
    </>
  );
}

export default function KeyNumbers({
  numbers,
  sources,
}: {
  numbers: KeyNumber[];
  sources: SourceInfo[];
}) {
  const [filter, setFilter] = useState<string | null>(null);
  const [open, setOpen] = useState<number | null>(null);

  const used = useMemo(() => {
    const codes = new Set(numbers.flatMap((n) => n.sources));
    return sources.filter((s) => codes.has(s.code));
  }, [numbers, sources]);
  const byCode = useMemo(() => Object.fromEntries(sources.map((s) => [s.code, s])), [sources]);
  const shown = numbers.map((n, i) => ({ n, i })).filter(({ n }) => !filter || n.sources.includes(filter));

  return (
    <div className="keynums">
      <div className="chips" role="group" aria-label="Filtrar por fonte">
        <button type="button" className="chip" aria-pressed={filter === null} onClick={() => setFilter(null)}>
          Todas as fontes
        </button>
        {used.map((s) => (
          <button
            key={s.code}
            type="button"
            className="chip"
            aria-pressed={filter === s.code}
            onClick={() => setFilter(filter === s.code ? null : s.code)}
          >
            <b>{s.code}</b> {s.name}
          </button>
        ))}
      </div>
      <ul className="keynum-grid">
        {shown.map(({ n, i }) => (
          <li key={i} className={`keynum${open === i ? " open" : ""}`}>
            <button
              type="button"
              className="keynum-main"
              aria-expanded={open === i}
              onClick={() => setOpen(open === i ? null : i)}
            >
              <span className="keynum-value">
                <Bold text={n.value} />
              </span>
              <span className="keynum-what">{n.what}</span>
            </button>
            {open === i && (
              <div className="keynum-detail">
                <p>
                  <span className="label">Fonte</span> {n.sourceText}
                </p>
                {n.where && (
                  <p>
                    <span className="label">Onde exatamente</span> {n.where}
                  </p>
                )}
                <p className="keynum-links">
                  {n.sources.map((c) =>
                    byCode[c] ? (
                      <Link key={c} href={byCode[c].href}>
                        {c}: {byCode[c].name} →
                      </Link>
                    ) : null,
                  )}
                </p>
              </div>
            )}
          </li>
        ))}
      </ul>
    </div>
  );
}
