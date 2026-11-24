import fs from "node:fs";
import path from "node:path";
import GithubSlugger from "github-slugger";

/** Raiz do repositório: o site fica em `site/`, os .md ficam um nível acima. */
export const REPO_ROOT = path.resolve(process.cwd(), "..");
export const README_FILE = "README.md";

export type DocMeta = { slug: string; file: string; nav: string };

/** Documentos exibidos no site, na ordem do menu. `file` é relativo à raiz do repositório. */
export const DOCS: DocMeta[] = [
  { slug: "documentacao", file: "docs/documentacao.md", nav: "Documentação completa" },
  { slug: "fontes", file: "docs/fontes.md", nav: "Fontes" },
  { slug: "analise-discrepancias", file: "docs/analise-discrepancias.md", nav: "Discrepâncias entre bases" },
  {
    slug: "feminicidio-definicao-e-determinantes",
    file: "docs/feminicidio-definicao-e-determinantes.md",
    nav: "Definição e determinantes",
  },
  { slug: "reproduzir", file: "scripts/verificacao/README.md", nav: "Reproduzir as análises" },
];

export function getDoc(slug: string): DocMeta | undefined {
  return DOCS.find((d) => d.slug === slug);
}

export function readRepoFile(file: string): string {
  return fs
    .readFileSync(path.join(REPO_ROOT, file), "utf8")
    .replace(/^﻿/, "")
    .replace(/\r\n?/g, "\n");
}

/** Remove a marcação inline mais comum (links, negrito, itálico, código). */
export function stripInline(s: string): string {
  return s
    .replace(/!\[([^\]]*)\]\([^)]*\)/g, "$1")
    .replace(/\[([^\]]*)\]\([^)]*\)/g, "$1")
    .replace(/`([^`]*)`/g, "$1")
    .replace(/\*\*([^*]+)\*\*/g, "$1")
    .replace(/(^|[^\w*])\*([^*\n]+)\*/g, "$1$2")
    .replace(/__([^_]+)__/g, "$1")
    .trim();
}

export type Heading = { depth: number; text: string; id: string; line: number };

/** Títulos do markdown com os mesmos ids que o rehype-slug gera (estilo GitHub). */
export function extractHeadings(md: string): Heading[] {
  const slugger = new GithubSlugger();
  const out: Heading[] = [];
  let fence = false;
  md.split("\n").forEach((line, i) => {
    if (/^\s*(```|~~~)/.test(line)) {
      fence = !fence;
      return;
    }
    if (fence) return;
    const m = /^(#{1,6})\s+(.+?)\s*#*\s*$/.exec(line);
    if (!m) return;
    const text = stripInline(m[2]);
    out.push({ depth: m[1].length, text, id: slugger.slug(text), line: i });
  });
  return out;
}

export function getTitle(md: string, fallback = ""): string {
  return extractHeadings(md).find((h) => h.depth === 1)?.text ?? fallback;
}

export function splitCells(line: string): string[] {
  return line
    .trim()
    .replace(/^\|/, "")
    .replace(/\|$/, "")
    .split("|")
    .map((c) => c.trim());
}

/**
 * Converte um link relativo do markdown (ex.: `../scripts/verificacao/README.md#x`)
 * na rota do site. Arquivos que não viram página retornam href vazio.
 */
export function resolveHref(href: string, fromFile: string): { href: string; internal: boolean } {
  if (!href || /^[a-z][a-z0-9+.-]*:/i.test(href) || href.startsWith("#")) return { href, internal: false };
  const [p, hash] = href.split("#");
  const suffix = hash ? `#${hash}` : "";
  const target = path.posix.normalize(path.posix.join(path.posix.dirname(fromFile), p));
  if (target === README_FILE) return { href: `/${suffix}`, internal: true };
  const doc = DOCS.find((d) => d.file === target);
  if (doc) return { href: `/docs/${doc.slug}${suffix}`, internal: true };
  return { href: "", internal: false };
}

// ---------------------------------------------------------------------------
// README (página inicial)
// ---------------------------------------------------------------------------

export type ReadmeSection = { heading: string; id: string; body: string };

export function getReadme() {
  const md = readRepoFile(README_FILE);
  const lines = md.split("\n");
  const headings = extractHeadings(md);
  const h1 = headings.find((h) => h.depth === 1);
  const h2s = headings.filter((h) => h.depth === 2);
  const introStart = h1 ? h1.line + 1 : 0;
  const intro = lines.slice(introStart, h2s[0]?.line ?? lines.length).join("\n").trim();
  const sections: ReadmeSection[] = h2s.map((h, i) => ({
    heading: h.text,
    id: h.id,
    body: lines
      .slice(h.line + 1, h2s[i + 1]?.line ?? lines.length)
      .join("\n")
      .trim(),
  }));
  return { title: h1?.text ?? "README", intro, sections };
}

export type DocLink = { slug: string; label: string; title: string; desc: string };

