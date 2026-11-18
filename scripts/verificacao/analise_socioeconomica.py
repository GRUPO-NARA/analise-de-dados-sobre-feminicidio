"""Cruza feminicídios / homicídios de mulheres com indicadores socioeconômicos municipais.

Uso:
  python analise_socioeconomica.py <pasta_entrada> <pasta_saida>

<pasta_entrada> deve conter:
  sinesp_mun_2021.csv ... sinesp_mun_2025.csv   (sinesp_municipios.py)
  ibge_municipios.csv                             (ibge_indicadores.py)
  sim_mun_total.csv      SIM, agressões contra mulheres por município de residência, 2021-2024
  sim_mun_domicilio.csv  idem, só óbitos ocorridos no domicílio (proxy de feminicídio do Atlas da Violência)
                         (ambos: sim_tabnet.py --def ext10br --linha Município --coluna nenhuma --anos 21-24 --por residencia [--filtro "Local_ocorrência=Domicílio"])
  munic_rede.csv         opcional: rede de proteção da MUNIC 2023 (munic_rede_protecao.py). Se existir,
                         gera rede_por_porte.csv e acrescenta os modelos com DEAM, casa-abrigo, CEAM e órgão de políticas.

Desfechos (taxas anuais por 100 mil mulheres):
  fem      feminicídios registrados pela polícia (Sinesp, 2021-2025)
  hom_pol  homicídios de mulheres registrados pela polícia = feminicídio + homicídio doloso fem. (Sinesp, 2021-2025)
  sim      óbitos de mulheres por agressão (SIM/saúde, 2021-2024)
  sim_dom  idem, ocorridos no domicílio (SIM, 2021-2024)
  prop_fem % dos homicídios de mulheres (polícia) classificados como feminicídio

Saídas em <pasta_saida>: base_municipios.csv, quintis.csv, porte.csv, regiao.csv, uf.csv, modelos.txt
"""
import os
import re
import sys
import unicodedata

import numpy as np
import pandas as pd

# Sem scipy/statsmodels de propósito: só numpy + pandas (ambientes com controle de aplicativo
# bloqueiam algumas DLLs do scipy). O modelo é um GLM quasi-Poisson ajustado por IRLS.


def spearman(x, y, perm=5000, seed=1):
    """rho de Spearman e p-valor bilateral por permutação."""
    rx, ry = pd.Series(x).rank().to_numpy(), pd.Series(y).rank().to_numpy()
    rho = np.corrcoef(rx, ry)[0, 1]
    rng = np.random.default_rng(seed)
    nulos = np.array([np.corrcoef(rx, rng.permutation(ry))[0, 1] for _ in range(perm)])
    return rho, (np.sum(np.abs(nulos) >= abs(rho)) + 1) / (perm + 1)


def quasi_poisson(y, X, exposicao, iters=100):
    """GLM Poisson com offset log(exposição), IRLS; erros-padrão escalados pela sobredispersão
    (phi = qui-quadrado de Pearson / gl). Retorna coeficientes, erros-padrão e phi."""
    y, X, off = np.asarray(y, float), np.asarray(X, float), np.log(np.asarray(exposicao, float))
    beta = np.zeros(X.shape[1]); beta[0] = np.log(y.sum() / np.exp(off).sum())
    for _ in range(iters):
        mu = np.exp(X @ beta + off)
        z = X @ beta + (y - mu) / mu
        XtW = X.T * mu
        novo = np.linalg.solve(XtW @ X, XtW @ z)
        if np.max(np.abs(novo - beta)) < 1e-9:
            beta = novo
            break
        beta = novo
    mu = np.exp(X @ beta + off)
    phi = np.sum((y - mu) ** 2 / mu) / (len(y) - X.shape[1])
    se = np.sqrt(np.diag(np.linalg.inv((X.T * mu) @ X)) * phi)
    return beta, se, phi


def p_normal(z):
    from math import erfc, sqrt
    return erfc(abs(z) / sqrt(2))

ENT, SAI = sys.argv[1], sys.argv[2]
os.makedirs(SAI, exist_ok=True)
ANOS_SINESP, ANOS_SIM = 5, 4
REGIAO = {"1": "Norte", "2": "Nordeste", "3": "Sudeste", "4": "Sul", "5": "Centro-Oeste"}


