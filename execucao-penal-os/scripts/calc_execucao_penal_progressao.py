#!/usr/bin/env python3
"""calc_execucao_penal_progressao.py — fração e data da progressão (LEP 112) e do livramento (CP 83).

Conta da camada C do Execução Penal OS (PLAYBOOK-CLAUDE-v2, cap. 02 §2.10). A fração sai da
redação vigente na DATA DO FATO (context/REDACOES-POR-DATA.md), comparada com cada redação posterior:
a posterior mais benéfica entra como cenário (CF 5º XL; CP 2º parágrafo único) e, se já revogada, como
lei intermediária 🟡; a posterior mais grave não retroage. Hediondo: Lei 8.072 art. 2º (vedação até
28/03/2007, com a Súmula 471/STJ; 2/5 e 3/5 de 29/03/2007 a 22/01/2020). Reincidente não específico em
hediondo: inciso literal × patamar do primário (Temas 1.084 e 1.196/STJ), em dois cenários.

Dias exigidos: N = pena em dias × fração. Progressão ("ao menos"): fração de dia em dois cenários,
desprezada (CP 11) ou dia inteiro seguinte. Livramento ("mais de"): primeiro dia acima, piso + 1.
Data: data-base + (N − 1) dias (CP 10).

USO:
    python3 calc_execucao_penal_progressao.py --entrada caso.json
    python3 calc_execucao_penal_progressao.py --versao

Saída: JSON em stdout. Exit 0 = calculado (um único número por benefício); 2 = entrada inválida;
3 = fórmula aberta (mais de um cenário, dado ausente ou caso sem inciso aplicável).
Só biblioteca padrão, sem rede.
"""

import argparse
import datetime as dt
import json
import sys
from decimal import ROUND_HALF_UP, Decimal
from fractions import Fraction as Fr

VERSAO = "0.1.0"
SCRIPT = "calc_execucao_penal_progressao.py"
EXIT_OK, EXIT_ENTRADA, EXIT_FORMULA = 0, 2, 3
R = "context/REDACOES-POR-DATA.md"
D = dt.date

F_CP10 = f"{R}:743 (CP 10: dia do começo incluído)"
F_CP11 = f"{R}:749 (CP 11: desprezam-se as frações de dia)"
F_RETRO = f"{R}:725 (CF 5º XL); context/fontes-cep2/lei-7209-1984.md:46 (CP 2º parágrafo único)"
F_S471 = "context/fontes-stj/sumulas-stj-execucao-penal.md:37 (Súmula 471/STJ)"
F_8072_VED = f"{R}:356 (Lei 8.072 art. 2º § 1º original: regime integralmente fechado)"
F_T1084 = "context/fontes-stj/jurisprudencia-verificada.md:28,31 (Tema 1.084/STJ)"
F_T1196 = "context/fontes-stj/jurisprudencia-verificada.md:44,47 (Tema 1.196/STJ)"
F_GEST = {1: f"{R}:43 (LEP 112 § 3º III, 1/8, desde 2018-12-20)"}

# Redações por intervalo [inicio, fim] (fim None = aberto na captura).
VERSOES = [
    ("lep-1984", D(1985, 1, 13), D(2003, 12, 1)),
    ("lep-2003", D(2003, 12, 2), D(2018, 12, 19)),
    ("lep-2018", D(2018, 12, 20), D(2020, 1, 22)),
    ("lep-2020", D(2020, 1, 23), D(2024, 10, 9)),
    ("lep-2024", D(2024, 10, 10), D(2026, 3, 24)),
    ("lep-15358", D(2026, 3, 25), D(2026, 5, 7)),
    ("lep-15402", D(2026, 5, 8), None),
]
LINHA_SEXTO = {"lep-1984": 15, "lep-2003": 27, "lep-2018": 37, "lep-15402": 224}
PCT = {  # (inciso, percentual, linha) nas redações percentuais
    "lep-2020": {"I": (16, 69), "II": (20, 70), "III": (25, 71), "IV": (30, 72), "V": (40, 73),
                 "VIa": (50, 75), "VIb": (50, 76), "VIc": (50, 77), "VII": (60, 78), "VIII": (70, 79)},
    "lep-15358": {"I": (16, 193), "II": (20, 194), "III": (25, 195), "IV": (30, 196), "V": (70, 197),
                  "VIa": (75, 199), "VIb": (75, 200), "VIc": (75, 201), "VId": (75, 202), "VII": (80, 203),
                  "VIII": (85, 204)},
    "lep-15402": {"I": (25, 225), "II": (30, 226), "III": (20, 227), "IV": (30, 228), "V": (70, 229),
                  "VIa": (75, 231), "VIb": (75, 232), "VIc": (75, 233), "VId": (75, 234), "VII": (80, 236),
                  "VIII": (85, 237)},
}
PCT["lep-2024"] = dict(PCT["lep-2020"], VIA=(55, 170))