/** Links para outros .md dentro de uma seção do README (linhas de tabela ou "**[x](y)**: descrição"). */
export function docLinksIn(body: string): DocLink[] {
  const out: DocLink[] = [];
  for (const line of body.split("\n")) {
    const m = /\[([^\]]+)\]\(([^)#]+\.md)(#[^)]*)?\)/.exec(line);
    if (!m) continue;
    const r = resolveHref(m[2], README_FILE);
    const doc = DOCS.find((d) => r.href === `/docs/${d.slug}`);
    if (!doc || out.some((o) => o.slug === doc.slug)) continue;
    let desc: string;
    if (line.trim().startsWith("|")) {
      desc = stripInline(splitCells(line)[1] ?? "");
    } else {
      desc = stripInline(line.slice(line.indexOf(m[0]) + m[0].length).replace(/^\*{0,2}\s*:?\s*/, ""));
    }
    out.push({
      slug: doc.slug,
      label: doc.file,
      title: getTitle(readRepoFile(doc.file), doc.nav),
      desc,
    });
  }
  return out;
}

export function bulletsIn(body: string): string[] | null {
  const lines = body.split("\n").filter((l) => l.trim());
  const bullets = lines.filter((l) => /^\s*[-*]\s+/.test(l));
  if (bullets.length < 2 || bullets.length < lines.length * 0.6) return null;
  return bullets.map((l) => l.replace(/^\s*[-*]\s+/, ""));
}

// ---------------------------------------------------------------------------
// Números-chave (docs/documentacao.md, seção 3)
// ---------------------------------------------------------------------------

export type KeyNumber = { value: string; what: string; sources: string[]; sourceText: string; where: string };
export type SourceInfo = { code: string; name: string; href: string };

export function getKeyNumbers() {
  const doc = DOCS[0];
  const md = readRepoFile(doc.file);
  const lines = md.split("\n");
  const headings = extractHeadings(md);
  const sec = headings.find((h) => h.depth === 2 && /rastreabilidade/i.test(h.text));
  if (!sec) return null;
  const next = headings.find((h) => h.depth <= 2 && h.line > sec.line);
  const rows = lines
    .slice(sec.line + 1, next?.line ?? lines.length)
    .filter((l) => l.trim().startsWith("|"))
    .map(splitCells)
    .slice(2);
  const numbers: KeyNumber[] = rows.map(([value = "", what = "", source = "", where = ""]) => ({
    value,
    what: stripInline(what),
    sources: Array.from(new Set(source.match(/F\d+/g) ?? [])),
    sourceText: stripInline(source),
    where: where === "—" ? "" : stripInline(where),
  }));
  const sources: SourceInfo[] = headings
    .filter((h) => /^F\d+\.\s/.test(h.text))
    .map((h) => ({
      code: h.text.split(".")[0],
      name: h.text
        .replace(/^F\d+\.\s*/, "")
        .split(/:|\s\(/)[0]
        .trim(),
      href: `/docs/${doc.slug}#${h.id}`,
    }));
  return { title: sec.text, href: `/docs/${doc.slug}#${sec.id}`, numbers, sources };
}

// ---------------------------------------------------------------------------
// Índice de busca
// ---------------------------------------------------------------------------

export type SearchEntry = { docTitle: string; heading: string; href: string; text: string };

function plain(lines: string[]): string {
  let fence = false;
  const kept: string[] = [];
  for (const l of lines) {
    if (/^\s*(```|~~~)/.test(l)) {
      fence = !fence;
      continue;
    }
    if (/^\s*\|?\s*:?-{3,}/.test(l) || /^\s*-{3,}\s*$/.test(l)) continue;
    kept.push(
      stripInline(
        l
          .replace(/^\s*[-*]\s+/, "")
          .replace(/^\s*\d+\.\s+/, "")
          .replace(/^>\s?/, "")
          .replace(/\s*\|\s*/g, " · ")
          .replace(/^ · | · $/g, ""),
      ),
    );
  }
  return kept.join(" ").replace(/\s+/g, " ").trim();
}

export function buildSearchIndex(): SearchEntry[] {
  const sources = [
    { file: README_FILE, base: "/" },
    ...DOCS.map((d) => ({ file: d.file, base: `/docs/${d.slug}` })),
  ];
  const out: SearchEntry[] = [];
  for (const { file, base } of sources) {
    const md = readRepoFile(file);
    const lines = md.split("\n");
    const headings = extractHeadings(md).filter((h) => h.depth <= 4);
    const docTitle = headings.find((h) => h.depth === 1)?.text ?? file;
    headings.forEach((h, i) => {
      const text = plain(lines.slice(h.line + 1, headings[i + 1]?.line ?? lines.length));
      out.push({ docTitle, heading: h.text, href: h.depth === 1 ? base : `${base}#${h.id}`, text });
    });
  }
  return out;
}