def norm(s):
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().upper()
    s = re.sub(r"[-'`´]", " ", s)
    s = re.sub(r"\b(D|DO|DA|DE|DOS|DAS)\b", " ", s)
    return re.sub(r"\s+", "", s)


# ---------- IBGE ----------
ibge = pd.read_csv(os.path.join(ENT, "ibge_municipios.csv"), sep=";", dtype={"cod_ibge": str})
ibge["cod6"] = ibge.cod_ibge.str[:6]
ibge["regiao"] = ibge.cod_ibge.str[0].map(REGIAO)
ibge["chave"] = ibge.uf + "|" + ibge.municipio.map(norm)

# ---------- Sinesp ----------
sin = pd.concat(pd.read_csv(os.path.join(ENT, f"sinesp_mun_{a}.csv"), sep=";") for a in range(2021, 2026))
sin = sin[sin.ano.between(2021, 2025)]
sin = sin.groupby(["uf", "municipio"], as_index=False)[["feminicidio", "homicidio_doloso_fem"]].sum()
sin["chave"] = sin.uf + "|" + sin.municipio.map(norm)
# Grafias alternativas comuns (Sinesp x IBGE)
APELIDOS = {"MA|ITAPECURUMIRIM": "MA|ITAPECURUMIRIM", "PB|SAODOMINGOSPOMBAL": "PB|SAODOMINGOS",
            "RN|AUGUSTOSEVERO": "RN|CAMPOGRANDE", "PA|ELDORADOCARAJAS": "PA|ELDORADOCARAJAS",
            "TO|SAOVALERIONATIVIDADE": "TO|SAOVALERIO", "MT|SANTOANTONIOLEVERGER": "MT|SANTOANTONIOLEVERGER"}
sin["chave"] = sin.chave.replace(APELIDOS)
sem_par = sin[~sin.chave.isin(ibge.chave)]
rel = [f"Sinesp: {len(sin)} municípios; sem correspondência no IBGE: {len(sem_par)} "
       f"({int(sem_par.feminicidio.sum())} de {int(sin.feminicidio.sum())} feminicídios)"]
rel += ["  " + ", ".join(f"{r.uf}/{r.municipio}({int(r.feminicidio)})"
                         for r in sem_par.sort_values("feminicidio", ascending=False).head(25).itertuples())]
sin = sin.groupby("chave", as_index=False)[["feminicidio", "homicidio_doloso_fem"]].sum()

# ---------- SIM ----------
def le_sim(arq, col):
    df = pd.read_csv(os.path.join(ENT, arq), sep=";", encoding="utf-8-sig")
    df = df[df.iloc[:, 0].str.match(r"^\d{6} ")]
    return pd.DataFrame({"cod6": df.iloc[:, 0].str[:6], col: pd.to_numeric(df.iloc[:, 1], errors="coerce")})


sim = le_sim("sim_mun_total.csv", "sim_obitos").merge(le_sim("sim_mun_domicilio.csv", "sim_dom_obitos"), on="cod6", how="left")

# ---------- Base ----------
b = ibge.merge(sin, on="chave", how="left").merge(sim, on="cod6", how="left")
for c in ["feminicidio", "homicidio_doloso_fem", "sim_obitos", "sim_dom_obitos"]:
    b[c] = b[c].fillna(0)
b["hom_pol"] = b.feminicidio + b.homicidio_doloso_fem
b = b[b.pop_fem > 0].copy()
# Rede de proteção (MUNIC 2023), opcional
ARQ_MUNIC = os.path.join(ENT, "munic_rede.csv")
TEM_MUNIC = os.path.exists(ARQ_MUNIC)
REDE = ["deam", "casa_abrigo", "ceam", "algum_servico", "organismo_mulher", "plano_mulher", "conselho_mulher"]
if TEM_MUNIC:
    munic = pd.read_csv(ARQ_MUNIC, sep=";", dtype={"cod_ibge": str})
    b = b.merge(munic[["cod_ibge", *REDE]], on="cod_ibge", how="left")
b["exp_sinesp"] = b.pop_fem * ANOS_SINESP / 1e5
b["exp_sim"] = b.pop_fem * ANOS_SIM / 1e5
b["porte"] = pd.cut(b.pop_total, [0, 20e3, 50e3, 100e3, 500e3, 1e9],
                    labels=["até 20 mil", "20-50 mil", "50-100 mil", "100-500 mil", "500 mil+"])
