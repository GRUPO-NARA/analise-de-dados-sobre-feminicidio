import type { Metadata } from "next";
import Link from "next/link";
import "./globals.css";
import { DOCS, buildSearchIndex, getReadme, getTitle, readRepoFile } from "@/lib/content";
import Search from "@/components/Search";
import SideNav, { type NavItem } from "@/components/SideNav";

const readme = getReadme();

export const metadata: Metadata = {
  title: { default: readme.title, template: `%s · ${readme.title}` },
  description: readme.intro.split("\n")[0],
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  const nav: NavItem[] = [
    { href: "/", label: "Início", hint: "README.md" },
    ...DOCS.map((d) => ({ href: `/docs/${d.slug}`, label: d.nav, hint: getTitle(readRepoFile(d.file)) })),
  ];
  return (
    <html lang="pt-BR">
      <body>
        <a className="skip" href="#conteudo">
          Pular para o conteúdo
        </a>
        <header className="topbar">
          <Link href="/" className="brand">
            Análise dos Casos de Feminicídio
          </Link>
          <Search index={buildSearchIndex()} />
        </header>
        <div className="shell">
          <aside className="sidebar">
            <SideNav items={nav} />
            <p className="sidebar-note">
              Conteúdo lido dos arquivos <code>.md</code> do repositório.
            </p>
          </aside>
          <main id="conteudo">{children}</main>
        </div>
      </body>
    </html>
  );
}