# Livramento (CP 83)
CP83_V_INI = D(1990, 7, 26)
CP83_V_TP = D(2016, 11, 21)
VED = [  # (rótulo, início, linha, condição)
    ("LEP 112 VI a: hediondo com resultado morte, primário", D(2020, 1, 23), 314, "morte_primario"),
    ("LEP 112 VIII: reincidente em hediondo com resultado morte", D(2020, 1, 23), 338, "morte_reincidente"),
    ("LEP 112 VI-A: feminicídio, primário (2024-10-10 a 2026-03-24)", D(2024, 10, 10), 266, "feminicidio"),
    ("LEP 112 VI b: comando de organização criminosa ultraviolenta", D(2026, 3, 25), 326, "orcrim"),
    ("LEP 112 VI d: feminicídio, primário", D(2026, 3, 25), 332, "feminicidio"),
]

PERFIS = ("primario", "reincidente", "reincidente_especifico", "reincidente_nao_especifico")
BENEFICIOS = ("progressao", "livramento", "ambos")
CAMPOS = {
    "data_fato": {"tipo": "data", "obrigatorio": "sim", "valores": "AAAA-MM-DD (âncora da fração)"},
    "pena_dias": {"tipo": "inteiro", "obrigatorio": "sim", "valores": "base da fração, em dias"},
    "base_da_fracao": {"tipo": "enum", "obrigatorio": "nao", "valores": "pena_total|pena_remanescente"},
    "perfil": {"tipo": "enum", "obrigatorio": "sim",
               "valores": "primario|reincidente|reincidente_especifico|reincidente_nao_especifico"},
    "hediondo": {"tipo": "bool", "obrigatorio": "sim", "valores": "hediondo ou equiparado na data do fato"},
    "violencia_grave_ameaca": {"tipo": "bool", "obrigatorio": "condicional", "valores": "hediondo=false"},
    "resultado_morte": {"tipo": "bool", "obrigatorio": "nao", "valores": "padrão falso"},
    "titulo_xii_cp": {"tipo": "bool", "obrigatorio": "nao", "valores": "crime do Título XII da Parte Especial"},
    "comando_orcrim": {"tipo": "bool", "obrigatorio": "nao", "valores": "LEP 112 VI b"},
    "milicia": {"tipo": "bool", "obrigatorio": "nao", "valores": "LEP 112 VI c"},
    "feminicidio": {"tipo": "bool", "obrigatorio": "nao", "valores": "LEP 112 VI-A e VI d"},
    "trafico_privilegiado": {"tipo": "bool", "obrigatorio": "nao", "valores": "LEP 112 § 5º"},
    "trafico_de_pessoas": {"tipo": "bool", "obrigatorio": "nao", "valores": "CP 83 V desde 2016-11-21"},
    "mulher_requisitos_par3": {"tipo": "bool", "obrigatorio": "nao", "valores": "LEP 112 § 3º, requisitos provados"},
    "bons_antecedentes": {"tipo": "bool", "obrigatorio": "nao", "valores": "CP 83 I"},
    "beneficio": {"tipo": "enum", "obrigatorio": "nao", "valores": "progressao|livramento|ambos"},
    "data_base": {"tipo": "data", "obrigatorio": "nao", "valores": "início da contagem; sem ela, só dias"},
}


class EntradaInvalida(Exception):
    pass


def build_parser():
    p = argparse.ArgumentParser(prog=SCRIPT, description="Progressão (LEP 112) e livramento (CP 83).")
    p.add_argument("--entrada", metavar="ARQUIVO", help="JSON de entrada; sem ele, lê a entrada padrão")
    p.add_argument("--versao", action="store_true", help="imprime a versão e sai")
    return p


