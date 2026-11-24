# Site do projeto (Next.js)

Frontend que mostra o `README.md` e os documentos de `docs/` e `scripts/verificacao/README.md`. O texto é lido direto dos arquivos `.md` do repositório, então basta editar o markdown.

```powershell
cd site
npm install
npm run dev      # http://localhost:3000
npm run build    # gera as páginas estáticas
```

- Página inicial: seções do README (cartões dos documentos, principais achados) e os números-chave da seção 3 de `docs/documentacao.md`, filtráveis por fonte.
- Documentos: sumário lateral, tabelas com ordenação e filtro, botão de copiar nos blocos de código.
- Busca (Ctrl K ou `/`) em todos os documentos, sem diferenciar acentos.

Para incluir outro documento, adicione-o à lista `DOCS` em `src/lib/content.ts`.
