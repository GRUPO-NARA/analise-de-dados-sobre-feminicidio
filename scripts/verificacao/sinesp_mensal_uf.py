"""Feminicídios e tentativas por mês para uma UF, a partir de uma planilha do Sinesp.

Uso: python sinesp_mensal_uf.py <bancovde-AAAA.xlsx> [UF]   (padrão: MA)

Usado para comparar recortes parciais (ex.: painel MPMA "até 12/06/2026").
"""
import collections
import sys

import openpyxl

sys.stdout.reconfigure(encoding="utf-8")
uf_alvo = sys.argv[2].upper() if len(sys.argv) > 2 else "MA"
wb = openpyxl.load_workbook(sys.argv[1], read_only=True)
linhas = wb.worksheets[0].iter_rows(values_only=True)
ix = {str(h).lower(): i for i, h in enumerate(next(linhas))}

cont = collections.Counter()
for r in linhas:
    ev = r[ix["evento"]]
    if r[ix["uf"]] == uf_alvo and ev and "feminic" in ev.lower():
        cont[(ev, str(r[ix["data_referencia"]])[:7])] += r[ix["total_vitima"]] or 0

for (ev, mes), n in sorted(cont.items()):
    print(f"{ev};{mes};{n:.0f}")
