# Documentação do projeto: análise de dados sobre feminicídio

Versão de 18/11/2026. Este documento reúne **tudo o que foi levantado no projeto**. Para cada informação, diz de onde ela veio, o que foi feito com ela e como interpretá-la.

| Para ler | Documento |
|---|---|
| Este resumo completo (fontes, operações, interpretação) | **este arquivo** |
| Lista de fontes do projeto | [fontes.md](fontes.md) |
| Comparação entre as bases (discrepâncias) | [analise-discrepancias.md](analise-discrepancias.md) |
| Definição legal e análise socioeconômica (detalhada) | [feminicidio-definicao-e-determinantes.md](feminicidio-definicao-e-determinantes.md) |
| Como rodar os scripts | [scripts/verificacao/README.md](../scripts/verificacao/README.md) |

---

## Sumário

1. [Perguntas do projeto](#1-perguntas-do-projeto)
2. [Fontes](#2-fontes)
3. [Rastreabilidade: de onde vem cada número](#3-rastreabilidade-de-onde-vem-cada-número)
4. [Operações: o que foi feito com os dados](#4-operações-o-que-foi-feito-com-os-dados)
5. [Interpretação dos resultados](#5-interpretação-dos-resultados)
6. [Limitações](#6-limitações)
7. [Glossário](#7-glossário)

---

## 1. Perguntas do projeto

| # | Pergunta | Onde está a resposta |
|---|---|---|
| 1 | As bases oficiais dão os mesmos números de feminicídio? | Seção 5.1 e [analise-discrepancias.md](analise-discrepancias.md) |
| 2 | O que a lei considera feminicídio, e o que mudou? | Seção 5.2 e [feminicidio-definicao-e-determinantes.md](feminicidio-definicao-e-determinantes.md) §1 |
| 3 | O feminicídio tem relação com local, renda, escolaridade e outros indicadores sociais? | Seção 5.3 |
| 4 | Ter delegacia da mulher, casa-abrigo ou centro de referência faz diferença? | Seção 5.4 |
| 5 | Quem são as vítimas? | Seção 5.5 |

---

## 2. Fontes

### 2.1 Classificação das fontes

| Tipo | O que é | Como foi usado |
|---|---|---|
| **Primária – dado oficial** | Base produzida pelo governo, baixada direto do órgão | Fonte dos números e dos cálculos |
| **Primária – publicação de referência** | Relatório de instituição de pesquisa que consolida dados oficiais (FBSP) | Comparação e números nacionais |
| **Primária – norma** | Texto de lei ou decisão no site oficial (Planalto, STF) | Definição de feminicídio |
| **Secundária** | Notícia, artigo jurídico ou acadêmico | Só contexto, nunca para números do projeto. Sempre sinalizada. |

### 2.2 Fontes de dados (primárias)

#### F1. Sinesp VDE: Base de Dados dos Gestores Estaduais (Ministério da Justiça e Segurança Pública)
- **O que é:** ocorrências que as secretarias estaduais de segurança pública informam ao Sistema Nacional de Informações de Segurança Pública.
- **Como o dado nasce:** boletim de ocorrência da Polícia Civil. A tipificação ("feminicídio") é a do delegado no registro.
- **Página:** https://www.gov.br/mj/pt-br/assuntos/sua-seguranca/seguranca-publica/estatistica/dados-nacionais-1/base-de-dados-e-notas-metodologicas-dos-gestores-estaduais-sinesp-vde-2022-e-2023
- **Arquivos baixados:** `bancovde-2015.xlsx` a `bancovde-2026.xlsx`, em `…/estatistica/download/dnsp-base-de-dados/bancovde-AAAA.xlsx/@@download/file`.
- **Baixado em:** 18/11/2026.
- **Cobertura:** 2015 a out/2026, por UF, município e mês.
- **Campos usados:** `uf`, `municipio`, `evento`, `data_referencia`, `feminino`, `total_vitima`.
- **Eventos usados:** Feminicídio, Tentativa de feminicídio, Homicídio doloso (coluna `feminino`), Tentativa de homicídio.
- **Usado para:** séries nacionais, estaduais, municipais e mensais; comparação com as outras bases; análise socioeconômica.
- **Cuidados:**
  - antes de 2019 nem todas as UFs informavam (15 UFs em 2015);
  - tentativas no Maranhão aparecem zeradas até 2020, o que significa "não informado";
  - a base é revisada continuamente.

#### F2. Anuário Brasileiro de Segurança Pública (Fórum Brasileiro de Segurança Pública – FBSP)
- **O que é:** publicação anual que consolida dados das secretarias estaduais, do Sinesp e de pedidos via LAI.
- **Página:** https://forumseguranca.org.br/publicacoes/anuario-brasileiro-de-seguranca-publica/
- **Arquivos baixados:**
  - 20ª edição (2026, dados de 2025): https://forumseguranca.org.br/wp-content/uploads/2026/07/anuario-2026.xlsx
  - 19ª edição (2025, dados de 2024): https://forumseguranca.org.br/wp-content/uploads/2025/09/anuario-2025.xlsx
- **Tabelas usadas:**

| Edição | Aba | Conteúdo |
|---|---|---|
| 2026 | T21 | Homicídios de mulheres e feminicídios por UF, 2024–2025 |
| 2026 | T22 | Vítimas de feminicídio com medida protetiva ativa |
| 2026 | T23 | Tentativas de feminicídio |
| 2026 | T28 | % de feminicídios entre os homicídios de mulheres, 2015–2025 |
| 2026 | P06 | Painel com a série 2016–2025 e o perfil das vítimas |
| 2025 | T24 | Homicídios de mulheres e feminicídios por UF, 2023–2024 |
| 2025 | T26 | Medida protetiva ativa |
| 2025 | T27 | Tentativas de feminicídio |

- **Cuidados:**
  - cada edição **revisa** o ano anterior (o total de 2024 passou de 1.492 para 1.504);
  - as "variações" percentuais publicadas são calculadas sobre a **taxa**, não sobre o número de casos.

#### F3. Retrato dos Feminicídios no Brasil (FBSP, março/2026)
- **O que é:** nota técnica do FBSP divulgada pela Agência Patrícia Galvão.
- **Página:** https://dossies.agenciapatriciagalvao.org.br/dados-e-fontes/pesquisa/retrato-dos-feminicidios-no-brasil-fbsp-2026/
- **PDF:** https://assets-dossies-ipg-v2.nyc3.digitaloceanspaces.com/sites/3/2026/03/nota-tecnica-di-mulher-FBSP-2026.pdf
- **Partes usadas:**
  - Gráfico 1: série Brasil 2015–2025;
  - Quadro 1: UFs 2021–2025;
  - Quadro 2: medidas protetivas;
  - Quadros 3 e 4: rede de serviços por porte.
- **Cuidado:** foi publicado antes do Anuário 2026 e por isso usa números de 2024 que depois foram revisados.

#### F4. Painel BI – Feminicídios no Estado do Maranhão (Ministério Público do Maranhão – MPMA/CAOJÚRI)
- **Página:** https://www.mpma.mp.br/painel-bi-feminicidios-no-estado-do-maranhao/
- **Painel (Looker Studio):** https://lookerstudio.google.com/s/qJE1yN6Jv8E. É o mesmo relatório do link do Looker Studio em [fontes.md](fontes.md).
- **Como o dado nasce:** Departamento de Feminicídio da Polícia Civil do MA, sistema SIGMA e **notícias da mídia**.
- **Como foi obtido:** os números foram **lidos na tela**, porque o painel não exporta dados. Leitura feita em 18/11/2026.
- **Abas:**
  - Feminicídios MA 2021–2026, atualizada até 12/06/2026;
  - Tentativas 2025, atualizada até 30/04/2025;
  - Dados Gerais Brasil 2020–2024.

#### F5. SIM – Sistema de Informações sobre Mortalidade (Ministério da Saúde / DataSUS)
- **O que é:** registra todos os óbitos a partir da declaração de óbito preenchida pelo médico ou pelo IML.
- **Como o dado nasce:** a causa básica da morte é codificada pela CID-10. "Agressão" corresponde aos códigos X85–Y09.
- **Não identifica feminicídio:** registra a causa da morte, não o motivo.
- **Acesso:** TabNet.
  - Por UF: http://tabnet.datasus.gov.br/cgi/deftohtm.exe?sim/cnv/ext10uf.def
  - Por município: http://tabnet.datasus.gov.br/cgi/deftohtm.exe?sim/cnv/ext10br.def
- **Filtros usados:** sexo = feminino; grupo CID-10 = Agressões. Recortes por ano, UF, município de residência, local de ocorrência (domicílio), raça/cor, escolaridade e faixa etária.
- **Cobertura usada:** 2015–2025 por UF e 2021–2024 por município. O ano de 2025 é **preliminar**.
- **Consultado em:** 18/11/2026.

#### F6. Censo Demográfico 2022 (IBGE), via API SIDRA
- **API:** https://apisidra.ibge.gov.br/ (consulta pública) · Portal: https://sidra.ibge.gov.br/
- **Tabelas usadas (todas por município, ano 2022):**

| Tabela | Variável | Indicador do projeto |
|---|---|---|
| 10089 | 93 – População residente (por sexo e situação) | `pop_fem`, `pop_total`, `pct_rural` |
| 10295 | 13431 / 13534 – Rendimento domiciliar per capita médio / mediano | `renda_pc_media`, `renda_pc_mediana` |
| 10296 | 13604 – Moradores por classe de rendimento per capita | `pct_ate_meio_sm` (até ½ salário mínimo) |
| 10091 | 2513 – Taxa de alfabetização 15+ (mulheres) | `alfabetizacao_fem` |
| 10061 | 2667 – Pessoas 18+ por nível de instrução (mulheres) | `pct_fem_sem_fund` |
| 10295 (Brasil) | 13604 por cor ou raça, mulheres | população feminina por raça (perfil das vítimas) |
| 10061 (Brasil) | 2667 por nível de instrução, mulheres | escolaridade das mulheres 18+ (perfil das vítimas) |

#### F7. PIB dos Municípios (IBGE)
- **Tabela SIDRA 5938**, variável 37 (PIB a preços correntes), ano **2021**.
- Usado para calcular o `pib_pc` (PIB ÷ população do Censo 2022).

#### F8. MUNIC 2023 – Pesquisa de Informações Básicas Municipais (IBGE)
- **Arquivo:** https://ftp.ibge.gov.br/Perfil_Municipios/2023/Base_de_Dados/Base_MUNIC_2023.xlsx
- **Como o dado nasce:** questionário respondido pelas prefeituras.
- **Variáveis usadas:**

| Código | Aba | Significado |
|---|---|---|
| MSEG168 | Segurança Pública | Delegacia especializada no atendimento à mulher (DEAM) |
| MPPM20 | Política para Mulheres | Casa-abrigo ou serviço de acolhimento |
| MPPM24a1 | idem | CEAM / centro de referência / NIAM |
| MPPM24a2 | idem | Serviço especializado em violência sexual |
| MPPM24a3 | idem | Centro integrado de atendimento |
| MPPM24a4 | idem | Unidade móvel |
| MPPM24a5 | idem | Casa de passagem |
| MPPM01 | idem | Órgão executivo de políticas para mulheres |
| MPPM11 | idem | Plano municipal de políticas para mulheres |
| MPPM13 | idem | Conselho municipal de direitos da mulher |

#### F9. Ligue 180 (Ministério das Mulheres): não usado
- **Página:** https://www.gov.br/mulheres/pt-br/ligue180/painel-de-dados
- **Motivo:** registra denúncias, não contagem de feminicídios, e a página não expõe números.

### 2.3 Fontes normativas (primárias)

| Norma | Link oficial | O que estabelece |
|---|---|---|
| Lei 13.104/2015 | https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/l13104.htm | Cria o feminicídio como qualificadora do homicídio, com causas de aumento, e o inclui entre os crimes hediondos |
| Lei 13.771/2018 | https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13771.htm | Amplia as causas de aumento: presença virtual, doenças degenerativas, descumprimento de medida protetiva |
| Lei 14.994/2024 | https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2024/lei/l14994.htm | Feminicídio vira crime autônomo (art. 121-A), com pena de 20 a 40 anos |
| Lei 15.384/2026 | https://planalto.gov.br/ccivil_03/_ato2023-2026/2026/lei/l15384.htm | Cria a violência vicária e o vicaricídio (art. 121-B) |
| STF – ADPF 779 (2023) | https://noticias.stf.jus.br/?p=58680 | Declara inconstitucional a tese da "legítima defesa da honra" |

### 2.4 Estudos de referência (primárias acadêmicas)

| Estudo | Link |
|---|---|
| Meneghel & Hirakata. Femicídios: homicídios femininos no Brasil. *Rev. Saúde Pública*, 2011 | https://www.scielo.br/j/rsp/a/C6XjntCBHFNFjXZJ96tGMBN/?lang=pt |
| Feminicídios: estudo em capitais e municípios brasileiros de grande porte. *Ciência & Saúde Coletiva*, 2017 | https://www.scielosp.org/article/csc/2017.v22n9/2963-2970/pt/ |
| Homicídios femininos no Maranhão, 2000–2019: estudo ecológico. *Epidemiol. Serv. Saúde*, 2022 | http://www.scielo.br/j/ress/a/SzJBKh563pfyYyngYW3zTBk/?lang=pt |

### 2.5 Fontes secundárias (só contexto)

Não foram usadas para nenhum número do projeto.

| Assunto | Link |
|---|---|
| Atlas da Violência (Ipea/FBSP), via notícia: proxy de feminicídio pelo domicílio | https://www.brasildefato.com.br/2026/05/28/brasil-nao-consegue-frear-assassinatos-de-mulheres-dentro-de-casa-ha-uma-decada-mostra-atlas-da-violencia/ |
| Mulheres trans e Lei Maria da Penha (STJ/STF) | https://www.migalhas.com.br/coluna/migalhas-criminais/431695/stf-amplia-lei-maria-da-penha-a-casais-gays-trans-e-travestis · https://tribunadoplanalto.com.br/stf-retoma-julgamento-sobre-alcance-da-lei-maria-da-penha/ |
| Projetos de lei em tramitação | https://www.camara.leg.br/noticias/1319262-comissao-aprova-aumento-de-pena-para-feminicidio-antecedido-por-perseguicao · https://www.camara.leg.br/noticias/1248875-projeto-tipifica-crime-de-feminicidio-politico,-com-pena-minima-de-25-anos |

---

## 3. Rastreabilidade: de onde vem cada número

Os principais números citados no projeto e a sua origem exata:

| Número | O que é | Fonte | Onde exatamente |
|---|---|---|---|
| **1.571** | Feminicídios no Brasil em 2025 | F2 Anuário 2026 | Aba T21, coluna Feminicídios 2025 |
| **1.504** | Feminicídios no Brasil em 2024 (revisado) | F2 Anuário 2026 | T21, coluna 2024 |
| **1.492** | Feminicídios no Brasil em 2024 (antes da revisão) | F2 Anuário 2025 / F3 Retrato | T24 / Gráfico 1 |
| **1.501** e **1.578** | Feminicídios no Brasil em 2024 e 2025 segundo o Sinesp | F1 | Soma do evento "Feminicídio", coluna `total_vitima`, todas as UFs |
| **1.400** | "Feminicídios 2024" no painel do MPMA (só até 30/09/2024) | F4 | Aba Dados Gerais – Brasil |
| **69 / 51** | Feminicídios no Maranhão em 2024 / 2025 (todas as fontes concordam) | F1, F2, F3, F4 | — |
| **57 / 58 / 59** | Feminicídios no MA em 2021 segundo MPMA / Retrato / Sinesp | F4 / F3 / F1 | — |
| **44,4%** | Feminicídios entre os homicídios de mulheres, Brasil 2025 | F2 Anuário 2026 | T21, última coluna |
| **15,8% / 67,4%** | A mesma proporção no Ceará / DF em 2025 | F2 Anuário 2026 | T21 |
| **4.189** | Tentativas de feminicídio em 2025 | F2 Anuário 2026 | T23 (o painel P06 diz 4.191) |
| **15.141** | Óbitos de mulheres por agressão, 2021–2024 | F5 SIM | TabNet ext10uf, X85–Y09, feminino |
| **4.907** | Desses, ocorridos no domicílio | F5 SIM | Filtro Local de ocorrência = Domicílio |
| **7.379** | Feminicídios usados na análise municipal (2021–2025) | F1 | 7.377 ligados a município do IBGE |
| **551 / 326 / 1.031** | Municípios com DEAM / casa-abrigo / CEAM | F8 MUNIC 2023 | MSEG168 / MPPM20 / MPPM24a1 |
| **65,1%** | Vítimas de feminicídio negras em 2025 | F2 Anuário 2026 | P06 |
| **60,9% + 18,9%** | Autor companheiro / ex-companheiro em 2025 | F2 Anuário 2026 | P06 |

Os números calculados pelo projeto (taxas, quintis, modelos) estão na seção 4, que mostra como cada um foi obtido.

---

## 4. Operações: o que foi feito com os dados

### 4.1 Fluxo geral

```
 Download (baixar_dados.py, sidra, tabnet)
        │
        ▼
 Agregação  ──►  Sinesp por UF/ano (agregar_sinesp.py)
        │        Sinesp por município (sinesp_municipios.py)
        │        Indicadores IBGE por município (ibge_indicadores.py)
        │        Rede MUNIC por município (munic_rede_protecao.py)
        │        SIM por município (sim_tabnet.py)
        ▼
 Comparação entre fontes (comparar_ufs.py)            → seção 5.1
 Cruzamento socioeconômico (analise_socioeconomica.py) → seções 5.3 e 5.4
```

### 4.2 Passo a passo

| # | Operação | Script | Entrada | Saída |
|---|---|---|---|---|
| 1 | Baixar Sinesp, Anuários, Retrato e MUNIC | `baixar_dados.py` | URLs da seção 2 | `dados/brutos/` |
| 2 | Somar vítimas do Sinesp por evento, UF e ano | `agregar_sinesp.py` | `bancovde-AAAA.xlsx` | `AAAA.json` |
| 3 | Comparar UF por UF: Sinesp × Anuário 2025 × Anuário 2026 × Retrato | `comparar_ufs.py` | jsons + xlsx + pdf | lista de divergências, CSV |
| 4 | Somar feminicídios e homicídios de mulheres do Sinesp por município | `sinesp_municipios.py` | `bancovde-AAAA.xlsx` | `sinesp_mun_AAAA.csv` |
| 5 | Baixar indicadores do Censo 2022 e o PIB | `ibge_indicadores.py` | API SIDRA | `ibge_municipios.csv` |
| 6 | Baixar óbitos de mulheres por agressão por município | `sim_tabnet.py` | TabNet | `sim_mun_total.csv`, `sim_mun_domicilio.csv` |
| 7 | Extrair serviços para mulheres da MUNIC | `munic_rede_protecao.py` | `Base_MUNIC_2023.xlsx` | `munic_rede.csv` |
| 8 | Cruzar tudo, calcular taxas, quintis e modelos | `analise_socioeconomica.py` | arquivos dos passos 4–7 | `quintis.csv`, `porte.csv`, `uf.csv`, `rede_por_porte.csv`, `modelos.txt` |
| — | Consultas pontuais (mês a mês, abas do Anuário) | `sinesp_mensal_uf.py`, `anuario_tabelas.py` | — | tela |

### 4.3 Fórmulas e regras usadas

| Operação | Como foi feita | Por quê |
|---|---|---|
| **Taxa** | `casos ÷ (mulheres × anos) × 100.000` | Permite comparar lugares de tamanhos diferentes. "Anos" = 5 para o Sinesp (2021–2025) e 4 para o SIM (2021–2024). |
| **Homicídio de mulheres (polícia)** | `Feminicídio + Homicídio doloso (coluna feminino)` do Sinesp | No Sinesp, o "homicídio doloso" **não inclui** os feminicídios. A soma bate com o total do Anuário (3.814 × 3.728 em 2024). |
| **% registrado como feminicídio** | `feminicídios ÷ homicídios de mulheres (polícia)` | Mede o quanto a polícia de cada lugar classifica as mortes como feminicídio. |
| **Proxy de feminicídio no SIM** | Óbitos de mulheres por agressão **ocorridos no domicílio** | O SIM não tem a categoria feminicídio. É o mesmo critério do Atlas da Violência. |
| **Juntar Sinesp e IBGE** | Nome do município sem acento, maiúsculo, sem "de/da/do", junto com a UF | O Sinesp não tem código IBGE. Só 2 de 7.379 feminicídios ficaram sem par ("Açu/RN"). |
| **Juntar SIM e IBGE** | 6 primeiros dígitos do código IBGE | O TabNet usa o código de 6 dígitos. |
| **Quintis** | Municípios ordenados pelo indicador e cortados em 5 grupos com **~20% das mulheres cada** | Cortar por número de municípios deixaria grupos com populações muito diferentes. |
| **Porte** | Até 20 mil, 20–50 mil, 50–100 mil, 100–500 mil e 500 mil+ habitantes (Censo 2022) | Faixas parecidas com as do *Retrato* do FBSP. |
| **Correlação entre UFs** | Spearman (ordem dos valores) com p-valor por permutação (5.000 sorteios) | Com só 27 UFs, a correlação por ordem é mais robusta a casos extremos. |
| **Modelo por município** | GLM quasi-Poisson com a população feminina × anos como exposição. Indicadores padronizados: +1 desvio-padrão. | Feminicídios são contagens raras: 56% dos municípios tiveram zero em 5 anos. "Quasi" corrige a variação maior que a esperada. |
| **Efeito fixo de UF** | Uma variável indicadora por estado no modelo | Compara municípios **do mesmo estado** e remove as diferenças de registro entre as polícias estaduais. |
| **IRR (razão de taxas)** | `exp(coeficiente)` | 1,19 = taxa 19% maior; 0,90 = taxa 10% menor; 1 = sem diferença. |
| **Intervalo de 95%** | `exp(coef ± 1,96 × erro-padrão)` | Se o intervalo inclui 1, a associação não é estatisticamente clara. |
| **MUNIC "-" e "Não"** | Viram 0. "Não informou" vira vazio. | O "-" aparece quando o município pulou o bloco: não há o serviço. |

**Observação técnica:** o modelo e a correlação foram programados só com numpy e pandas. A política de controle de aplicativos do Windows deste computador bloqueia uma biblioteca usada pelo scipy e pelo statsmodels.

---

## 5. Interpretação dos resultados

Cada achado vem com o que ele significa e o que ele **não** significa.

### 5.1 As bases não batem exatamente

| Achado | Fonte |
|---|---|
| O total Brasil de 2024 tem 4 versões: 1.492, 1.501, 1.504 e 1.400 | F1–F4 |
| Em 41 combinações de UF e ano (2021–2025), pelo menos duas fontes discordam. Os maiores casos: Pará 2025 (79 × 65 × 63), Mato Grosso do Sul 2025 (32 × 39) e São Paulo 2021 (147 × 136). | F1, F2, F3 |
| No Maranhão, as fontes concordam de 2022 a 2025. Em 2021 há divergência (57/58/59). | F1, F3, F4 |
| O painel do MPMA mostra 2024 com só 9 meses como se fosse o ano todo, e a aba de tentativas parou em abril de 2025 | F4 |

- **Significa:** os números mudam com revisões, edições e fontes diferentes. É preciso citar sempre a fonte, a edição e a data.
- **Não significa:** que alguma fonte esteja "errada". Na maior parte, são atualizações em momentos diferentes.

Detalhes em [analise-discrepancias.md](analise-discrepancias.md).

### 5.2 O que é feminicídio, e por que é difícil de medir

- **Definição (art. 121-A):** matar uma mulher por razões da condição do sexo feminino, ou seja, em **violência doméstica e familiar** ou por **menosprezo/discriminação à mulher**. Fonte: Lei 14.994/2024.
- **Não é feminicídio:** morte de mulher em assalto, briga ou bala perdida, que é homicídio ou latrocínio. Também não é a morte de filho ou parente para atingir a mulher, que é vicaricídio (Lei 15.384/2026).
- **Quem classifica é o delegado, no boletim de ocorrência.** Por isso, em 2025, o Ceará registrou só 15,8% dos homicídios de mulheres como feminicídio, e o DF registrou 67,4% (F2, T21).
- **Significa:** o número de feminicídios mede **ao mesmo tempo** a violência e a capacidade da polícia de reconhecê-la.

### 5.3 Relação com local e indicadores sociais

**Achado 1: cidades pequenas têm taxas maiores** (F1, F5, F6)

| | até 20 mil hab. | 500 mil+ |
|---|---|---|
| Feminicídio (por 100 mil mulheres/ano) | 1,83 | 1,04 |
| Mortes de mulheres em casa (SIM) | 1,59 | 0,76 |

- **Significa:** o risco é maior fora das grandes cidades. O padrão aparece também no SIM, portanto não depende da classificação da polícia.

**Achado 2: escolaridade é o fator mais consistente** (F1, F6)
- Do quinto de municípios mais escolarizado para o menos escolarizado, a taxa de feminicídio vai de 1,08 para 1,86.
- No modelo, mesmo comparando municípios do mesmo estado e com renda e porte parecidos, cada desvio-padrão (~9 pontos percentuais) a mais de mulheres sem fundamental completo aumenta a taxa em **19%** (IRR 1,19; IC 1,13–1,25).
- **Significa:** lugares com menos escolaridade feminina têm mais feminicídios.
- **Não significa:** que a escolaridade da mulher, individualmente, seja a causa (falácia ecológica, ver seção 6).

**Achado 3: a renda separa regiões, e a pobreza esconde feminicídios** (F1, F5, F6)

| Quinto de renda | Feminicídio | Todas as mortes de mulheres (SIM) | % registrado como feminicídio |
|---|---|---|---|
| Mais pobre | 1,62 | 4,92 | 32% |
| Mais rico | 1,10 | 2,07 | 47% |

- Entre as UFs, a taxa de feminicídio **não** se correlaciona com a renda (ρ = +0,01). Já as mortes de mulheres em geral se correlacionam (ρ = −0,53), e o % registrado como feminicídio cresce com a renda (ρ = +0,49).
- **Significa:** os lugares pobres matam mais mulheres, mas registram uma parte menor dessas mortes como feminicídio. **Olhar só o feminicídio subestima o problema onde ele é maior.**
- Dentro de um mesmo estado, a renda deixa de ter efeito no modelo, porque a escolaridade e o porte explicam melhor.

### 5.4 Rede de proteção (MUNIC 2023)

- **Cobertura:** DEAM em 0,6% dos municípios com até 20 mil habitantes e em 98% dos com mais de 500 mil (F8).
- **Modelo:** ter DEAM, casa-abrigo, CEAM ou órgão de políticas para mulheres **não** se associa a menos feminicídios (todos os IRR entre 0,95 e 1,02, com intervalos que incluem 1).
- A DEAM aparece associada a **mais** mortes no SIM (IRR 1,21 para mortes em casa).
- **Significa:** a simples existência do serviço em 2023 não diferencia os municípios. O mais provável é que as DEAMs tenham sido abertas onde já havia mais violência (causalidade reversa).
- **Não significa:** que os serviços não funcionem. Para avaliar isso, seria preciso comparar os municípios **antes e depois** da abertura.

### 5.5 Perfil das vítimas (SIM, óbitos de mulheres por agressão, 2021–2024; população do Censo 2022)

| Grupo | Taxa por 100 mil mulheres/ano |
|---|---|
| Brancas | 2,5 |
| Negras (pretas + pardas) | 4,5 |
| Indígenas | 7,3 |

- Escolaridade: 52% das vítimas (com escolaridade informada) tinham até 7 anos de estudo, contra 30% das mulheres adultas no Censo.
- Idade: 52% tinham entre 20 e 39 anos.
- Local: 32% morreram em casa.
- **Significa:** o risco é desigual por raça e escolaridade.
- **Cuidado:** são todas as mortes por agressão, não só feminicídios. Para os feminicídios propriamente ditos, o FBSP informa 65,1% de vítimas negras em 2025 (F2, P06).

---

## 6. Limitações

| Limitação | Efeito | Como foi tratada |
|---|---|---|
| **Classificação policial varia** | O feminicídio mede violência e capacidade de registro ao mesmo tempo | Sempre comparado com o homicídio de mulheres e com o SIM; efeito fixo de UF |
| **Falácia ecológica** | Resultados por município não valem para indivíduos | Complementado com o perfil individual do SIM |
| **Números pequenos** | 56% dos municípios tiveram zero feminicídios em 5 anos | Taxas agrupadas (quintis e porte) e modelo de contagem |
| **Datas diferentes** | Censo 2022, PIB 2021, MUNIC 2023 e desfechos de 2021–2025 | Indicadores estruturais mudam devagar |
| **Município do registro × residência** | O Sinesp usa o local do registro; o SIM foi consultado por residência | Ambos analisados em paralelo |
| **Dados preliminares** | SIM 2025 e Sinesp 2026 ainda vão mudar | Ficaram fora dos modelos |
| **Associação ≠ causa** | Nenhum resultado prova causa | Linguagem de "associação" em todo o projeto |
| **Painel MPMA lido na tela** | Não há como auditar a base por trás | Usado só para comparação |
| **Revisões das bases** | Rodar de novo pode mudar números | Data de extração registrada: 18/11/2026 |

---

## 7. Glossário

| Termo | Significado |
|---|---|
| **Feminicídio** | Matar mulher por razões da condição do sexo feminino (art. 121-A do Código Penal) |
| **Homicídio de mulheres** | Toda morte intencional de mulher, incluindo os feminicídios |
| **Vicaricídio** | Matar filho, parente ou pessoa próxima para atingir a mulher (art. 121-B, Lei 15.384/2026) |
| **Tipificação** | O crime que o delegado registra no boletim de ocorrência |
| **DEAM** | Delegacia Especializada de Atendimento à Mulher |
| **CEAM** | Centro Especializado de Atendimento à Mulher (centro de referência) |
| **MPU** | Medida Protetiva de Urgência (Lei Maria da Penha) |
| **CID-10 X85–Y09** | Códigos de "agressão" na classificação de causas de morte |
| **Taxa por 100 mil** | Casos a cada 100 mil mulheres, por ano |
| **Quintil** | Um quinto do total. Aqui, cada quintil tem ~20% das mulheres do país. |
| **IRR** | Razão de taxas: 1,19 = 19% maior; 0,90 = 10% menor |
| **IC 95%** | Faixa de valores plausíveis. Se inclui 1, não há associação clara. |
| **Efeito fixo de UF** | Ajuste que compara só municípios do mesmo estado |
| **Spearman (ρ)** | Correlação de −1 a +1 baseada na ordem dos valores |
| **Falácia ecológica** | Concluir sobre pessoas a partir de dados de lugares |
| **Causalidade reversa** | Quando o "efeito" causa a "causa" (ex.: violência alta leva à abertura de uma DEAM) |
