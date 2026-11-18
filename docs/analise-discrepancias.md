# Análise de discrepâncias entre as fontes

Verificação feita em 18/11/2026 com os dados disponíveis nas fontes listadas em [fontes.md](fontes.md). O objetivo foi conferir se os números de feminicídio (e indicadores relacionados) batem entre as bases. Os scripts que reproduzem a comparação estão em [scripts/verificacao](../scripts/verificacao/README.md).

## Resumo

- **Nenhuma fonte bate exatamente com outra em todos os anos.** As diferenças entre Sinesp, Anuário e Retrato são em geral pequenas (1 a 3 vítimas por UF/ano), mas há casos grandes: **Pará 2025** (Sinesp 79 × Anuário 65 × Retrato 63), **Mato Grosso do Sul 2025** (32 × 39 × 39) e **São Paulo 2021** (Sinesp 147 × Retrato 136).
- **O total Brasil de 2024 aparece com quatro valores**: 1.492 (Anuário 2025 e Retrato), 1.501 (Sinesp), 1.504 (Anuário 2026) e 1.400 (painel do MPMA, com dados só até 30/09/2024).
- **Maranhão é o estado mais consistente**: as quatro fontes concordam de 2022 a 2025 (69, 50, 69, 51). A única divergência fica em 2021: Sinesp 59, Retrato 58, MPMA 57.
- **O painel do MPMA tem os problemas mais sérios**: um ano parcial apresentado como ano cheio, a aba de tentativas parada em abril de 2025, uma variação percentual que compara um ano incompleto com um completo e rótulos de taxa contraditórios.
- **Boa parte das diferenças vem de revisões.** O Anuário de cada ano revisa o número do ano anterior: 2024 passou de 1.492 para 1.504. O Sinesp também é atualizado continuamente. Por isso, para citar um número, é preciso registrar a fonte, a edição e a data de extração.

## 1. Fontes verificadas

| Fonte | O que foi obtido | Cobertura |
|---|---|---|
| **Sinesp VDE (MJSP)** | 12 planilhas `bancovde-AAAA.xlsx` baixadas em 18/11/2026, agregadas por UF, ano e mês | 2015–2025 completos; 2026 até outubro |
| **Anuário Brasileiro de Segurança Pública (FBSP)** | Tabelas `.xlsx` da 19ª edição (2025) e da 20ª edição (2026) | Feminicídios, homicídios de mulheres, tentativas e MPU por UF, 2023–2025 |
| **Retrato dos Feminicídios no Brasil (FBSP, mar/2026)** | Nota técnica em PDF (Quadros 1 e 2, Gráfico 1) | Brasil 2015–2025; UFs 2021–2025 |
| **Painel BI do MPMA** (é o mesmo relatório do link do Looker Studio em `fontes.md`) | Leitura das 3 abas do painel | Maranhão 2021–2026 (até 12/06/2026); tentativas jan–abr/2025; Brasil 2020–2024 |
| **SIM/DataSUS** | TabNet: óbitos por agressão (X85–Y09), sexo feminino, por local de ocorrência | 2015–2025 (2025 preliminar) |
| **Ligue 180** | Não foi possível comparar: a página não expõe números e o painel não registra feminicídios, só denúncias | — |

> **Observação:** o SIM não identifica feminicídio. Ele só pode ser comparado com **homicídios de mulheres** (seção 4).

## 2. Feminicídios – Brasil