def data(campo, v):
    if not isinstance(v, str):
        raise EntradaInvalida(f"{campo}: esperado texto AAAA-MM-DD")
    try:
        return dt.date.fromisoformat(v)
    except ValueError:
        raise EntradaInvalida(f"{campo}: data inválida '{v}'")


def flag(e, campo, padrao=False, obrigatorio=False):
    v = e.get(campo)
    if v is None:
        if obrigatorio:
            raise EntradaInvalida(f"{campo}: obrigatório (verdadeiro ou falso)")
        return padrao
    if not isinstance(v, bool):
        raise EntradaInvalida(f"{campo}: verdadeiro ou falso")
    return v


def pct_txt(f):
    if f.denominator not in (100, 50, 25, 20, 10, 5, 4, 2, 1):
        return f"{f.numerator}/{f.denominator}"
    q = (Decimal(f.numerator) / Decimal(f.denominator) * 100).quantize(Decimal("0.01"), ROUND_HALF_UP)
    s = f"{q:f}"
    return (s.rstrip("0").rstrip(".") if "." in s else s) + "%"


def fmt(x):
    """Fração em texto decimal (até 4 casas, ROUND_HALF_UP); inteiro sem casas."""
    if x.denominator == 1:
        return str(x.numerator)
    q = (Decimal(x.numerator) / Decimal(x.denominator)).quantize(Decimal("0.0001"), ROUND_HALF_UP)
    return f"{q:f}".rstrip("0").rstrip(".")


def versao_de(dia):
    for nome, ini, fim in VERSOES:
        if ini <= dia and (fim is None or dia <= fim):
            return nome
    raise EntradaInvalida("data_fato anterior a 13/01/1985 (fora da matriz capturada)")


def hed_regra(dia):
    """Regra da Lei 8.072 para hediondo vigente no dia."""
    if dia < D(1990, 7, 26):
        return "nenhuma"
    if dia <= D(2007, 3, 28):
        return "vedacao"
    if dia <= D(2020, 1, 22):
        return "fracoes"
    return "lep"


def regras_progressao(v, dia, c):
    """Lista de leituras [(fração, rótulo, fonte)] da progressão na redação v (dia = início ou fato)."""
    def p(inc):
        val, linha = PCT[v][inc]
        return Fr(val, 100), f"LEP 112 {inc.replace('VIa', 'VI a').replace('VIb', 'VI b').replace('VIc', 'VI c').replace('VId', 'VI d').replace('VIA', 'VI-A')} ({val}%)", f"{R}:{linha}"

    hed = c["hediondo"] and not (c["trafico_privilegiado"] and v not in ("lep-1984", "lep-2003", "lep-2018"))
    perfil = c["perfil"]
    out = []
    if v in ("lep-1984", "lep-2003", "lep-2018"):
        if hed and hed_regra(dia) == "vedacao":
            out.append((Fr(1, 6), "LEP 112 (1/6) pela Súmula 471/STJ; vedação original afastada (HC 82.959 e SV 26 🟡)",
                        f"{R}:{LINHA_SEXTO[v]}; {F_S471}; {F_8072_VED}",
                        "1990-07-26 a 2007-03-28 (Lei 8.072 art. 2º § 1º original)"))
        elif hed and hed_regra(dia) == "fracoes":
            linha = 378 if v == "lep-2003" else 384
            vig = "2007-03-29 a 2018-12-19" if v == "lep-2003" else "2018-12-20 a 2020-01-22"
            if perfil == "primario":
                out.append((Fr(2, 5), "Lei 8.072 art. 2º § 2º (2/5, primário)", f"{R}:{linha}", vig))
            else:
                # 3/5 literal; o patamar do primário de 2020 (Temas 1.084 e 1.196) entra pela redação
                # posterior lep-2020, como lei posterior mais benéfica
                out.append((Fr(3, 5), "Lei 8.072 art. 2º § 2º (3/5, reincidente)", f"{R}:{linha}", vig))
        else:
            out.append((Fr(1, 6), "LEP 112 (1/6)", f"{R}:{LINHA_SEXTO[v]}"))
        if c["mulher_par3"] and v == "lep-2018":
            out.append((Fr(1, 8), "LEP 112 § 3º III (1/8)", F_GEST[1]))
        return out

    especial = []
    if c["comando_orcrim"]:
        especial.append(p("VIb"))
    if c["milicia"]:
        especial.append(p("VIc"))
    if c["feminicidio"] and perfil == "primario":
        if v == "lep-2024":
            especial.append(p("VIA"))
        elif v in ("lep-15358", "lep-15402"):
            especial.append(p("VId"))
    if especial:
        out.extend(especial)
    elif hed:
        morte = c["resultado_morte"]
        if perfil == "primario":
            out.append(p("VIa" if morte else "V"))
        elif perfil == "reincidente_especifico":
            out.append(p("VIII" if morte else "VII"))
        else:  # reincidente_nao_especifico
            lit, lac = ("VIII", "VIa") if morte else ("VII", "V")
            out.append(p(lit))
            fr, rot, fonte = p(lac)
            out.append((fr, rot + " por lacuna (Temas 1.084/1.196 STJ) 🟡",
                        fonte + "; " + (F_T1196 if morte else F_T1084)))
    else:
        viol = c["violencia"]
        reinc = perfil != "primario"
        if v == "lep-15402":
            if not reinc and viol and not c["titulo_xii"]:
                out.append(p("I"))
            elif not reinc:
                out.append((Fr(1, 6), "LEP 112 caput (1/6)", f"{R}:224"))
            elif viol and not c["titulo_xii"]:
                fr, rot, fonte = p("II")
                out.append((fr, rot + " (IV com o mesmo percentual: sobreposição 🟡)", fonte + f"; {R}:228"))
            else:
                out.append(p("III"))
        else:
            out.append(p(("III" if viol else "I") if not reinc else ("IV" if viol else "II")))
    if c["mulher_par3"]:
        out.append((Fr(1, 8), "LEP 112 § 3º III (1/8)", F_GEST[1]))
    return out


