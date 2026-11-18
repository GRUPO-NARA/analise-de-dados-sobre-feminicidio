"""Compara feminicídios por UF (2021-2025) entre Sinesp, Anuário 2025, Anuário 2026 e Retrato 2026.

Uso: python comparar_ufs.py <pasta_brutos> <pasta_sinesp_agregado> [saida.csv]

  <pasta_brutos>           pasta criada por baixar_dados.py (contém fbsp/)
  <pasta_sinesp_agregado>  pasta com os AAAA.json gerados por agregar_sinesp.py

Imprime as combinações UF/ano em que as fontes divergem, confere se a soma das
UFs bate com o total Brasil de cada fonte e, opcionalmente, grava a tabela completa em CSV.
"""
import csv
import json
import os
import re
import sys

import openpyxl
from pypdf import PdfReader

sys.stdout.reconfigure(encoding="utf-8")
BRUTOS, SINESP_DIR = sys.argv[1], sys.argv[2]
SAIDA = sys.argv[3] if len(sys.argv) > 3 else None
ANOS = range(2021, 2026)
UFS = {"Acre": "AC", "Alagoas": "AL", "Amapá": "AP", "Amazonas": "AM", "Bahia": "BA", "Ceará": "CE",
       "Distrito Federal": "DF", "Espírito Santo": "ES", "Goiás": "GO", "Maranhão": "MA",
       "Mato Grosso": "MT", "Mato Grosso do Sul": "MS", "Minas Gerais": "MG", "Pará": "PA",
       "Paraíba": "PB", "Paraná": "PR", "Pernambuco": "PE", "Piauí": "PI", "Rio de Janeiro": "RJ",
       "Rio Grande do Norte": "RN", "Rio Grande do Sul": "RS", "Rondônia": "RO", "Roraima": "RR",
       "Santa Catarina": "SC", "São Paulo": "SP", "Sergipe": "SE", "Tocantins": "TO"}


def anuario(arquivo, aba, anos):
    """Colunas 6 e 7 da tabela 'Homicídios de mulheres e feminicídios' = feminicídios (ano-1, ano)."""
    wb = openpyxl.load_workbook(os.path.join(BRUTOS, "fbsp", arquivo), read_only=True, data_only=True)
    out = {}
    for r in wb[aba].iter_rows(values_only=True):
        nome = r[0].strip() if isinstance(r[0], str) else r[0]
        if (nome in UFS or nome == "Brasil") and isinstance(r[6], (int, float)):
            out[UFS.get(nome, "BR")] = {anos[0]: int(r[6]), anos[1]: int(r[7])}
    return out


def retrato():
    """Quadro 1 do Retrato dos Feminicídios (PDF): números absolutos 2021-2025 por UF."""
    texto = "\n".join(p.extract_text() or "" for p in PdfReader(os.path.join(BRUTOS, "fbsp", "retrato-2026.pdf")).pages)
    ini = texto.index("Quadro 1")
    out = {}
    for linha in texto[ini:ini + 4000].splitlines():
        linha = re.sub(r"\(\d\)", "", linha).strip()
        for nome in sorted(UFS, key=len, reverse=True) + ["Brasil"]:
            if linha.startswith(nome + " "):
                nums = linha[len(nome):].split()[:5]
                if len(nums) == 5 and all(re.fullmatch(r"[\d.]+", n) for n in nums):
                    out[UFS.get(nome, "BR")] = {a: int(n.replace(".", "")) for a, n in zip(ANOS, nums)}
                break
    return out


def sinesp():
    out = {}
    for ano in ANOS:
        with open(os.path.join(SINESP_DIR, f"{ano}.json"), encoding="utf-8") as f:
            serie = json.load(f)["data"][str(ano)]["series"][f"Feminicídio|{ano}"]
        for uf, v in serie.items():
            out.setdefault(uf, {})[ano] = int(v)
        out.setdefault("BR", {})[ano] = int(sum(serie.values()))
    return out


fontes = {
    "Sinesp": sinesp(),
    "Anuario2025": anuario("anuario-2025.xlsx", "T24", (2023, 2024)),
    "Anuario2026": anuario("anuario-2026.xlsx", "T21", (2024, 2025)),
    "Retrato2026": retrato(),
}

# Checagem interna: soma das UFs = total Brasil em cada fonte?
for nome, dados in fontes.items():
    for ano in ANOS:
        if ano in dados.get("BR", {}):
            soma = sum(dados[uf].get(ano, 0) for uf in UFS.values() if uf in dados)
            status = "ok" if soma == dados["BR"][ano] else "SOMA DIFERENTE"
            print(f"[{nome}] {ano}: Brasil={dados['BR'][ano]} soma UFs={soma} {status}")

linhas, divergentes = [], 0
for uf in ["BR"] + sorted(UFS.values()):
    for ano in ANOS:
        vals = {n: d.get(uf, {}).get(ano) for n, d in fontes.items()}
        presentes = [v for v in vals.values() if v is not None]
        diverge = len(set(presentes)) > 1
        divergentes += diverge and uf != "BR"
        linhas.append({"uf": uf, "ano": ano, **vals, "diverge": diverge})
        if diverge:
            print(f"{uf} {ano}: " + " | ".join(f"{n}={'-' if v is None else v}" for n, v in vals.items()))
print(f"\nCombinações UF/ano com divergência: {divergentes}")

if SAIDA:
    with open(SAIDA, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0]), delimiter=";")
        w.writeheader()
        w.writerows(linhas)
    print("CSV gravado em", SAIDA)
