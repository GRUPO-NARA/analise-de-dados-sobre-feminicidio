import { Children, isValidElement, type CSSProperties, type ReactElement, type ReactNode } from "react";
import Link from "next/link";
import ReactMarkdown, { type Components } from "react-markdown";
import remarkGfm from "remark-gfm";
import rehypeSlug from "rehype-slug";
import { resolveHref } from "@/lib/content";
import DataTable from "./DataTable";
import CodeBlock from "./CodeBlock";

type El = ReactElement<{ children?: ReactNode; style?: CSSProperties; className?: string }>;

function textOf(n: ReactNode): string {
  if (n == null || typeof n === "boolean") return "";
  if (typeof n === "string" || typeof n === "number") return String(n);
  if (Array.isArray(n)) return n.map(textOf).join("");
  if (isValidElement(n)) return textOf((n.props as { children?: ReactNode }).children);
  return "";
}

function elems(n: ReactNode): El[] {
  return Children.toArray(n).filter(isValidElement) as El[];
}

function components(file: string): Components {
  return {
    a({ href = "", children }) {
      const r = resolveHref(href, file);
      if (r.internal) return <Link href={r.href}>{children}</Link>;
      if (!r.href) return <span className="file-ref" title={href}>{children}</span>;
      const external = /^https?:/i.test(r.href);
      return external ? (
        <a href={r.href} target="_blank" rel="noopener noreferrer">
          {children}
        </a>
      ) : (
        <a href={r.href}>{children}</a>
      );
    },
    // A estrutura da tabela é lida aqui no servidor; o componente cliente só ordena e filtra.
    table({ children }) {
      const parts = elems(children);
      const thead = parts.find((p) => p.type === "thead");
      const tbody = parts.find((p) => p.type === "tbody");
      const headRow = thead ? elems(thead.props.children)[0] : undefined;
      const headCells = headRow ? elems(headRow.props.children) : [];
      const rows = (tbody ? elems(tbody.props.children) : []).map((r) => elems(r.props.children));
      return (
        <DataTable
          head={headCells.map((c) => c.props.children)}
          align={headCells.map((c) => (c.props.style?.textAlign as string | undefined) ?? null)}
          rows={rows.map((r) => r.map((c) => c.props.children))}
          keys={rows.map((r) => r.map((c) => textOf(c.props.children).trim()))}
        />
      );
    },
    pre({ children }) {
      const code = elems(children)[0];
      const lang = /language-([\w-]+)/.exec(code?.props.className ?? "")?.[1] ?? "";
      return (
        <CodeBlock lang={lang} code={textOf(code?.props.children ?? children).replace(/\n$/, "")}>
          {children}
        </CodeBlock>
      );
    },
  };
}

export default function Markdown({ source, file }: { source: string; file: string }) {
  return (
    <ReactMarkdown remarkPlugins={[remarkGfm]} rehypePlugins={[rehypeSlug]} components={components(file)}>
      {source}
    </ReactMarkdown>
  );
}

/** Markdown de uma linha (sem parágrafo em volta), para cartões. */
export function InlineMarkdown({ source, file }: { source: string; file: string }) {
  return (
    <ReactMarkdown
      remarkPlugins={[remarkGfm]}
      components={{ ...components(file), p: ({ children }) => <>{children}</> }}
    >
      {source}
    </ReactMarkdown>
  );
}
