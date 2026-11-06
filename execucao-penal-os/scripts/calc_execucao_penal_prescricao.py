#!/usr/bin/env python3
"""calc_execucao_penal_prescricao.py — prescrição da pretensão executória (PPE) por título.

Conta da camada C do Execução Penal OS (PLAYBOOK-CLAUDE-v2, cap. 02 §2.10). Regras do context/:
CP 109 pela pena aplicada e pela redação da data do fato (VI: 2 anos até 05/05/2010, 3 anos desde
06/05/2010), CP 110 caput (+1/3 se reincidente reconhecido no título), CP 115 (metade; exceção da
violência sexual contra a mulher só para fato desde 04/07/2025), marco do CP 112 I pelo Tema 788/STF
(trânsito para ambas as partes se o trânsito para a acusação foi após 12/11/2020 e a pena não foi
declarada extinta; antes, trânsito para a acusação; 11 e 12/11/2020 em dois cenários), suspensão do
CP 116 parágrafo único, termo = marco + prazo − 1 dia (CP 10). Multa: só o prazo-base do CP 114;
o termo depende das causas da dívida ativa (CP 51), cuja fonte não está no context/.

USO:
    python3 calc_execucao_penal_prescricao.py --entrada caso.json
    python3 calc_execucao_penal_prescricao.py --versao

Saída: JSON em stdout. Exit 0 = calculado (um cenário); 2 = entrada inválida; 3 = fórmula aberta
(dado ausente, multa sem as fontes da dívida ativa ou mais de um cenário que muda o resultado).
Só biblioteca padrão, sem rede.
"""

import argparse
import calendar
import datetime as dt
import itertools
import json
import sys

VERSAO = "0.1.0"
SCRIPT = "calc_execucao_penal_prescricao.py"
EXIT_OK, EXIT_ENTRADA, EXIT_FORMULA = 0, 2, 3

R = "context/REDACOES-POR-DATA.md"
F_109 = {20: f"{R}:600 (CP 109 I)", 16: f"{R}:601 (CP 109 II)", 12: f"{R}:602 (CP 109 III)",
         8: f"{R}:603 (CP 109 IV)", 4: f"{R}:604 (CP 109 V)"}
F_109_VI_2 = f"{R}:605 (CP 109 VI, 2 anos, de 1985-01-13 a 2010-05-05)"
F_109_VI_3 = f"{R}:613 (CP 109 VI, 3 anos, desde 2010-05-06)"
F_110 = f"{R}:623 (CP 110 caput: aumenta de 1/3 se reincidente)"
F_115_ANT = f"{R}:672 (CP 115, redação anterior a 04/07/2025)"
F_115_ATU = f"{R}:678 (CP 115 com a exceção da Lei 15.160/2025, desde 04/07/2025)"
F_TESE = "context/fontes-stf/tema-788-stf.md:51 (Tema 788/STF, tese)"
F_MOD = "context/fontes-stf/tema-788-stf.md:75 (modulação: trânsito para a acusação após 12.11.2020)"
F_VOTO = "context/fontes-stf/tema-788-stf.md:97 (voto: antes de 11/11/20, literalidade do CP 112 I)"
F_CP10 = f"{R}:743 (CP 10: dia do começo incluído; calendário comum)"
F_116 = "context/codigo-penal-cep.md:559 (CP 116 parágrafo único: preso por outro motivo)"
F_114_ANT = f"{R}:656 (CP 114, redação anterior a 02/04/1996)"
F_114_I = f"{R}:663 (CP 114 I, desde 02/04/1996)"
F_114_II = f"{R}:664 (CP 114 II, desde 02/04/1996)"

VIG_109_VI_3 = dt.date(2010, 5, 6)
VIG_115_EXC = dt.date(2025, 7, 4)
VIG_114_NOVO = dt.date(1996, 4, 2)
CORTE_TEMA = dt.date(2020, 11, 12)
FRONTEIRA_TEMA = (dt.date(2020, 11, 11), dt.date(2020, 11, 12))