| Ano | Sinesp (atual) | Anuário 2026 | Anuário 2025 | Retrato (mar/2026) | MPMA "Dados Gerais" |
|---|---|---|---|---|---|
| 2015 | 542 ⚠️ | — | — | 449 | — |
| 2016 | 809 ⚠️ | 929 | — | 929 | — |
| 2017 | 1.048 | 1.075 | — | 1.075 | — |
| 2018 | 1.176 | 1.229 | — | 1.229 | — |
| 2019 | 1.331 | 1.330 | — | 1.330 | — |
| 2020 | 1.346 | 1.354 | — | 1.354 | 1.354 |
| 2021 | 1.366 | 1.347 | — | 1.347 | 1.347 |
| 2022 | 1.456 | 1.455 | — | 1.455 | 1.455 |
| 2023 | 1.478 | 1.475 | 1.475 | 1.475 | **1.467** |
| 2024 | 1.501 | **1.504** | **1.492** | **1.492** | **1.400** ⚠️ |
| 2025 | 1.578 | 1.571 | — | 1.568 | — |

⚠️ **Sinesp 2015–2016:** a cobertura era incompleta. Em 2015 só 15 UFs informaram feminicídio, e em 2016, 20. A série do Sinesp antes de 2019 não é comparável com a do FBSP, que complementa os dados com informações das secretarias estaduais.

⚠️ **MPMA 2024 = 1.400:** o próprio painel informa que os dados de 2023 e 2024 vêm do MJSP "com atualização até 30/09/2024". O valor de 2024 cobre **só 9 meses**, mas aparece no gráfico como se fosse o ano inteiro, ao lado de uma taxa de 1,3/100 mil que sugere queda. O 1.467 de 2023 também está desatualizado: o Sinesp hoje mostra 1.478 e o FBSP, 1.475.

**Por que o Anuário 2025 e o Anuário 2026 diferem para 2024 (1.492 → 1.504):** a edição de 2026 revisou os números de 2024 (nota 3 da Tabela 21). Revisões por UF: MG 163→169, ES 39→41, PA 50→52, RO 13→15, PE 77→78, RS 72→73, BA 111→110, DF 23→22. O **Retrato**, publicado antes da edição de 2026, ainda usa 1.492.

## 3. Maranhão

### Feminicídios

| Ano | Sinesp | Anuário (FBSP) | Retrato | Painel MPMA |
|---|---|---|---|---|
| 2015 | 26 ⚠️ | — | — | — |
| 2016 | 34 ⚠️ | — | — | — |
| 2017 | 52 | — | — | — |
| 2018 | 46 | — | — | — |
| 2019 | 51 | — | — | — |
| 2020 | 65 | — | — | — |
| **2021** | **59** | — | **58** | **57** |
| 2022 | 69 | — | 69 | 69 |
| 2023 | 50 | 50 | 50 | 50 |
| 2024 | 69 | 69 | 69 | 69 |
| 2025 | 51 | 51 | 51 | 51 |
| 2026 (jan–jun) | 16 | — | — | 18 (até 12/06) |
| 2026 (jan–out) | 30 | — | — | — |

- **2021:** três números diferentes. O Retrato diz que o dado do MA vem do próprio Sinesp (nota 3 do Quadro 1). Portanto, o Sinesp foi revisado depois que o Retrato foi feito (de 58 para 59). O MPMA usa fonte própria (Departamento de Feminicídio da PCMA, sistema SIGMA e notícias da mídia).
- **2026:** o MPMA conta **18 até 12/06** e o Sinesp **16 até 30/06**. O MPMA tem mais casos mesmo cobrindo um período menor. A explicação provável é o uso de notícias da mídia, que pegam casos ainda não classificados como feminicídio no registro policial.

### Tentativas de feminicídio

| Período | Sinesp | Anuário 2025 | Anuário 2026 | Painel MPMA |
|---|---|---|---|---|
| 2024 | 107 | 107 | **109** | — |
| 2025 | 151 | — | **149** | — |
| jan–abr/2025 | 37 | — | — | **39** |

A aba de tentativas do MPMA está **parada em 30/04/2025** e indica como fonte o "Ministério da Justiça". Mesmo assim, ela tem 2 vítimas a mais que o Sinesp atual no mesmo período. O texto da própria aba diz que a fonte é a Polícia Civil, o SIGMA e a mídia, ou seja, o rodapé e a descrição se contradizem.