b.to_csv(os.path.join(SAI, "base_municipios.csv"), sep=";", index=False)
rel.append(f"Base final: {len(b)} municípios, {int(b.feminicidio.sum())} feminicídios (Sinesp 2021-2025), "
           f"{int(b.hom_pol.sum())} homicídios de mulheres (polícia), {int(b.sim_obitos.sum())} óbitos SIM 2021-2024 "
           f"({int(b.sim_dom_obitos.sum())} no domicílio)")


def taxas(g):
    return pd.Series({
        "municipios": len(g),
        "mulheres_mil": round(g.pop_fem.sum() / 1e3),
        "feminicidios": int(g.feminicidio.sum()),
        "fem": round(g.feminicidio.sum() / g.exp_sinesp.sum(), 2),
        "hom_pol": round(g.hom_pol.sum() / g.exp_sinesp.sum(), 2),
        "sim": round(g.sim_obitos.sum() / g.exp_sim.sum(), 2),
        "sim_dom": round(g.sim_dom_obitos.sum() / g.exp_sim.sum(), 2),
        "prop_fem": round(100 * g.feminicidio.sum() / g.hom_pol.sum(), 1) if g.hom_pol.sum() else np.nan,
    })


INDIC = {"renda_pc_mediana": "Renda domiciliar per capita mediana (R$)",
         "pct_ate_meio_sm": "% com renda per capita até 1/2 SM",
         "pct_fem_sem_fund": "% mulheres 18+ sem fundamental completo",
         "alfabetizacao_fem": "Alfabetização feminina 15+ (%)",
         "pib_pc": "PIB per capita (R$)",
         "pct_rural": "% população rural"}

# Quintis ponderados pela população feminina (cada quintil ~ 20% das mulheres)
linhas = []
for col, nome in INDIC.items():
    d = b.dropna(subset=[col]).sort_values(col)
    acum = d.pop_fem.cumsum() / d.pop_fem.sum()
    d["q"] = np.minimum((acum * 5).apply(np.ceil).astype(int), 5).clip(lower=1)
    for q, g in d.groupby("q"):
        linhas.append({"indicador": nome, "quintil": f"Q{q}", "faixa": f"{g[col].min():.1f} a {g[col].max():.1f}", **taxas(g)})
quint = pd.DataFrame(linhas)
quint.to_csv(os.path.join(SAI, "quintis.csv"), sep=";", index=False)

porte = b.groupby("porte", observed=True).apply(taxas, include_groups=False).reset_index()
porte.to_csv(os.path.join(SAI, "porte.csv"), sep=";", index=False)
reg = b.groupby("regiao").apply(taxas, include_groups=False).reset_index()
reg.to_csv(os.path.join(SAI, "regiao.csv"), sep=";", index=False)


# ---------- UF ----------
def ponder(g, col, peso="pop_total"):
    g = g.dropna(subset=[col])
    return np.average(g[col], weights=g[peso])


uf = b.groupby("uf").apply(lambda g: pd.concat([taxas(g), pd.Series({
    "renda_mediana_pond": round(ponder(g, "renda_pc_mediana"), 0),
    "pct_ate_meio_sm": round(ponder(g, "pct_ate_meio_sm"), 1),
    "pct_fem_sem_fund": round(ponder(g, "pct_fem_sem_fund", "pop_fem"), 1),
})]), include_groups=False).reset_index()
uf.to_csv(os.path.join(SAI, "uf.csv"), sep=";", index=False)

# ---------- Modelos ----------
out = ["\n".join(rel), ""]
out.append("Correlação de Spearman entre UFs (n=27)")
for y in ["fem", "hom_pol", "sim", "sim_dom", "prop_fem"]:
    r = []
    for x in ["renda_mediana_pond", "pct_ate_meio_sm", "pct_fem_sem_fund"]:
        rho, p = spearman(uf[x], uf[y])
        r.append(f"{x}: rho={rho:+.2f} (p={p:.3f})")
    out.append(f"  {y:8s} " + " | ".join(r))

