"use client";

import { useEffect, useMemo, useRef, useState } from "react";
import { useRouter } from "next/navigation";
import type { SearchEntry } from "@/lib/content";
import { normalize } from "@/lib/text";

type Hit = { entry: SearchEntry; score: number; snippet: string };

function snippet(text: string, normText: string, term: string): string {
  const at = normText.indexOf(term);
  if (at < 0) return text.slice(0, 140) + (text.length > 140 ? "…" : "");
  const start = Math.max(0, at - 50);
  const end = Math.min(text.length, at + term.length + 90);
  return (start > 0 ? "…" : "") + text.slice(start, end) + (end < text.length ? "…" : "");
}

function Highlight({ text, terms }: { text: string; terms: string[] }) {
  const norm = normalize(text);
  const marks: [number, number][] = [];
  for (const t of terms) {
    let i = norm.indexOf(t);
    while (t && i >= 0) {
      marks.push([i, i + t.length]);
      i = norm.indexOf(t, i + t.length);
    }
  }
  marks.sort((a, b) => a[0] - b[0]);
  const out: React.ReactNode[] = [];
  let pos = 0;
  marks.forEach(([s, e], k) => {
    if (s < pos) return;
    out.push(text.slice(pos, s), <mark key={k}>{text.slice(s, e)}</mark>);
    pos = e;
  });
  out.push(text.slice(pos));
  return <>{out}</>;
}

export default function Search({ index }: { index: SearchEntry[] }) {
  const router = useRouter();
  const inputRef = useRef<HTMLInputElement>(null);
  const [q, setQ] = useState("");
  const [open, setOpen] = useState(false);
  const [active, setActive] = useState(0);

  const prepared = useMemo(
    () => index.map((e) => ({ e, nh: normalize(e.heading), nt: normalize(e.text) })),
    [index],
  );

  const terms = useMemo(() => normalize(q).split(/\s+/).filter((t) => t.length > 1), [q]);

  const hits: Hit[] = useMemo(() => {
    if (!terms.length) return [];
    const out: Hit[] = [];
    for (const { e, nh, nt } of prepared) {
      let score = 0;
      let ok = true;
      for (const t of terms) {
        const inH = nh.includes(t);
        const inT = nt.includes(t);
        if (!inH && !inT) {
          ok = false;
          break;
        }
        score += (inH ? 5 : 0) + (inT ? 1 : 0);
      }
      if (ok) out.push({ entry: e, score, snippet: snippet(e.text, nt, terms[0]) });
    }
    return out.sort((a, b) => b.score - a.score).slice(0, 12);
  }, [prepared, terms]);

  useEffect(() => setActive(0), [q]);

  useEffect(() => {
    function onKey(ev: KeyboardEvent) {
      const typing = ev.target instanceof HTMLElement && /^(INPUT|TEXTAREA|SELECT)$/.test(ev.target.tagName);
      if ((ev.key === "k" && (ev.ctrlKey || ev.metaKey)) || (ev.key === "/" && !typing)) {
        ev.preventDefault();
        inputRef.current?.focus();
        inputRef.current?.select();
      }
    }
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, []);

  function go(h: Hit) {
    setOpen(false);
    setQ("");
    inputRef.current?.blur();
    router.push(h.entry.href);
  }

  return (
    <div className="search" onBlur={(e) => !e.currentTarget.contains(e.relatedTarget) && setOpen(false)}>
      <input
        ref={inputRef}
        type="search"
        value={q}
        placeholder="Buscar nos documentos…"
        aria-label="Buscar nos documentos"
        aria-expanded={open && terms.length > 0}
        aria-controls="search-results"
        role="combobox"
        onFocus={() => setOpen(true)}
        onChange={(e) => {
          setQ(e.target.value);
          setOpen(true);
        }}
        onKeyDown={(e) => {
          if (e.key === "ArrowDown") {
            e.preventDefault();
            setActive((a) => Math.min(a + 1, hits.length - 1));
          } else if (e.key === "ArrowUp") {
            e.preventDefault();
            setActive((a) => Math.max(a - 1, 0));
          } else if (e.key === "Enter" && hits[active]) {
            e.preventDefault();
            go(hits[active]);
          } else if (e.key === "Escape") {
            setOpen(false);
            inputRef.current?.blur();
          }
        }}
      />
      <kbd className="search-kbd" aria-hidden>
        Ctrl K
      </kbd>
      {open && terms.length > 0 && (
        <ul id="search-results" className="search-results" role="listbox">
          {hits.length === 0 && <li className="search-empty">Nada encontrado para “{q}”.</li>}
          {hits.map((h, i) => (
            <li key={h.entry.href + i} role="option" aria-selected={i === active}>
              <button
                type="button"
                className={i === active ? "active" : undefined}
                onMouseEnter={() => setActive(i)}
                onClick={() => go(h)}
              >
                <span className="search-doc">{h.entry.docTitle}</span>
                <span className="search-heading">
                  <Highlight text={h.entry.heading} terms={terms} />
                </span>
                {h.snippet && (
                  <span className="search-snippet">
                    <Highlight text={h.snippet} terms={terms} />
                  </span>
                )}
              </button>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