def dias_progressao(pena, fr):
    x = pena * fr
    if x.denominator == 1:
        return [(int(x), "fração exata")]
    piso = x.numerator // x.denominator
    return [(piso, "fração de dia desprezada (CP 11) 🟡"), (piso + 1, "primeiro dia inteiro após a fração 🟡")]


def livramento(c, fato, pena, alertas):
    """Leituras [(fração, rótulo, fonte)] do livramento, ou (None, motivo) se vedado/fora."""
    for rot, ini, linha, cond in VED:
        if fato < ini:
            continue
        p = c["perfil"]
        bate = ((cond == "morte_primario" and c["hediondo"] and c["resultado_morte"] and p == "primario") or
                (cond == "morte_reincidente" and c["hediondo"] and c["resultado_morte"] and p != "primario") or
                (cond == "feminicidio" and c["feminicidio"] and p == "primario" and
                 (ini == D(2024, 10, 10) and fato <= D(2026, 3, 24) or ini == D(2026, 3, 25))) or
                (cond == "orcrim" and c["comando_orcrim"]))
        if bate:
            return None, f"vedado o livramento: {rot} ({R}:{linha}); fato posterior à vigência"
    if pena < 730:
        return None, "pena inferior a 2 anos: CP 83 caput exige pena igual ou superior a dois anos"
    if pena == 730:
        alertas.append("pena de 730 dias: 2 anos pelo calendário são 730 ou 731 dias; conferir a pena em anos")
    lista_v = c["hediondo"] or (c["trafico_de_pessoas"] and fato >= CP83_V_TP)
    if c["trafico_privilegiado"]:
        alertas.append("tráfico privilegiado: CP 83 V cita tráfico ilícito; enquadramento no V ou no I/II é 🟡")
    if lista_v and fato >= CP83_V_INI and not c["trafico_privilegiado"]:
        if c["perfil"] == "reincidente_especifico":
            return None, f"CP 83 V veda o livramento ao reincidente específico ({R}:{590 if fato >= CP83_V_TP else 584})"
        return [(Fr(2, 3), "CP 83 V (mais de 2/3)", f"{R}:{590 if fato >= CP83_V_TP else 584}")], None
    leituras = []
    if c["trafico_privilegiado"] and fato >= CP83_V_INI:
        leituras.append((Fr(2, 3), "CP 83 V (mais de 2/3) 🟡", f"{R}:{590 if fato >= CP83_V_TP else 584}"))
    if c["perfil"] == "primario":
        ba = c["bons_antecedentes"]
        if ba is False:
            return (leituras or None), ("primário sem bons antecedentes: fora do CP 83 I e do II; "
                                        "fonte da fração não capturada")
        if ba is None:
            alertas.append("bons antecedentes não informados: CP 83 I exige; sem eles, fração sem fonte")
        leituras.append((Fr(1, 3), "CP 83 I (mais de 1/3)", f"{R}:558"))
    else:
        leituras.append((Fr(1, 2), "CP 83 II (mais da metade)", f"{R}:559"))
    return leituras, None


