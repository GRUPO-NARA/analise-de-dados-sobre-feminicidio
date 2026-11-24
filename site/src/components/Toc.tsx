"use client";

import { useEffect, useState } from "react";

export type TocItem = { id: string; text: string; depth: number };

export default function Toc({ items }: { items: TocItem[] }) {
  const [current, setCurrent] = useState<string | null>(null);

  useEffect(() => {
    const els = items.map((i) => document.getElementById(i.id)).filter((e): e is HTMLElement => !!e);
    if (!els.length) return;
    const onScroll = () => {
      let id = els[0].id;
      for (const el of els) {
        if (el.getBoundingClientRect().top < 120) id = el.id;
        else break;
      }
      setCurrent(id);
    };
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
    return () => window.removeEventListener("scroll", onScroll);
  }, [items]);

  if (!items.length) return null;
  return (
    <nav className="toc" aria-label="Nesta página">
      <p className="toc-title">Nesta página</p>
      <ul>
        {items.map((i) => (
          <li key={i.id} className={`d${i.depth}${current === i.id ? " current" : ""}`}>
            <a href={`#${i.id}`} aria-current={current === i.id ? "location" : undefined}>
              {i.text}
            </a>
          </li>
        ))}
      </ul>
    </nav>
  );
}