m = b.dropna(subset=["renda_pc_mediana", "pct_fem_sem_fund", "pct_rural"]).copy()
m["z_log_renda"] = (np.log(m.renda_pc_mediana) - np.log(m.renda_pc_mediana).mean()) / np.log(m.renda_pc_mediana).std()
for c in ["pct_fem_sem_fund", "pct_rural"]:
    m["z_" + c] = (m[c] - m[c].mean()) / m[c].std()
m["z_log_pop"] = (np.log(m.pop_total) - np.log(m.pop_total).mean()) / np.log(m.pop_total).std()
X_BASE = ["z_log_renda", "z_pct_fem_sem_fund", "z_pct_rural", "z_log_pop"]


def ajusta(y, exposicao, efeito_uf, extras=(), dados=None):
    d = m if dados is None else dados
    mostrar = X_BASE + list(extras)
    X = d[mostrar].astype(float).copy()
    if efeito_uf:
        X = X.join(pd.get_dummies(d.uf, prefix="uf", drop_first=True, dtype=float))
    X.insert(0, "const", 1.0)
    beta, se, phi = quasi_poisson(d[y], X, d[exposicao])
    res = [f"    (n={len(d)}, sobredispersão phi={phi:.2f})"]
    for i, v in enumerate(X.columns):
        if v in mostrar:
            res.append(f"    {v:20s} IRR={np.exp(beta[i]):.2f} (IC95% {np.exp(beta[i] - 1.96 * se[i]):.2f}-"
                       f"{np.exp(beta[i] + 1.96 * se[i]):.2f}) p={p_normal(beta[i] / se[i]):.3f}")
    return res


out.append("\nGLM quasi-Poisson por município, offset = mulheres x anos. IRR por +1 desvio-padrão do indicador.")
out.append("(log renda mediana, % mulheres sem fundamental, % rural, log população)")
for y, ex, nome in [("feminicidio", "exp_sinesp", "Feminicídio (Sinesp)"),
                    ("hom_pol", "exp_sinesp", "Homicídio de mulheres (polícia)"),
                    ("sim_obitos", "exp_sim", "Óbitos por agressão (SIM)"),
                    ("sim_dom_obitos", "exp_sim", "Óbitos por agressão no domicílio (SIM)")]:
    for fe in (False, True):
        out.append(f"  {nome} - {'COM efeito fixo de UF' if fe else 'sem efeito fixo de UF'}")
        out += ajusta(y, ex, fe)

if TEM_MUNIC:
    # Taxas com x sem cada serviço, dentro de cada porte (o porte confunde: serviços ficam nas cidades maiores)
    linhas = []
    for s in REDE:
        for porte, g in b.dropna(subset=[s]).groupby("porte", observed=True):
            for tem, gg in g.groupby(s):
                linhas.append({"servico": s, "porte": porte, "tem": int(tem), **taxas(gg)})
    pd.DataFrame(linhas).to_csv(os.path.join(SAI, "rede_por_porte.csv"), sep=";", index=False)

    SERV = ["deam", "casa_abrigo", "ceam", "organismo_mulher"]
    mm = m.dropna(subset=SERV)
    out.append("\nREDE DE PROTEÇÃO (MUNIC 2023): IRR de ter o serviço (1 x 0), controlando renda, escolaridade,")
    out.append("% rural, porte e UF. Atenção: associação transversal; serviços são instalados onde há mais casos.")
    for y, ex, nome in [("feminicidio", "exp_sinesp", "Feminicídio (Sinesp)"),
                        ("hom_pol", "exp_sinesp", "Homicídio de mulheres (polícia)"),
                        ("sim_obitos", "exp_sim", "Óbitos por agressão (SIM)"),
                        ("sim_dom_obitos", "exp_sim", "Óbitos por agressão no domicílio (SIM)")]:
        out.append(f"  {nome} - COM efeito fixo de UF")
        out += ajusta(y, ex, True, SERV, mm)
    # Proporção registrada como feminicídio: feminicídios com exposição = homicídios de mulheres (polícia)
    mp = mm[mm.hom_pol > 0]
    out.append("  % dos homicídios de mulheres registrados como feminicídio (exposição = homicídios) - COM efeito fixo de UF")
    out += ajusta("feminicidio", "hom_pol", True, SERV, mp)

with open(os.path.join(SAI, "modelos.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(out))
print("\n".join(out))
