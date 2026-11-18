"""Agrega as planilhas do Sinesp VDE por evento, ano e UF.

Uso: python agregar_sinesp.py <pasta_sinesp> <pasta_saida> [ano]

Para cada bancovde-AAAA.xlsx gera <pasta_saida>/AAAA.json com:
  series["<evento>|<ano>"][UF] -> vítimas
    - Feminicídio / Tentativa de feminicídio: coluna total_vitima
    - Homicídio doloso / Tentativa de homicídio: coluna feminino (vítimas mulheres)
  fem_months_with_data: meses com ao menos um feminicídio registrado
  ma_top_mun: 10 municípios do MA com mais feminicídios no ano

Cada arquivo leva alguns minutos (≈760 mil linhas). Para ganhar tempo,
rode um processo por ano em paralelo passando o argumento [ano].
"""
import collections
import glob
import json
import os
import sys

import openpyxl

EVENTOS_FEMININO = {"homicídio doloso", "tentativa de homicídio"}

origem, saida = sys.argv[1], sys.argv[2]
padrao = f"bancovde-{sys.argv[3]}.xlsx" if len(sys.argv) > 3 else "bancovde-*.xlsx"
os.makedirs(saida, exist_ok=True)

for caminho in sorted(glob.glob(os.path.join(origem, padrao))):
    ano_arq = os.path.basename(caminho)[9:13]
    try:
        wb = openpyxl.load_workbook(caminho, read_only=True)
    except Exception as ex:  # arquivo truncado: rode baixar_dados.py de novo
        print(ano_arq, "ARQUIVO INVÁLIDO", ex, flush=True)
        continue
    linhas = wb.worksheets[0].iter_rows(values_only=True)
    cab = [str(h).strip().lower() if h else "" for h in next(linhas)]
    ix = {h: i for i, h in enumerate(cab)}

    agg = collections.defaultdict(lambda: collections.defaultdict(float))
    eventos = collections.Counter()
    meses = set()
    mun_ma = collections.defaultdict(float)
    for r in linhas:
        ev = r[ix["evento"]]
        if ev is None:
            continue
        eventos[ev] += 1
        evl = str(ev).lower()
        feminicidio = "feminic" in evl
        if not (feminicidio or evl in EVENTOS_FEMININO):
            continue
        uf, dt = r[ix["uf"]], r[ix["data_referencia"]]
        ano = str(dt.year) if hasattr(dt, "year") else ano_arq
        valor = (r[ix["total_vitima"]] if feminicidio else r[ix["feminino"]]) or 0
        agg[(ev, ano)][uf] += valor
        if evl == "feminicídio" and valor:
            meses.add(str(dt)[:7])
            if uf == "MA" and ano == ano_arq:
                mun_ma[r[ix["municipio"]]] += valor

    resultado = {
        "data": {ano_arq: {
            "headers": cab,
            "series": {f"{k[0]}|{k[1]}": dict(v) for k, v in agg.items()},
            "fem_months_with_data": sorted(meses),
            "ma_top_mun": sorted(mun_ma.items(), key=lambda x: -x[1])[:10],
        }},
        "events": {ano_arq: sorted(eventos)},
    }
    with open(os.path.join(saida, f"{ano_arq}.json"), "w", encoding="utf-8") as f:
        json.dump(resultado, f, ensure_ascii=False, indent=1, default=str)
    print(ano_arq, "ok", flush=True)