### Homicídios de mulheres (inclui feminicídios)

| Ano | Anuário | SIM/DataSUS (óbitos por agressão) | Sinesp (homicídio doloso fem. + feminicídio) |
|---|---|---|---|
| 2023 | 135 | 135 | 134 |
| 2024 | 156 | 154 | 155 |
| 2025 | 132 | 128* | 135 |

\* O SIM de 2025 é preliminar. Para o Maranhão, as três fontes ficam bem próximas.

## 4. Homicídios de mulheres – Brasil (polícia × saúde)

| Ano | Anuário (polícia) | SIM (saúde) | Diferença |
|---|---|---|---|
| 2016 | 4.245 | 4.635 | SIM +390 |
| 2017 | 4.556 | 4.928 | SIM +372 |
| 2018 | 4.340 | 4.512 | SIM +172 |
| 2019 | 3.966 | 3.728 | SIM −238 |
| 2020 | 3.999 | 3.822 | SIM −177 |
| 2021 | 3.869 | 3.844 | SIM −25 |
| 2022 | 3.934 | 3.788 | SIM −146 |
| 2023 | 3.937 | 3.887 | SIM −50 |
| 2024 | 3.728 | 3.622 | SIM −106 |
| 2025 | 3.539 | 3.293* | (preliminar) |

As duas bases medem coisas diferentes. O SIM registra a causa básica do óbito na declaração de óbito. A polícia registra a tipificação no boletim de ocorrência. Diferenças de algumas centenas por ano são esperadas. Mesmo assim, a inversão a partir de 2019 (a polícia passa a registrar **mais** que a saúde) merece ser citada no projeto. Uma hipótese é o aumento de óbitos com intenção indeterminada (Y10–Y34) no SIM, que não entram em X85–Y09.

## 5. Divergências por UF (feminicídios, 2021–2025)

Comparação entre Sinesp (atual), Anuário 2025, Anuário 2026 e Retrato. Há **41 combinações de UF e ano** em que pelo menos duas fontes discordam. As mais relevantes:

| UF | Ano | Sinesp | Anuário 2025 | Anuário 2026 | Retrato |
|---|---|---|---|---|---|
| **PA** | **2025** | **79** | — | **65** | **63** |
| **MS** | **2025** | **32** | — | **39** | **39** |
| **SP** | **2021** | **147** | — | — | **136** |
| MG | 2024 | 169 | 163 | 169 | 163 |
| MS | 2021 | 37 | — | — | 33 |
| ES | 2024 | 41 | 39 | 41 | 39 |
| PA | 2024 | 52 | 50 | 52 | 50 |
| RO | 2024 | 15 | 13 | 15 | 13 |
| DF | 2022 | 20 | — | — | 22 |
| RN | 2022 | 18 | — | — | 16 |
| RN | 2025 | 19 | — | 19 | 21 |
| SE | 2025 | 17 | — | 15 | 15 |
| PE | 2024 | 76 | 77 | 78 | 77 |

O padrão geral:
- Em 2024, o Anuário 2026 converge para o Sinesp, enquanto o Anuário 2025 e o Retrato ficaram com os valores antigos.
- Em 2025, o Sinesp já diverge do Anuário 2026 em vários estados (PA, MS, SE, GO, ES). O FBSP usa dados das secretarias estaduais em alguns estados (notas 2 e 3 do Quadro 1 do Retrato), e o Sinesp continua recebendo atualizações.

## 6. Inconsistências internas e problemas de método

