"""Extrai da MUNIC 2023 (IBGE) os serviços e políticas para mulheres de cada município.

Uso: python munic_rede_protecao.py <Base_MUNIC_2023.xlsx> <saida.csv>

Download da base: https://ftp.ibge.gov.br/Perfil_Municipios/2023/Base_de_Dados/Base_MUNIC_2023.xlsx

Colunas (1 = sim, 0 = não, vazio = não informou):
  deam                 Delegacia especializada no atendimento à mulher (MSEG168)*
  casa_abrigo          Casa-abrigo ou serviço de acolhimento para mulheres em situação de violência (MPPM20)
  ceam                 Centro de referência / CEAM / NIAM (MPPM24a1)
  servico_viol_sexual  Serviço especializado de atendimento à violência sexual (MPPM24a2)
  centro_integrado     Centro integrado de atendimento a mulheres em situação de violência (MPPM24a3)
  unidade_movel        Unidade móvel de atendimento à mulher (MPPM24a4)
  casa_passagem        Casa de passagem / acolhimento de curta duração (MPPM24a5)
  algum_servico        qualquer um dos serviços acima
  organismo_mulher     órgão executivo de políticas para mulheres (MPPM01)
  plano_mulher         plano municipal de políticas para mulheres (MPPM11)
  conselho_mulher      conselho municipal de direitos da mulher (MPPM13)

* Em MSEG168, "-" aparece quando o município pulou o bloco de delegacias (não há a delegacia
  listada); é tratado como 0.
"""
import csv
import sys

import openpyxl

CAMPOS = {
    ("Segurança Pública", "MSEG168"): "deam",
    ("Política para Mulheres", "MPPM20"): "casa_abrigo",
    ("Política para Mulheres", "MPPM24a1"): "ceam",
    ("Política para Mulheres", "MPPM24a2"): "servico_viol_sexual",
    ("Política para Mulheres", "MPPM24a3"): "centro_integrado",
    ("Política para Mulheres", "MPPM24a4"): "unidade_movel",
    ("Política para Mulheres", "MPPM24a5"): "casa_passagem",
    ("Política para Mulheres", "MPPM01"): "organismo_mulher",
    ("Política para Mulheres", "MPPM11"): "plano_mulher",
    ("Política para Mulheres", "MPPM13"): "conselho_mulher",
}
SERVICOS = ["deam", "casa_abrigo", "ceam", "servico_viol_sexual", "centro_integrado", "unidade_movel", "casa_passagem"]


def valor(v):
    if v == "Sim":
        return 1
    if v in ("Não", "-"):
        return 0
    return None  # "Não informou" ou vazio


wb = openpyxl.load_workbook(sys.argv[1], read_only=True)
dados = {}
for aba in {a for a, _ in CAMPOS}:
    linhas = wb[aba].iter_rows(values_only=True)
    cab = [str(h) for h in next(linhas)]
    ix = {h: i for i, h in enumerate(cab)}
    for r in linhas:
        if r[ix["CodMun"]] is None:
            continue
        cod = str(r[ix["CodMun"]])
        d = dados.setdefault(cod, {"cod_ibge": cod, "municipio": r[ix["Mun"]], "uf": r[ix["UF"]]})
        for (a, var), nome in CAMPOS.items():
            if a == aba:
                d[nome] = valor(r[ix[var]])

for d in dados.values():
    vals = [d.get(s) for s in SERVICOS]
    d["algum_servico"] = 1 if any(v == 1 for v in vals) else (0 if all(v == 0 for v in vals) else None)

cols = ["cod_ibge", "municipio", "uf", *SERVICOS, "algum_servico", "organismo_mulher", "plano_mulher", "conselho_mulher"]
with open(sys.argv[2], "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=cols, delimiter=";", extrasaction="ignore")
    w.writeheader()
    w.writerows(sorted(dados.values(), key=lambda x: x["cod_ibge"]))
print("ok", len(dados), "municípios;",
      ", ".join(f"{c}={sum(1 for d in dados.values() if d.get(c) == 1)}" for c in cols[3:]))
