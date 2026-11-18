"""Consulta o TabNet (SIM/DataSUS): óbitos de MULHERES por AGRESSÃO (X85-Y09).

Uso:
  python sim_tabnet.py [opções]

Opções:
  --def ARQ        arquivo .def do TabNet (padrão: ext10uf = por UF; ext10br = por município)
  --linha VAR      variável da linha (padrão: Unidade_da_Federação; ex.: Município, Escolaridade,
                   Cor/raça, Local_ocorrência, Faixa_Etária)
  --coluna VAR     variável da coluna (padrão: Ano_do_Óbito; use "nenhuma" para não ter coluna)
  --anos 15-25     intervalo de anos (dois dígitos)
  --por residencia|ocorrencia   (padrão: ocorrencia)
  --filtro VAR=VAL[,VAL]       filtros extras, pelo NOME do item (ex.: --filtro "Local_ocorrência=Domicílio")

Exemplos:
  python sim_tabnet.py                                       # UF x ano, 2015-2025
  python sim_tabnet.py --linha Escolaridade --anos 21-24
  python sim_tabnet.py --def ext10br --linha Município --coluna nenhuma --anos 21-24 --por residencia
  python sim_tabnet.py --def ext10br --linha Município --coluna nenhuma --anos 21-24 --por residencia \
      --filtro "Local_ocorrência=Domicílio"

Saída: CSV ";" do TabNet. O ano mais recente costuma ser preliminar.
O formulário é lido do próprio TabNet, então os códigos das categorias não ficam fixos no script.
"""
import argparse
import html
import re
import sys
import urllib.parse
import urllib.request

sys.stdout.reconfigure(encoding="utf-8")
BASE = "http://tabnet.datasus.gov.br/cgi"

ap = argparse.ArgumentParser()
ap.add_argument("--def", dest="deff", default="ext10uf")
ap.add_argument("--linha", default="Unidade_da_Federação")
ap.add_argument("--coluna", default="Ano_do_Óbito")
ap.add_argument("--anos", default="15-25")
ap.add_argument("--por", default="ocorrencia", choices=["ocorrencia", "residencia"])
ap.add_argument("--filtro", action="append", default=[])
a = ap.parse_args()


def abrir(url, dados=None):
    req = urllib.request.Request(url, data=dados, headers={"Content-Type": "application/x-www-form-urlencoded"})
    return urllib.request.urlopen(req, timeout=300).read().decode("latin-1")


form = abrir(f"{BASE}/deftohtm.exe?sim/cnv/{a.deff}.def")


def opcoes(nome_select):
    m = re.search(rf'NAME="{re.escape(nome_select)}"[^>]*>(.*?)</SELECT>', form, re.S | re.I)
    if not m:
        sys.exit(f"Seleção {nome_select} não existe em {a.deff}")
    return [(v, html.unescape(t).strip()) for v, t in re.findall(r'OPTION VALUE="([^"]*)"[^>]*>([^<\r\n]*)', m.group(1), re.I)]


def norm(s):
    return html.unescape(s).replace(" ", "_").lower()


selects = re.findall(r'<SELECT[^>]*NAME="(S[^"]+)"', form, re.I)
arquivos = {t: v for v, t in opcoes("Arquivos")}
ini, fim = (int(x) for x in a.anos.split("-"))
anos = [arquivos[str(2000 + y)] for y in range(ini, fim + 1)]

filtros = {s: ["TODAS_AS_CATEGORIAS__"] for s in selects}


def codigos(sel, rotulos):
    ops = opcoes(sel)
    out = []
    for rot in rotulos:
        achou = [v for v, t in ops if norm(t) == norm(rot) or t.split("   ")[0].strip() == rot]
        if not achou:
            sys.exit(f"Item '{rot}' não encontrado em {sel}: {[t for _, t in ops][:30]}")
        out.append(achou[0])
    return out


filtros["SSexo"] = codigos("SSexo", ["Fem"])
filtros["SGrupo_CID10"] = codigos("SGrupo_CID10", ["Agressões"])
for f in a.filtro:
    var, vals = f.split("=", 1)
    filtros["S" + var.replace(" ", "_")] = codigos("S" + var.replace(" ", "_"), vals.split(","))

campos = [("Linha", a.linha.replace(" ", "_")),
          ("Coluna", "--Não-Ativa--" if a.coluna == "nenhuma" else a.coluna.replace(" ", "_")),
          ("Incremento", "Óbitos_p/Residênc" if a.por == "residencia" else "Óbitos_p/Ocorrênc")]
campos += [("Arquivos", x) for x in anos]
for s, vals in filtros.items():
    campos += [(s, v) for v in vals]
campos += [("formato", "prn"), ("mostre", "Mostra")]

pagina = abrir(f"{BASE}/tabcgi.exe?sim/cnv/{a.deff}.def",
               urllib.parse.urlencode(campos, encoding="latin-1").encode())
m = re.search(r"<PRE>(.*?)</PRE>", pagina, re.S | re.I)
if not m:
    sys.exit("Resposta inesperada do TabNet:\n" + re.sub(r"<[^>]+>", " ", pagina)[:1500])
texto = html.unescape(re.sub(r"<[^>]+>", "", m.group(1)))
print("\n".join(l for l in texto.splitlines() if l.strip() and l.strip() != "&"))
