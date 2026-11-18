# projeto-feminicidio

Análise de dados sobre feminicídio no Brasil e no Maranhão. O projeto reúne as bases oficiais, compara os números entre elas e cruza os casos com indicadores sociais e com a rede de proteção dos municípios.

## Comece por aqui

**[Documentação completa](docs/documentacao.md)**: fontes, de onde vem cada número, operações feitas e interpretação dos resultados.

| Documento | Conteúdo |
|---|---|
| [docs/fontes.md](docs/fontes.md) | Lista das fontes e portais usados |
| [docs/analise-discrepancias.md](docs/analise-discrepancias.md) | Comparação entre Sinesp, Anuário FBSP, Retrato FBSP, painel do MPMA e SIM |
| [docs/feminicidio-definicao-e-determinantes.md](docs/feminicidio-definicao-e-determinantes.md) | Definição legal, estudos e análise socioeconômica detalhada |
| [scripts/verificacao/README.md](scripts/verificacao/README.md) | Como baixar os dados e reproduzir as análises |

## Principais achados (18/11/2026)

- As bases oficiais não batem exatamente: o total de feminicídios de 2024 tem 4 versões (1.400 a 1.504).
- Cidades pequenas e municípios com menor escolaridade feminina têm taxas de feminicídio maiores.
- Nos lugares mais pobres, uma parte menor das mortes de mulheres é registrada como feminicídio. Por isso, o número de feminicídios subestima o problema onde ele é maior.
- A existência de delegacia da mulher, casa-abrigo ou centro de referência (MUNIC 2023) não se associou a menos feminicídios. A análise é de um único momento e não avalia se os serviços funcionam.

## Reproduzir

```bash
python -m pip install -r scripts/verificacao/requirements.txt
python scripts/verificacao/baixar_dados.py dados/brutos
```

Os passos seguintes estão em [scripts/verificacao/README.md](scripts/verificacao/README.md). A pasta `dados/` não vai para o git, porque as bases são grandes.
