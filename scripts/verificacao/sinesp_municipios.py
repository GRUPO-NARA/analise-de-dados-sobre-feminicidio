"""Feminicídios e homicídios dolosos de mulheres por município, a partir do Sinesp VDE.

Uso: python sinesp_municipios.py <bancovde-AAAA.xlsx> <saida.csv>

Saída (;): uf;municipio;ano;feminicidio;homicidio_doloso_fem;tentativa_feminicidio
  - feminicidio / tentativa_feminicidio: coluna total_vitima
  - homicidio_doloso_fem: coluna feminino do evento "Homicídio doloso" (não inclui feminicídio)
"""
import collections
import csv
import sys

import openpyxl

COLUNAS = {"feminicídio": "feminicidio", "tentativa de feminicídio": "tentativa_feminicidio",
           "homicídio doloso": "homicidio_doloso_fem"}

wb = openpyxl.load_workbook(sys.argv[1], read_only=True)
linhas = wb.worksheets[0].iter_rows(values_only=True)
ix = {str(h).strip().lower(): i for i, h in enumerate(next(linhas))}
agg = collections.defaultdict(lambda: collections.Counter())
for r in linhas:
    ev = r[ix["evento"]]
    col = COLUNAS.get(str(ev).strip().lower()) if ev else None
    if not col or r[ix["municipio"]] is None:
        continue
    dt = r[ix["data_referencia"]]
    chave = (r[ix["uf"]], r[ix["municipio"]], dt.year if hasattr(dt, "year") else None)
    campo = "feminino" if col == "homicidio_doloso_fem" else "total_vitima"
    agg[chave][col] += r[ix[campo]] or 0

with open(sys.argv[2], "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow(["uf", "municipio", "ano", *COLUNAS.values()])
    for (uf, mun, ano), c in sorted(agg.items(), key=lambda x: (x[0][0], x[0][1], x[0][2] or 0)):
        w.writerow([uf, mun, ano, *(int(c[k]) for k in COLUNAS.values())])