MULTAS = ("nenhuma", "unica", "cumulativa", "alternativa")
CAMPOS = {
    "data_fato": {"tipo": "data", "obrigatorio": "sim", "valores": "AAAA-MM-DD"},
    "pena": {"tipo": "objeto", "obrigatorio": "sim", "valores": "{anos, meses, dias} da pena aplicada"},
    "reincidente": {"tipo": "bool", "obrigatorio": "nao", "valores": "reconhecida no título; ausente = dois cenários"},
    "menor_21_no_fato": {"tipo": "bool", "obrigatorio": "nao", "valores": "ausente = dois cenários"},
    "maior_70_na_sentenca": {"tipo": "bool", "obrigatorio": "nao", "valores": "ausente = dois cenários"},
    "violencia_sexual_contra_mulher": {"tipo": "bool", "obrigatorio": "nao", "valores": "exceção do CP 115 desde 2025-07-04"},
    "transito_acusacao": {"tipo": "data", "obrigatorio": "nao", "valores": "certidão; sem ela, fórmula"},
    "transito_ambas": {"tipo": "data", "obrigatorio": "nao", "valores": "certidão; exigida no Tema 788"},
    "pena_declarada_extinta": {"tipo": "bool", "obrigatorio": "nao", "valores": "padrão falso"},
    "marco_manual": {"tipo": "objeto", "obrigatorio": "nao",
                     "valores": "{data, fundamento}: CP 112 I 2ª parte, 112 II ou 117; substitui o Tema 788"},
    "suspensoes": {"tipo": "lista", "obrigatorio": "nao", "valores": "[inicio, fim] preso por outro motivo (CP 116 p.ú.)"},
    "multa": {"tipo": "enum", "obrigatorio": "nao", "valores": "nenhuma|unica|cumulativa|alternativa"},
    "data_referencia": {"tipo": "data", "obrigatorio": "nao", "valores": "data da consulta"},
}


class EntradaInvalida(Exception):
    pass


def build_parser():
    p = argparse.ArgumentParser(prog=SCRIPT, description="Prescrição executória por título (Execução Penal OS).")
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


def booleano(campo, v):
    if v is not None and not isinstance(v, bool):
        raise EntradaInvalida(f"{campo}: verdadeiro, falso ou ausente")
    return v


def pena_ymd(v):
    if not isinstance(v, dict) or set(v) - {"anos", "meses", "dias"}:
        raise EntradaInvalida("pena: objeto {anos, meses, dias}")
    vals = []
    for k, lim in (("anos", 200), ("meses", 2400), ("dias", 36500)):
        x = v.get(k, 0)
        if isinstance(x, bool) or not isinstance(x, int) or not 0 <= x <= lim:
            raise EntradaInvalida(f"pena.{k}: inteiro de 0 a {lim}")
        vals.append(x)
    a, m, d = vals
    if a == m == d == 0:
        raise EntradaInvalida("pena: zero")
    return a + m // 12, m % 12, d


def acima(p, anos):
    a, m, d = p
    return a > anos or (a == anos and (m > 0 or d > 0))


def soma_meses(d, meses):
    a, m = divmod(d.month - 1 + meses, 12)
    ano, mes = d.year + a, m + 1
    ultimo = calendar.monthrange(ano, mes)[1]
    return dt.date(ano, mes, min(d.day, ultimo)), d.day > ultimo


def faixa_109(p, fato):
    """(anos de prazo, fonte) pela pena aplicada (CP 110 caput remete ao 109)."""
    if acima(p, 12):
        return 20, F_109[20]
    if acima(p, 8):
        return 16, F_109[16]
    if acima(p, 4):
        return 12, F_109[12]
    if acima(p, 2):
        return 8, F_109[8]
    if p[0] >= 1:
        return 4, F_109[4]
    return (3, F_109_VI_3) if fato >= VIG_109_VI_3 else (2, F_109_VI_2)


