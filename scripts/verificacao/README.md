# Scripts de verificação e análise

Reproduzem:
- a comparação entre fontes descrita em [docs/analise-discrepancias.md](../../docs/analise-discrepancias.md) (passos 1–4);
- a análise socioeconômica descrita em [docs/feminicidio-definicao-e-determinantes.md](../../docs/feminicidio-definicao-e-determinantes.md) (passo 5).

## Requisitos

```bash
python -m pip install -r scripts/verificacao/requirements.txt
```

## Passo a passo (a partir da raiz do repositório)

1. **Baixar as bases** (Sinesp 2015–2026, Anuário 2025/2026, Retrato 2026), cerca de 300 MB:

```bash
python scripts/verificacao/baixar_dados.py dados/brutos
```

2. **Agregar o Sinesp** por evento, ano e UF. Cada ano leva alguns minutos; em PowerShell dá para rodar em paralelo:

```powershell
2015..2026 | ForEach-Object { Start-Process python -ArgumentList "scripts/verificacao/agregar_sinesp.py","dados/brutos/sinesp","dados/processados/sinesp","$_" -NoNewWindow -PassThru } | Wait-Process
```

3. **Comparar UFs** entre Sinesp, Anuário 2025, Anuário 2026 e Retrato:

```bash
python scripts/verificacao/comparar_ufs.py dados/brutos dados/processados/sinesp dados/processados/comparacao_ufs.csv
```

4. **Consultas avulsas:**

| Script | Para quê |
|---|---|
| `sinesp_mensal_uf.py dados/brutos/sinesp/bancovde-2026.xlsx MA` | Feminicídios e tentativas mês a mês de uma UF |
| `sim_tabnet.py` | Óbitos de mulheres por agressão (SIM/DataSUS) por UF e ano. Aceita `--linha` (ex.: `Escolaridade`, `"Cor/raça"`, `Município`), `--anos 21-24`, `--por residencia` e `--filtro "Local_ocorrência=Domicílio"`; veja `--help` |
| `anuario_tabelas.py dados/brutos/fbsp/anuario-2026.xlsx` | Índice das tabelas sobre mulheres; passe `T21 P06 ...` para imprimir abas |

5. **Análise socioeconômica por município** (Sinesp + SIM + Censo 2022):

```powershell
$e = "dados/processados/socioeconomico"; New-Item -ItemType Directory -Force $e | Out-Null
# 5a. Sinesp por município, 2021-2025 (um processo por ano)
2021..2025 | ForEach-Object { Start-Process python -ArgumentList "scripts/verificacao/sinesp_municipios.py","dados/brutos/sinesp/bancovde-$_.xlsx","$e/sinesp_mun_$_.csv" -NoNewWindow -PassThru } | Wait-Process
# 5b. Indicadores do IBGE (API SIDRA)
python scripts/verificacao/ibge_indicadores.py "$e/ibge_municipios.csv"
# 5c. SIM por município de residência, 2021-2024 (total e só domicílio)
python scripts/verificacao/sim_tabnet.py --def ext10br --linha Município --coluna nenhuma --anos 21-24 --por residencia | Out-File -Encoding utf8 "$e/sim_mun_total.csv"
python scripts/verificacao/sim_tabnet.py --def ext10br --linha Município --coluna nenhuma --anos 21-24 --por residencia --filtro "Local_ocorrência=Domicílio" | Out-File -Encoding utf8 "$e/sim_mun_domicilio.csv"
# 5d. Rede de proteção da MUNIC 2023 (baixada pelo baixar_dados.py)
python scripts/verificacao/munic_rede_protecao.py dados/brutos/ibge/Base_MUNIC_2023.xlsx "$e/munic_rede.csv"
# 5e. Quintis, porte, região, UF, rede de proteção e modelos
python scripts/verificacao/analise_socioeconomica.py $e $e
```

Saídas: `base_municipios.csv`, `quintis.csv`, `porte.csv`, `regiao.csv`, `uf.csv`, `rede_por_porte.csv`, `modelos.txt`.
O modelo (GLM quasi-Poisson) e o teste de Spearman foram implementados só com numpy/pandas, sem scipy/statsmodels.

## Fontes sem script

- **Painel BI do MPMA** (Looker Studio): os números foram lidos na tela, não há exportação de dados.
- **Ligue 180**: não traz contagem de feminicídios.

## Observações

- Os dados do Sinesp e do SIM são revisados com frequência, então rodar de novo pode dar números diferentes dos do relatório (extração de 18/11/2026).
- No Sinesp, a coluna `feminino` de "Homicídio doloso" não inclui os feminicídios. Para obter homicídios de mulheres, some os dois eventos.
- `dados/` está no `.gitignore` porque as planilhas são grandes.
