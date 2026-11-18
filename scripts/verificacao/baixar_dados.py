"""Baixa as bases brutas usadas na verificação de discrepâncias.

Uso: python baixar_dados.py [pasta_destino]   (padrão: dados/brutos)

Cria:
  <destino>/sinesp/bancovde-AAAA.xlsx   (Sinesp VDE, MJSP, 2015-2026, ~25 MB cada)
  <destino>/fbsp/anuario-2025.xlsx, anuario-2026.xlsx
  <destino>/fbsp/retrato-2026.pdf
  <destino>/ibge/Base_MUNIC_2023.xlsx   (MUNIC 2023, ~23 MB)
"""
import os
import sys
import urllib.request
import zipfile

DEST = sys.argv[1] if len(sys.argv) > 1 else os.path.join("dados", "brutos")

SINESP = ("https://www.gov.br/mj/pt-br/assuntos/sua-seguranca/seguranca-publica/estatistica/"
          "download/dnsp-base-de-dados/bancovde-{ano}.xlsx/@@download/file")
FBSP = {
    "anuario-2025.xlsx": "https://forumseguranca.org.br/wp-content/uploads/2025/09/anuario-2025.xlsx",
    "anuario-2026.xlsx": "https://forumseguranca.org.br/wp-content/uploads/2026/07/anuario-2026.xlsx",
    "retrato-2026.pdf": "https://assets-dossies-ipg-v2.nyc3.digitaloceanspaces.com/sites/3/2026/03/nota-tecnica-di-mulher-FBSP-2026.pdf",
}


def baixar(url, caminho, tentativas=3):
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    for i in range(1, tentativas + 1):
        urllib.request.urlretrieve(url, caminho)
        # Downloads grandes do gov.br às vezes chegam truncados: valida o .xlsx.
        if not caminho.endswith(".xlsx") or zipfile.is_zipfile(caminho):
            print("ok ", caminho, os.path.getsize(caminho))
            return
        print(f"arquivo corrompido, tentativa {i}/{tentativas}: {caminho}")
    raise RuntimeError(f"falha ao baixar {url}")


for ano in range(2015, 2027):
    baixar(SINESP.format(ano=ano), os.path.join(DEST, "sinesp", f"bancovde-{ano}.xlsx"))
for nome, url in FBSP.items():
    baixar(url, os.path.join(DEST, "fbsp", nome))
baixar("https://ftp.ibge.gov.br/Perfil_Municipios/2023/Base_de_Dados/Base_MUNIC_2023.xlsx",
       os.path.join(DEST, "ibge", "Base_MUNIC_2023.xlsx"))