def marcos(e, alertas):
    """Lista de (rótulo, data, fonte) do marco da PPE; vazia = sem marco possível."""
    mm = e.get("marco_manual")
    if mm is not None:
        if not isinstance(mm, dict) or set(mm) - {"data", "fundamento"} or not mm.get("fundamento"):
            raise EntradaInvalida("marco_manual: {data, fundamento}")
        alertas.append("marco informado manualmente; o Tema 788 não foi aplicado: conferir o fundamento")
        return [("marco manual", data("marco_manual.data", mm.get("data")), str(mm["fundamento"]))], None
    if booleano("pena_declarada_extinta", e.get("pena_declarada_extinta")):
        return [], "pena declarada extinta pela prescrição: o Tema 788 não se aplica; conferir a decisão"
    if not e.get("transito_acusacao"):
        return [], "falta a certidão do trânsito em julgado para a acusação"
    ta = data("transito_acusacao", e["transito_acusacao"])
    tb = data("transito_ambas", e["transito_ambas"]) if e.get("transito_ambas") else None
    if tb is not None and tb < ta:
        raise EntradaInvalida("transito_ambas anterior ao transito_acusacao")
    if ta in FRONTEIRA_TEMA:
        if tb is None:
            return [], "trânsito para a acusação na fronteira de 11–12/11/2020 e sem o trânsito para ambas"
        alertas.append("fronteira de 11–12/11/2020: decisão (após 12.11.2020) e voto (a partir de 12/11/20) divergem")
        return [("regra anterior (trânsito para a acusação)", ta, F_VOTO),
                ("Tema 788 (trânsito para ambas as partes)", tb, f"{F_TESE}; {F_MOD}")], None
    if ta > CORTE_TEMA:
        if tb is None:
            return [], "Tema 788 aplicável: falta a certidão do trânsito em julgado para ambas as partes"
        return [("Tema 788 (trânsito para ambas as partes)", tb, f"{F_TESE}; {F_MOD}")], None
    return [("regra anterior (trânsito para a acusação)", ta, F_VOTO)], None


def suspensao(marco, termo0, lista):
    """Estende o termo pelos dias de prisão por outro motivo dentro do período (CP 116 p.ú.)."""
    termo, usados = termo0, 0
    for _ in range(50):
        dias = 0
        for ini, fim in lista:
            a, b = max(ini, marco), min(fim, termo)
            if a <= b:
                dias += (b - a).days + 1
        if dias == usados:
            break
        termo, usados = termo0 + dt.timedelta(days=dias), dias
    return termo, usados


def segunda_conta(marco, termo):
    total, cur = 0, marco
    while cur <= termo:
        ultimo = dt.date(cur.year, cur.month, calendar.monthrange(cur.year, cur.month)[1])
        fim = min(ultimo, termo)
        total += fim.day - cur.day + 1
        cur = fim + dt.timedelta(days=1)
    return total