def calcular(e):
    fato = data("data_fato", e.get("data_fato"))
    pena = e.get("pena_dias")
    if isinstance(pena, bool) or not isinstance(pena, int) or not 1 <= pena <= 36500:
        raise EntradaInvalida("pena_dias: inteiro de 1 a 36500")
    perfil = e.get("perfil")
    if perfil not in PERFIS:
        raise EntradaInvalida(f"perfil: um de {list(PERFIS)}")
    hed = flag(e, "hediondo", obrigatorio=True)
    if hed and perfil == "reincidente":
        raise EntradaInvalida("perfil: em hediondo, informar reincidente_especifico ou reincidente_nao_especifico")
    c = {"perfil": perfil, "hediondo": hed,
         "violencia": flag(e, "violencia_grave_ameaca", obrigatorio=not hed),
         "resultado_morte": flag(e, "resultado_morte"), "titulo_xii": flag(e, "titulo_xii_cp"),
         "comando_orcrim": flag(e, "comando_orcrim"), "milicia": flag(e, "milicia"),
         "feminicidio": flag(e, "feminicidio"), "trafico_privilegiado": flag(e, "trafico_privilegiado"),
         "trafico_de_pessoas": flag(e, "trafico_de_pessoas"), "mulher_par3": flag(e, "mulher_requisitos_par3")}
    ba = e.get("bons_antecedentes")
    if ba is not None and not isinstance(ba, bool):
        raise EntradaInvalida("bons_antecedentes: verdadeiro, falso ou ausente")
    c["bons_antecedentes"] = ba
    base_frac = e.get("base_da_fracao", "pena_total")
    if base_frac not in ("pena_total", "pena_remanescente"):
        raise EntradaInvalida("base_da_fracao: pena_total|pena_remanescente")
    benef = e.get("beneficio", "ambos")
    if benef not in BENEFICIOS:
        raise EntradaInvalida(f"beneficio: um de {list(BENEFICIOS)}")
    base = data("data_base", e["data_base"]) if e.get("data_base") else None

    alertas, res, abertos = [], {"data_fato": fato.isoformat(), "pena_dias": pena, "base_da_fracao": base_frac}, []
    if base_frac == "pena_remanescente":
        alertas.append("fração sobre a pena remanescente (falta grave: LEP 112 § 6º desde 23/01/2020; antes, REsp 1.184.597/RS, context/fontes-stj/jurisprudencia-verificada.md:205): data-base = data da falta")
    if c["comando_orcrim"] and fato >= D(2026, 3, 25):
        alertas.append("LEP 112 VI b desde 2026-03-25 exige organização criminosa ultraviolenta: conferir o título")

    if benef in ("progressao", "ambos"):
        v_fato = versao_de(fato)
        idx = [n for n, _, _ in VERSOES].index(v_fato)
        candidatos = []
        for i, (nome, ini, fim) in enumerate(VERSOES[idx:], idx):
            dia = fato if i == idx else ini
            for item in regras_progressao(nome, dia, c):
                fr, rot, fonte = item[:3]
                vig = item[3] if len(item) > 3 else f"{ini} a {fim or 'aberto'}"
                candidatos.append({"redacao": nome, "vigencia": vig, "fracao": fr,
                                   "rotulo": rot, "fonte": fonte, "da_data_do_fato": i == idx,
                                   "intermediaria": fim is not None and i != idx})
        fato_min = min(x["fracao"] for x in candidatos if x["da_data_do_fato"])
        aplicaveis = []
        for x in candidatos:
            if x["da_data_do_fato"]:
                x["papel"] = "lei da data do fato"
            elif x["fracao"] < fato_min:
                x["papel"] = "lei posterior mais benéfica" + (" — intermediária 🟡" if x["intermediaria"] else "")
                x["fonte"] += f"; {F_RETRO}"
            else:
                x["papel"] = "posterior, igual ou mais grave: não retroage"
            if not x["papel"].startswith("posterior, igual"):
                aplicaveis.append(x)
        # Fato de 29/03/2007 a 22/01/2020, reincidente não específico em hediondo: o STJ decidiu a retroação do
        # patamar do primário (Tema 1.084, 40%; com morte, Tema 1.196, 50%). A fração decidida é a aplicável e o
        # 3/5 da data do fato fica como comparação histórica (regra do plugin: skills/calculadora-progressao-e-
        # beneficios, item 2; templates/revisao-final-conferencias.md, Hediondez e frações).
        comparacao = []
        if c["hediondo"] and perfil == "reincidente_nao_especifico" and hed_regra(fato) == "fracoes":
            tema = ("Tema 1.196/STJ", F_T1196) if c["resultado_morte"] else ("Tema 1.084/STJ", F_T1084)
            decididas = [x for x in aplicaveis if "por lacuna" in x["rotulo"] and x["redacao"] in ("lep-2020", "lep-2024")]
            if decididas:
                for x in decididas:
                    x["papel"] = f"aplicável: retroação decidida pelo STJ ({tema[0]})"
                    x["rotulo"] = x["rotulo"].replace(" 🟡", "")
                for x in aplicaveis:
                    if x["da_data_do_fato"]:
                        x["papel"] = f"comparação histórica: afastada pelo STJ ({tema[0]})"
                        comparacao.append(x)
                aplicaveis = [x for x in aplicaveis if x not in comparacao]
                alertas.append(f"{tema[0]} ({tema[1]}): fração decidida aplicada; o percentual vem da redação de "
                               "2020, alterada em 25/03/2026 pela Lei 15.358, posterior e mais grave")
        cenarios = {}
        for x in aplicaveis:
            for n, leitura in dias_progressao(pena, x["fracao"]):
                cen = cenarios.setdefault((x["fracao"], n), {"fracao": pct_txt(x["fracao"]),
                                                             "conta": f"{pena} × {x['fracao']} = {fmt(pena * x['fracao'])}",
                                                             "dias_exigidos": n, "leitura_dia": leitura,
                                                             "fundamentos": []})
                igual = [f for f in cen["fundamentos"] if f["rotulo"] == x["rotulo"] and f["papel"] == x["papel"]]
                if igual:
                    igual[0]["vigencia"] += f"; {x['vigencia']}"
                    if x["fonte"] not in igual[0]["fonte"]:
                        igual[0]["fonte"] += f"; {x['fonte']}"
                else:
                    cen["fundamentos"].append({"rotulo": x["rotulo"], "papel": x["papel"], "fonte": x["fonte"],
                                               "vigencia": x["vigencia"]})
        lista = sorted(cenarios.values(), key=lambda z: z["dias_exigidos"])
        for cen in lista:
            cen["segunda_conta"] = f"{cen['dias_exigidos']} ÷ {pena} = " + str(
                (Decimal(cen["dias_exigidos"]) / Decimal(pena) * 100).quantize(Decimal("0.01"), ROUND_HALF_UP)) + "%"
            if base:
                alvo = base + dt.timedelta(days=cen["dias_exigidos"] - 1)
                cen["data"] = alvo.isoformat()
                cen["regra_data"] = f"data-base + ({cen['dias_exigidos']} − 1) dias; fonte {F_CP10}"
        res["progressao"] = {"cenarios": lista,
                             "comparacao_historica": [{"fracao": pct_txt(x["fracao"]), "rotulo": x["rotulo"],
                                                       "papel": x["papel"], "fonte": x["fonte"], "vigencia": x["vigencia"],
                                                       "dias": fmt(pena * x["fracao"])} for x in comparacao],
                             "redacoes_comparadas": [{k: (str(v) if isinstance(v, Fr) else v) for k, v in x.items()}
                                                     for x in candidatos]}
        if len(lista) > 1:
            abertos.append("progressão com mais de um cenário (lei posterior, lacuna ou fração de dia)")

    if benef in ("livramento", "ambos"):
        leituras, motivo = livramento(c, fato, pena, alertas)
        if motivo and not leituras:
            res["livramento"] = {"cabe": False if "vedado" in motivo or "inferior" in motivo else None,
                                 "motivo": motivo, "cenarios": []}
            if "vedado" not in motivo and "inferior" not in motivo:
                abertos.append("livramento: " + motivo)
        else:
            cens = []
            for fr, rot, fonte in leituras:
                x = pena * fr
                n = x.numerator // x.denominator + 1
                cen = {"fracao": f"mais de {fr.numerator}/{fr.denominator}", "conta": f"{pena} × {fr} = {fmt(x)}",
                       "dias_exigidos": n, "regra_dia": "primeiro dia acima da fração (piso + 1)",
                       "rotulo": rot, "fonte": fonte,
                       "segunda_conta": f"{n - 1} ≤ {fmt(x)} < {n}"}
                if base:
                    cen["data"] = (base + dt.timedelta(days=n - 1)).isoformat()
                    cen["regra_data"] = f"data-base + ({n} − 1) dias; fonte {F_CP10}"
                cens.append(cen)
            res["livramento"] = {"cabe": True, "cenarios": cens}
            if motivo:
                res["livramento"]["motivo"] = motivo
                abertos.append("livramento: " + motivo)
            if len(cens) > 1:
                abertos.append("livramento com mais de um cenário")
            if c["bons_antecedentes"] is None and any("CP 83 I" in z["rotulo"] for z in cens):
                abertos.append("livramento: bons antecedentes não informados (CP 83 I)")

    corpo = {"resultado": res, "alertas": alertas, "formula_aberta": None}
    if not base:
        alertas.append("sem data-base: só os dias exigidos; a data sai da data-base + (N − 1)")
    if abertos:
        corpo["formula_aberta"] = {"formula": "dias = pena × fração; data = data-base + (dias − 1)",
                                   "motivo": "; ".join(abertos)}
        return EXIT_FORMULA, corpo
    return EXIT_OK, corpo