1. **A "variação" do FBSP é calculada sobre a taxa, não sobre o número absoluto.** O Retrato diz "1.568 vítimas, crescimento de 4,7%", mas em números absolutos, 1.568 sobre 1.492 é +5,1%. O "+14,5% em 2021–2025" também é variação de taxa; o absoluto é +16,4%. Na Tabela 21 do Anuário 2026, a variação é de +4,02% na taxa contra +4,45% no absoluto. O texto apresenta essas variações como crescimento "nos registros", o que confunde o leitor.
2. **O Anuário 2026 tem dois totais de tentativas de feminicídio em 2025:** 4.191 no Painel 06 e 4.189 na Tabela 23.
3. **Medida Protetiva de Urgência (MPU): os números não são comparáveis.** O Retrato fala em "148 vítimas com MPU (13,1%)", mas isso é uma soma de 16 UFs, com anos-base diferentes (2021 a 2025) e fontes heterogêneas. Para MG, por exemplo, ele soma 2021–2023; para SP, só a capital. O Anuário traz 67 em 2024 e 70 em 2025, e o próprio número de 2024 mudou de 52 (edição 2025) para 67 (edição 2026). Nenhum desses números é um total nacional real, porque várias UFs não informam.
4. **Painel MPMA:**
   - O ∆% de 2026 (−64,7%) compara 5,5 meses de 2026 com o ano inteiro de 2025.
   - A aba "Dados Gerais – Brasil" diz no texto "taxas por 100 mil **habitantes**", mas o gráfico diz "por 100 mil **mulheres**".
   - A série de tentativas no Brasil (1.940, 2.181, 2.612, 2.797 em 2020–2023) é atribuída ao FBSP, mas não bate com o Sinesp (2.209, 2.262, 2.887, 3.039) nem com o Anuário 2025 (3.238 em 2023). As taxas do painel (2,6 a 3,4 por 100 mil) também **não correspondem** aos números absolutos que ele mostra: 1.940 tentativas dariam cerca de 1,8 por 100 mil mulheres.
   - Os gráficos de instrumento, faixa etária e vínculo têm categorias vazias ou com "-" (9, 17 e 7 registros, respectivamente). Eles cobrem só 2023 em diante (188 vítimas), mas isso aparece apenas em nota de rodapé.
   - Os nomes de municípios não seguem um padrão ("Caxias-MA", "Grajaú-MA", "Itapecuru-Mirim" × "Itapecuru Mirim"), o que dificulta cruzar com o código do IBGE.
5. **Sinesp:** a coluna `feminino` de "Homicídio doloso" **parece não incluir** os feminicídios. Somando os dois (3.814 em 2024), chega-se perto do total de homicídios de mulheres do Anuário (3.728). Somar os dois é necessário para comparar com o FBSP e o SIM. Isso é uma inferência a partir dos números; vale confirmar nas notas metodológicas.
6. **Sinesp, tentativas no Maranhão:** zero de 2015 a 2020, e a partir de 2021, 33, 45, 57, 107 e 151. O zero quase certamente significa que o dado não foi informado, não que não houve casos. Usar esses anos como zero distorce a série.

## 7. Recomendações para o projeto

1. **Definir uma fonte de referência por indicador.** Sugestão: Anuário FBSP (edição mais recente) para séries nacionais e comparações entre UFs; Sinesp para recortes mensais e municipais; Painel MPMA só como complemento para o Maranhão, com as ressalvas acima.
2. **Registrar a edição e a data de extração** de cada número usado. Os valores mudam entre edições.
3. **Não usar o valor de 2024 do painel MPMA (1.400)** nem as tentativas do MPMA como séries completas.
4. **Usar dados do Sinesp só a partir de 2019 em séries nacionais**, que é quando as 27 UFs passam a informar.
5. **Ao citar variações, deixar claro se são de taxa ou de número absoluto.**
6. **SIM** serve como referência de mortes violentas de mulheres, não de feminicídios.

## Limitações desta verificação

- A **Ligue 180** não entrou na comparação porque não traz contagem de feminicídios.
- Os números do painel MPMA foram lidos na tela, sem acesso à base de dados por trás dele.
- O SIM de 2025 e o Sinesp de 2026 são preliminares e ainda vão mudar.
- Para 2015–2022, o Anuário não foi conferido UF a UF; só foram usados os totais nacionais do Painel 06 e do Retrato.
