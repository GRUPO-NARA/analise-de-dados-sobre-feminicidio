"""Baixa indicadores socioeconômicos municipais do IBGE (API SIDRA) e grava um CSV.

Uso: python ibge_indicadores.py <saida.csv>

Colunas (um município por linha):
  cod_ibge, municipio, uf
  pop_fem             população feminina residente (Censo 2022, tabela 10089)
  pop_total           população residente total (Censo 2022, tabela 10089)
  pct_rural           % da população em situação rural (Censo 2022, tabela 10089)
  renda_pc_media      rendimento domiciliar per capita médio, R$ (Censo 2022, tabela 10295)
  renda_pc_mediana    rendimento domiciliar per capita mediano, R$ (Censo 2022, tabela 10295)
  pct_ate_meio_sm     % de moradores com renda per capita até 1/2 salário mínimo (Censo 2022, tabela 10296)
  alfabetizacao_fem   taxa de alfabetização das mulheres de 15+ anos, % (Censo 2022, tabela 10091)
  pct_fem_sem_fund    % das mulheres de 18+ sem instrução ou com fundamental incompleto (Censo 2022, tabela 10061)
  pib_pc              PIB per capita 2021, R$ (PIB dos Municípios, tabela 5938, / pop. Censo 2022)
"""
import csv
import json
import sys
import urllib.request

API = "https://apisidra.ibge.gov.br/values"


def sidra(caminho):
    """Retorna lista de dicts (pula a linha de cabeçalho do SIDRA)."""
    with urllib.request.urlopen(f"{API}/{caminho}?formato=json", timeout=300) as r:
        dados = json.load(r)
    return dados[1:]


def por_municipio(linhas, chave_extra=None):
    out = {}
    for l in linhas:
        v = l["V"]
        val = None if v in ("-", "...", "X", "..") else float(v)
        k = (l["D1C"], l[chave_extra]) if chave_extra else l["D1C"]
        out[k] = val
    return out


nomes = {}
# População por sexo e situação (Total/Urbana/Rural)
pop = {}
for l in sidra("t/10089/n6/all/v/93/p/2022/c2/all/c58/95253/c2661/32776/c1/all"):
    nomes[l["D1C"]] = l["D1N"]
    if l["V"] not in ("-", "..."):
        pop[(l["D1C"], l["D4N"], l["D7N"])] = float(l["V"])  # (cod, sexo, situação)

renda_media = por_municipio(sidra("t/10295/n6/all/v/13431/p/2022/c2/6794/c86/95251/c58/95253"))
renda_mediana = por_municipio(sidra("t/10295/n6/all/v/13534/p/2022/c2/6794/c86/95251/c58/95253"))
classes = por_municipio(sidra("t/10296/n6/all/v/13604/p/2022/c2/6794/c86/95251/c386/9680,9681,9682"), "D6C")
alfab = por_municipio(sidra("t/10091/n6/all/v/2513/p/2022/c2/5/c58/95253/c2661/32776/c1/6795"))
instr = por_municipio(sidra("t/10061/n6/all/v/2667/p/2022/c1568/120704,9493/c58/95253/c2/5/c86/95251"), "D4C")
pib = por_municipio(sidra("t/5938/n6/all/v/37/p/2021"))


def razao(a, b, fator=100):
    return round(fator * a / b, 3) if a is not None and b else None


with open(sys.argv[1], "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow(["cod_ibge", "municipio", "uf", "pop_fem", "pop_total", "pct_rural", "renda_pc_media",
                "renda_pc_mediana", "pct_ate_meio_sm", "alfabetizacao_fem", "pct_fem_sem_fund", "pib_pc"])
    for cod, nome in sorted(nomes.items()):
        mun, _, uf = nome.rpartition(" - ")
        tot = pop.get((cod, "Total", "Total"))
        pobres = None
        if classes.get((cod, "9681")) is not None and classes.get((cod, "9682")) is not None:
            pobres = classes[(cod, "9681")] + classes[(cod, "9682")]
        w.writerow([
            cod, mun, uf,
            pop.get((cod, "Mulheres", "Total")), tot,
            razao(pop.get((cod, "Total", "Rural")), tot),
            renda_media.get(cod), renda_mediana.get(cod),
            razao(pobres, classes.get((cod, "9680"))),
            alfab.get(cod),
            razao(instr.get((cod, "9493")), instr.get((cod, "120704"))),
            razao(pib.get(cod), tot, fator=1000),  # PIB em mil R$
        ])
print("ok", len(nomes), "municípios")