def calcular(e):
    fato = data("data_fato", e.get("data_fato"))
    p = pena_ymd(e.get("pena"))
    alertas, memoria = [], []
    base, f_base = faixa_109(p, fato)
    memoria.append({"passo": "faixa do CP 109 pela pena aplicada", "valor": f"{base} anos",
                    "regra": f"pena {p[0]}a{p[1]}m{p[2]}d", "fonte": f_base})
    vs = booleano("violencia_sexual_contra_mulher", e.get("violencia_sexual_contra_mulher"))
    reinc = booleano("reincidente", e.get("reincidente"))
    m21 = booleano("menor_21_no_fato", e.get("menor_21_no_fato"))
    m70 = booleano("maior_70_na_sentenca", e.get("maior_70_na_sentenca"))

    def reducao_possivel(menor, maior):
        if not (menor or maior):
            return False
        if vs and fato >= VIG_115_EXC:
            return False
        return True

    op_reinc = [reinc] if reinc is not None else [False, True]
    op_red = []
    for menor in ([m21] if m21 is not None else [False, True]):
        for maior in ([m70] if m70 is not None else [False, True]):
            op_red.append(reducao_possivel(menor, maior))
    op_red = sorted(set(op_red))
    if vs and fato >= VIG_115_EXC and (m21 or m70):
        alertas.append("CP 115 com a exceção da Lei 15.160/2025: sem redução para crime com violência sexual "
                       "contra a mulher praticado desde 04/07/2025")
    elif vs and (m21 or m70):
        alertas.append("exceção do CP 115 (Lei 15.160/2025) é posterior ao fato e gravosa: não retroage")
    if reinc is None:
        alertas.append("reincidência não informada: cenários com e sem o +1/3 do CP 110")
    if m21 is None or m70 is None:
        alertas.append("idade no fato ou na sentença não informada: cenários com e sem a metade do CP 115")

    lista_susp = []
    for i, s in enumerate(e.get("suspensoes") or []):
        if not (isinstance(s, list) and len(s) == 2):
            raise EntradaInvalida(f"suspensoes[{i}]: [inicio, fim]")
        a, b = data(f"suspensoes[{i}][0]", s[0]), data(f"suspensoes[{i}][1]", s[1])
        if b < a:
            raise EntradaInvalida(f"suspensoes[{i}]: fim antes do início")
        lista_susp.append((a, b))

    ms, motivo = marcos(e, alertas)
    ref = data("data_referencia", e["data_referencia"]) if e.get("data_referencia") else None
    cenarios = []
    for r, red in itertools.product(op_reinc, op_red):
        meses = base * 12
        passos = [f"{base} anos = {meses} meses"]
        if r:
            if meses * 4 % 3:
                raise RuntimeError("aumento de 1/3 fora de meses inteiros")
            meses = meses * 4 // 3
            passos.append(f"+1/3 (CP 110) = {meses} meses")
        if red:
            if meses % 2:
                raise RuntimeError("metade fora de meses inteiros")
            meses //= 2
            passos.append(f"÷2 (CP 115) = {meses} meses")
        cen = {"reincidente": r, "reducao_cp115": red, "prazo_meses": meses,
               "prazo": f"{meses // 12}a{meses % 12}m", "operacao": "; ".join(passos),
               "fontes": [f_base] + ([F_110] if r else []) +
                         ([F_115_ATU if fato >= VIG_115_EXC else F_115_ANT] if red else [])}
        cen["termos"] = []
        for rot, marco, fonte in ms:
            fim0, aj = soma_meses(marco, meses)
            termo0 = fim0 - dt.timedelta(days=1)
            termo, susp = suspensao(marco, termo0, lista_susp)
            dias = (termo - marco).days + 1
            conf = segunda_conta(marco, termo)
            if conf != dias:
                raise RuntimeError("segunda conta divergente")
            t = {"marco": marco.isoformat(), "ramo_do_marco": rot, "fonte_marco": fonte,
                 "termo": termo.isoformat(), "dias_contados": dias, "segunda_conta": conf,
                 "dias_suspensos_cp116": susp, "dia_inexistente_ajustado": aj,
                 "regra_termo": "marco + prazo pelo calendário − 1 dia" + (" + suspensões" if susp else ""),
                 "fonte_termo": F_CP10 + (f"; {F_116}" if susp else "")}
            if ref:
                t["termo_ja_passou_na_referencia"] = termo < ref
            cen["termos"].append(t)
        cenarios.append(cen)

    res = {"data_fato": fato.isoformat(), "faixa_cp109_anos": base, "cenarios": cenarios}
    multa = e.get("multa", "nenhuma")
    if multa not in MULTAS:
        raise EntradaInvalida(f"multa: uma de {list(MULTAS)}")
    aberta = None
    if multa != "nenhuma":
        if fato < VIG_114_NOVO:
            res["multa"] = {"prazo_base": "2 anos", "fonte": F_114_ANT, "termo": None,
                            "motivo": "redação anterior a 02/04/1996: conferir marco e causas da multa na fonte"}
        elif multa == "unica":
            res["multa"] = {"prazo_base": "2 anos", "fonte": F_114_I, "termo": None}
        else:
            res["multa"] = {"prazo_base": "o mesmo da pena privativa (cenários acima)", "fonte": F_114_II,
                            "termo": None}
        res["multa"]["motivo_sem_termo"] = ("CP 51: causas interruptivas e suspensivas da dívida ativa (LEF e CTN) "
                                            "não estão no context/")
        aberta = {"formula": "multa: termo = marco + prazo-base − 1 dia, ajustado pelas causas da dívida ativa",
                  "motivo": "fonte da dívida ativa ausente (PENDENTE DE FONTE)"}
    if motivo:
        aberta = {"formula": "termo = marco (CP 112 I e Tema 788) + prazo (CP 109, 110, 115) − 1 dia",
                  "motivo": motivo}
    n_termos = sum(len(c["termos"]) for c in cenarios)
    if motivo or aberta or len(cenarios) > 1 or n_termos > 1:
        if not aberta:
            aberta = {"formula": "um termo por cenário", "motivo": "mais de um cenário muda o resultado"}
        return EXIT_FORMULA, {"resultado": res, "memoria": memoria, "alertas": alertas, "formula_aberta": aberta}
    return EXIT_OK, {"resultado": res, "memoria": memoria, "alertas": alertas}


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
                 "parametros_usados": entrada, "formula_aberta": None}
        saida.update(corpo)
        saida["aviso"] = "Conta de apoio: conferir certidões e eventos do caso e revisar antes de usar."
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
