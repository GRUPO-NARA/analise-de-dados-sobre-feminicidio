import Link from "next/link";
import { README_FILE, bulletsIn, docLinksIn, getKeyNumbers, getReadme } from "@/lib/content";
import Markdown, { InlineMarkdown } from "@/components/Markdown";
import KeyNumbers from "@/components/KeyNumbers";

export default function Home() {
  const readme = getReadme();
  const key = getKeyNumbers();

  return (
    <div className="home">
      <section className="hero">
        <p className="eyebrow">README.md</p>
        <h1>Análise dos Casos de Feminicídio</h1>
        <div className="hero-intro">
          <Markdown source={readme.intro} file={README_FILE} />
        </div>
      </section>

      {readme.sections.map((s) => {
        const links = docLinksIn(s.body);
        const bullets = bulletsIn(s.body);
        const date = /\(([^)]+)\)\s*$/.exec(s.heading)?.[1];
        const heading = date ? s.heading.replace(/\s*\([^)]+\)\s*$/, "") : s.heading;

        if (bullets) {
          return (
            <section key={s.id} className="home-section">
              <h2 id={s.id}>
                {heading} {date && <span className="badge">{date}</span>}
              </h2>
              <ol className="findings">
                {bullets.map((b, i) => (
                  <li key={i}>
                    <span className="finding-n" aria-hidden>
                      {i + 1}
                    </span>
                    <p>
                      <InlineMarkdown source={b} file={README_FILE} />
                    </p>
                  </li>
                ))}
              </ol>
              {key && key.numbers.length > 0 && (
                <div className="keynums-wrap">
                  <h3>Números-chave</h3>
                  <p className="muted">
                    Clique num número para ver de onde ele vem. Tirado de{" "}
                    <Link href={key.href}>{key.title}</Link>.
                  </p>
                  <KeyNumbers numbers={key.numbers} sources={key.sources} />
                </div>
              )}
            </section>
          );
        }

        if (links.length >= 2) {
          return (
            <section key={s.id} className="home-section">
              <h2 id={s.id}>{heading}</h2>
              <ul className="doc-cards">
                {links.map((l) => (
                  <li key={l.slug}>
                    <Link href={`/docs/${l.slug}`} className="doc-card">
                      <span className="doc-card-title">{l.title}</span>
                      <span className="doc-card-desc">{l.desc}</span>
                      <span className="doc-card-file">{l.label}</span>
                    </Link>
                  </li>
                ))}
              </ul>
            </section>
          );
        }

        return (
          <section key={s.id} className="home-section prose">
            <h2 id={s.id}>{heading}</h2>
            <Markdown source={s.body} file={README_FILE} />
          </section>
        );
      })}
    </div>
  );
}
