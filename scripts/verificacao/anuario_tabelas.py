"""Lista ou imprime tabelas do .xlsx do Anuário Brasileiro de Segurança Pública.

Uso:
  python anuario_tabelas.py <anuario.xlsx>                # índice (tabelas sobre mulheres/feminicídio)
  python anuario_tabelas.py <anuario.xlsx> T21 T23 P06    # imprime as abas pedidas

A numeração das abas muda a cada edição (ex.: feminicídios = T24 na edição 2025, T21 na 2026).
"""
import sys

import openpyxl

sys.stdout.reconfigure(encoding="utf-8")
wb = openpyxl.load_workbook(sys.argv[1], read_only=True, data_only=True)


def fmt(c):
    if c is None:
        return ""
    return f"{c:.2f}" if isinstance(c, float) else str(c)


if len(sys.argv) == 2:
    for r in wb["Índice"].iter_rows(values_only=True):
        cel = [c for c in r if c is not None]
        if any(p in " ".join(map(str, cel)).lower() for p in ("femin", "mulher")):
            print(" | ".join(map(str, cel)))
else:
    for aba in sys.argv[2:]:
        print("=====", aba)
        for r in wb[aba].iter_rows(values_only=True):
            if any(c is not None for c in r):
                print("|".join(fmt(c) for c in r))
