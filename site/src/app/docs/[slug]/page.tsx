import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { DOCS, extractHeadings, getDoc, getTitle, readRepoFile } from "@/lib/content";
import Markdown from "@/components/Markdown";
import Toc from "@/components/Toc";

export const dynamicParams = false;

export function generateStaticParams() {
  return DOCS.map((d) => ({ slug: d.slug }));
}

type Params = { params: Promise<{ slug: string }> };

export async function generateMetadata({ params }: Params): Promise<Metadata> {
  const doc = getDoc((await params).slug);
  return doc ? { title: getTitle(readRepoFile(doc.file), doc.nav) } : {};
}

export default async function DocPage({ params }: Params) {
  const { slug } = await params;
  const doc = getDoc(slug);
  if (!doc) notFound();

  const md = readRepoFile(doc.file);
  const toc = extractHeadings(md)
    .filter((h) => h.depth === 2 || h.depth === 3)
    .map(({ id, text, depth }) => ({ id, text, depth }));
  const i = DOCS.indexOf(doc);
  const prev = DOCS[i - 1];
  const next = DOCS[i + 1];

  return (
    <div className="doc-layout">
      <article className="prose">
        <p className="eyebrow">{doc.file}</p>
        <Markdown source={md} file={doc.file} />
        <nav className="pager" aria-label="Outros documentos">
          {prev ? (
            <Link href={`/docs/${prev.slug}`}>
              <span>Anterior</span>
              {prev.nav}
            </Link>
          ) : (
            <Link href="/">
              <span>Anterior</span>
              Início
            </Link>
          )}
          {next && (
            <Link href={`/docs/${next.slug}`} className="next">
              <span>Próximo</span>
              {next.nav}
            </Link>
          )}
        </nav>
      </article>
      <aside className="doc-aside">
        <Toc items={toc} />
      </aside>
    </div>
  );
}