def ler_entrada(args):
    try:
        if args.entrada:
            with open(args.entrada, encoding="utf-8") as fh:
                return json.load(fh)
        return json.load(sys.stdin)
    except (OSError, json.JSONDecodeError) as exc:
        raise EntradaInvalida(f"entrada: JSON ilegível ({exc.__class__.__name__}: {exc})")


def main(argv=None):
    args = build_parser().parse_args(argv)
    if args.versao:
        print(VERSAO)
        return EXIT_OK
    entrada = None
    try:
        entrada = ler_entrada(args)
        if not isinstance(entrada, dict):
            raise EntradaInvalida("a entrada deve ser um objeto JSON")
        e = {k: v for k, v in entrada.items() if not k.startswith("_")}
        extra = sorted(set(e) - set(CAMPOS))
        if extra:
            raise EntradaInvalida(f"campo(s) desconhecido(s): {extra}")
        codigo, corpo = calcular(e)
        saida = {"script": SCRIPT, "versao": VERSAO,
                 "status": "calculado" if codigo == EXIT_OK else "formula_aberta",
                 "parametros_usados": entrada}
        saida.update(corpo)
        saida["aviso"] = "Conta de apoio: requisito subjetivo, documentos e data-base ficam com o advogado."
        print(json.dumps(saida, ensure_ascii=False, indent=1))
        return codigo
    except EntradaInvalida as exc:
        print(json.dumps({"script": SCRIPT, "versao": VERSAO, "status": "entrada_invalida",
                          "detalhe": str(exc), "parametros_usados": entrada}, ensure_ascii=False, indent=1))
        return EXIT_ENTRADA
    except Exception as exc:  # nunca traceback
        print(json.dumps({"script": SCRIPT, "versao": VERSAO, "status": "entrada_invalida",
                          "detalhe": f"falha não prevista: {exc.__class__.__name__}: {exc}",
                          "parametros_usados": entrada}, ensure_ascii=False, indent=1))
        return EXIT_ENTRADA


if __name__ == "__main__":
    sys.exit(main())
