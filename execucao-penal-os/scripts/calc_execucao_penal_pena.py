#!/usr/bin/env python3
"""calc_execucao_penal_pena.py — pena em dias pelo calendário, N-ésimo dia e soma/unificação.

Conta da camada C do Execução Penal OS (PLAYBOOK-CLAUDE-v2, cap. 02 §2.10). Cada número sai com
a regra e a fonte em context/ (arquivo:linha). Método aberto em context/calculo-execucao-penal.md.

Operações (campo "operacao" do JSON de entrada):
  dias        pena (anos/meses/dias) a partir de uma data: término e total de dias (CP 10)
  nesimo      data do N-ésimo dia a partir da data-base, dia do começo incluído (CP 10)
  unificacao  soma nominal, restante da pena em curso no marco do novo título (LEP 111 p.ú.),
              soma para o regime (CP 33 §2º, só não reincidente) e teto do CP 75 por data do crime

USO:
    python3 calc_execucao_penal_pena.py --entrada caso.json
    echo '{...}' | python3 calc_execucao_penal_pena.py
    python3 calc_execucao_penal_pena.py --versao

Saída: JSON em stdout. Exit 0 = calculado; 2 = entrada inválida; 3 = fórmula aberta (dado
ausente ou duas leituras que mudam o resultado). Só biblioteca padrão, sem rede.
"""

import argparse
import calendar
import datetime as dt
import json
import sys

VERSAO = "0.1.0"
SCRIPT = "calc_execucao_penal_pena.py"
EXIT_OK, EXIT_ENTRADA, EXIT_FORMULA = 0, 2, 3

F_CP10 = "context/REDACOES-POR-DATA.md:743 (CP art. 10: dia do começo incluído; calendário comum)"
F_LEP111 = "context/lei-7210-lep-integral.md:1117 (LEP art. 111, parágrafo único)"
F_CP33 = "context/codigo-penal-cep.md:41,43,45 (CP art. 33, § 2º, a, b e c)"
F_CP75_30 = "context/REDACOES-POR-DATA.md:539 (CP art. 75, 30 anos, de 1985-01-13 a 2020-01-22)"
F_CP75_40 = "context/REDACOES-POR-DATA.md:547 (CP art. 75, 40 anos, desde 2020-01-23)"
VIG_CP75_40 = dt.date(2020, 1, 23)

OPERACOES = ("dias", "nesimo", "unificacao")
CAMPOS = {
    "operacao": {"tipo": "enum", "obrigatorio": "sim", "valores": "dias|nesimo|unificacao"},
    "inicio": {"tipo": "data", "obrigatorio": "condicional", "valores": "operacao=dias"},
    "pena": {"tipo": "objeto", "obrigatorio": "condicional", "valores": "operacao=dias; {anos, meses, dias}"},
    "data_base": {"tipo": "data", "obrigatorio": "condicional", "valores": "operacao=nesimo"},
    "n": {"tipo": "inteiro", "obrigatorio": "condicional", "valores": "operacao=nesimo; 1 a 36500"},
    "titulos": {"tipo": "lista", "obrigatorio": "condicional",
                "valores": "operacao=unificacao; [{id, data_fato, pena, em_curso}]"},
    "inicio_cumprimento": {"tipo": "data", "obrigatorio": "condicional",
                           "valores": "operacao=unificacao com titulo em_curso"},
    "marco_novo_titulo": {"tipo": "data", "obrigatorio": "condicional",
                          "valores": "operacao=unificacao com titulo em_curso"},
    "reincidente": {"tipo": "bool", "obrigatorio": "nao", "valores": "operacao=unificacao; regime"},
}


class EntradaInvalida(Exception):
    pass


def build_parser():
    p = argparse.ArgumentParser(
        prog=SCRIPT, description="Pena em dias, N-ésimo dia e unificação (Execução Penal OS).")
    p.add_argument("--entrada", metavar="ARQUIVO",
                   help="JSON de entrada; sem ele, lê a entrada padrão")
    p.add_argument("--versao", action="store_true", help="imprime a versão e sai")
    return p


# ------------------------------------------------------------------ datas

def data(campo, v):
    if not isinstance(v, str):
        raise EntradaInvalida(f"{campo}: esperado texto AAAA-MM-DD")
    try:
        return dt.date.fromisoformat(v)
    except ValueError:
        raise EntradaInvalida(f"{campo}: data inválida '{v}' (AAAA-MM-DD)")


def inteiro(campo, v, minimo=0, maximo=36500):
    if isinstance(v, bool) or not isinstance(v, int) or not (minimo <= v <= maximo):
        raise EntradaInvalida(f"{campo}: inteiro de {minimo} a {maximo}")
    return v


def pena_ymd(campo, v):
    if not isinstance(v, dict):
        raise EntradaInvalida(f"{campo}: objeto {{anos, meses, dias}}")
    extra = set(v) - {"anos", "meses", "dias"}
    if extra:
        raise EntradaInvalida(f"{campo}: campo(s) desconhecido(s) {sorted(extra)}")
    a = inteiro(f"{campo}.anos", v.get("anos", 0), 0, 200)
    m = inteiro(f"{campo}.meses", v.get("meses", 0), 0, 2400)
    d = inteiro(f"{campo}.dias", v.get("dias", 0), 0, 36500)
    if a == m == d == 0:
        raise EntradaInvalida(f"{campo}: pena zero")
    a, m = a + m // 12, m % 12
    return a, m, d


def soma_meses(d, meses):
    """Soma meses pelo calendário. Devolve (data, ajustada): ajustada=True quando o dia não existe
    no mês de chegada (31/01 + 1 mês) e a data caiu no último dia do mês."""
    a, m = divmod(d.month - 1 + meses, 12)
    ano, mes = d.year + a, m + 1
    ultimo = calendar.monthrange(ano, mes)[1]
    if d.day > ultimo:
        return dt.date(ano, mes, ultimo), True
    return dt.date(ano, mes, d.day), False


def termino(inicio, a, m, d):
    """Último dia da pena contada do início, dia do começo incluído (CP 10): início + a/m/d − 1 dia."""
    chegada, ajustada = soma_meses(inicio, a * 12 + m)
    fim = chegada + dt.timedelta(days=d) - dt.timedelta(days=1)
    return fim, ajustada


def segunda_conta_dias(inicio, fim):
    """Conta independente: soma dos dias de cada mês/trecho, sem subtração de datas."""
    total, cur = 0, inicio
    while cur <= fim:
        ultimo = dt.date(cur.year, cur.month, calendar.monthrange(cur.year, cur.month)[1])
        trecho_fim = min(ultimo, fim)
        total += trecho_fim.day - cur.day + 1
        cur = trecho_fim + dt.timedelta(days=1)
    return total


def ymd_ate(inicio, fim):
    """Decompõe [inicio, fim] (ambos incluídos) em anos/meses/dias pelo calendário."""
    meses = (fim.year - inicio.year) * 12 + (fim.month - inicio.month)
    while meses >= 0:
        chegada, aj = soma_meses(inicio, meses)
        if not aj and chegada <= fim + dt.timedelta(days=1):
            break
        meses -= 1
    chegada, _ = soma_meses(inicio, meses)
    dias = (fim + dt.timedelta(days=1) - chegada).days
    return meses // 12, meses % 12, dias


def fmt_ymd(a, m, d):
    return f"{a}a{m}m{d}d"


def passo(descricao, valor, regra, fonte):
    return {"passo": descricao, "valor": valor, "regra": regra, "fonte": fonte}


# ------------------------------------------------------------------ operações

def op_dias(e):
    inicio = data("inicio", e.get("inicio"))
    a, m, d = pena_ymd("pena", e.get("pena"))
    fim, ajustada = termino(inicio, a, m, d)
    if ajustada:
        alt = soma_meses(inicio, a * 12 + m)[0]
        rolagem = dt.date(alt.year, alt.month, 1) + dt.timedelta(days=inicio.day - 1)
        fim2 = rolagem + dt.timedelta(days=d) - dt.timedelta(days=1)
        return EXIT_FORMULA, {
            "resultado": None,
            "cenarios": [
                {"leitura": "dia inexistente vai ao último dia do mês", "termino": fim.isoformat(),
                 "dias": (fim - inicio).days + 1},
                {"leitura": "dia inexistente rola para o mês seguinte", "termino": fim2.isoformat(),
                 "dias": (fim2 - inicio).days + 1},
            ],
            "formula_aberta": {"formula": "término = início + anos/meses/dias − 1 dia (CP 10)",
                               "motivo": "o dia do início não existe no mês de chegada; duas leituras"},
        }
    dias = (fim - inicio).days + 1
    conferencia = segunda_conta_dias(inicio, fim)
    memoria = [
        passo("pena informada", fmt_ymd(a, m, d), "meses acima de 11 viram anos", "entrada"),
        passo("término", fim.isoformat(), "início + pena pelo calendário − 1 dia", F_CP10),
        passo("total de dias", dias, "término − início + 1 (dia do começo incluído)", F_CP10),
        passo("segunda conta", conferencia, "soma dos dias de cada mês do intervalo", F_CP10),
    ]
    if conferencia != dias:
        raise RuntimeError("segunda conta divergente")
    return EXIT_OK, {"resultado": {"inicio": inicio.isoformat(), "termino": fim.isoformat(),
                                   "dias": dias, "segunda_conta": conferencia, "diferenca": 0},
                     "memoria": memoria}


def op_nesimo(e):
    base = data("data_base", e.get("data_base"))
    n = inteiro("n", e.get("n"), 1, 36500)
    alvo = base + dt.timedelta(days=n - 1)
    conferencia = (alvo - base).days + 1
    memoria = [
        passo("N-ésimo dia", alvo.isoformat(), "data-base + (N − 1) dias", F_CP10),
        passo("conferência inversa", conferencia, "dias de data-base a alvo, os dois incluídos", F_CP10),
    ]
    return EXIT_OK, {"resultado": {"data_base": base.isoformat(), "n": n, "data": alvo.isoformat(),
                                   "dia_da_semana": alvo.isoweekday(), "conferencia_inversa": conferencia},
                     "memoria": memoria}


def op_unificacao(e):
    titulos = e.get("titulos")
    if not isinstance(titulos, list) or not titulos:
        raise EntradaInvalida("titulos: lista com ao menos um título")
    lidos, ids = [], set()
    for i, t in enumerate(titulos):
        if not isinstance(t, dict):
            raise EntradaInvalida(f"titulos[{i}]: objeto")
        extra = set(t) - {"id", "data_fato", "pena", "em_curso"}
        if extra:
            raise EntradaInvalida(f"titulos[{i}]: campo(s) desconhecido(s) {sorted(extra)}")
        tid = str(t.get("id") or f"T{i + 1}")
        if tid in ids:
            raise EntradaInvalida(f"titulos[{i}].id repetido: {tid}")
        ids.add(tid)
        fato = data(f"titulos[{i}].data_fato", t.get("data_fato")) if t.get("data_fato") else None
        a, m, d = pena_ymd(f"titulos[{i}].pena", t.get("pena"))
        em_curso = t.get("em_curso", False)
        if not isinstance(em_curso, bool):
            raise EntradaInvalida(f"titulos[{i}].em_curso: verdadeiro ou falso")
        lidos.append({"id": tid, "fato": fato, "a": a, "m": m, "d": d, "em_curso": em_curso})

    memoria, alertas = [], []
    sa = sum(t["a"] for t in lidos)
    sm = sum(t["m"] for t in lidos)
    sd = sum(t["d"] for t in lidos)
    sa, sm = sa + sm // 12, sm % 12
    memoria.append(passo("soma nominal", fmt_ymd(sa, sm, sd),
                         " + ".join(fmt_ymd(t["a"], t["m"], t["d"]) for t in lidos)
                         + " (meses acima de 11 viram anos)", "entrada"))
    res = {"soma_nominal": fmt_ymd(sa, sm, sd), "titulos": [t["id"] for t in lidos]}

    # teto do CP 75 pela data de cada crime
    tetos = []
    for t in lidos:
        if t["fato"] is None:
            tetos.append({"id": t["id"], "teto_anos": None, "motivo": "data do fato não informada"})
            continue
        anos, fonte = (40, F_CP75_40) if t["fato"] >= VIG_CP75_40 else (30, F_CP75_30)
        tetos.append({"id": t["id"], "data_fato": t["fato"].isoformat(), "teto_anos": anos, "fonte": fonte})
    res["teto_cp75"] = tetos
    total_meses = sa * 12 + sm
    if any(x["teto_anos"] for x in tetos):
        menor = min(x["teto_anos"] for x in tetos if x["teto_anos"])
        if total_meses + (1 if sd else 0) > menor * 12:
            alertas.append("soma acima do teto do CP 75 de algum título: o teto limita o cumprimento, "
                           "não muda o quantum de cada título; unificar pelo §1º e conferir o §2º")

    em_curso = [t for t in lidos if t["em_curso"]]
    novos = [t for t in lidos if not t["em_curso"]]
    regime_base = (sa, sm, sd)
    if em_curso:
        if not e.get("inicio_cumprimento") or not e.get("marco_novo_titulo"):
            return EXIT_FORMULA, {"resultado": res, "memoria": memoria, "alertas": alertas,
                                  "formula_aberta": {
                                      "formula": "restante = término da pena em curso − marco + 1; soma para regime = "
                                                 "restante + penas novas (LEP 111 p.ú.)",
                                      "motivo": "faltam inicio_cumprimento e/ou marco_novo_titulo"}}
        ini = data("inicio_cumprimento", e["inicio_cumprimento"])
        marco = data("marco_novo_titulo", e["marco_novo_titulo"])
        ca = sum(t["a"] for t in em_curso)
        cm = sum(t["m"] for t in em_curso)
        cd = sum(t["d"] for t in em_curso)
        ca, cm = ca + cm // 12, cm % 12
        fim, aj = termino(ini, ca, cm, cd)
        if aj:
            alertas.append("o dia do início não existe no mês de chegada; término no último dia do mês")
        total = (fim - ini).days + 1
        if not (ini <= marco <= fim):
            raise EntradaInvalida("marco_novo_titulo fora do período da pena em curso")
        cumprido = (marco - ini).days
        restante = total - cumprido
        conf_rest = (fim - marco).days + 1
        if conf_rest != restante:
            raise RuntimeError("segunda conta do restante divergente")
        ra, rm, rd = ymd_ate(marco, fim)
        memoria += [
            passo("pena em curso", fmt_ymd(ca, cm, cd), "soma dos títulos em curso", "entrada"),
            passo("término da pena em curso", fim.isoformat(), "início + pena − 1 dia", F_CP10),
            passo("dias da pena em curso", total, "término − início + 1", F_CP10),
            passo("cumprido até a véspera do marco", cumprido, "marco − início", F_CP10),
            passo("restante no marco", restante, "total − cumprido; segunda conta: término − marco + 1 = "
                  f"{conf_rest}", F_LEP111),
            passo("restante pelo calendário", fmt_ymd(ra, rm, rd), "marco + restante − 1 = término", F_CP10),
        ]
        na = sum(t["a"] for t in novos) + ra
        nm = sum(t["m"] for t in novos) + rm
        nd = sum(t["d"] for t in novos) + rd
        na, nm = na + nm // 12, nm % 12
        regime_base = (na, nm, nd)
        memoria.append(passo("soma para o regime", fmt_ymd(na, nm, nd),
                             "restante + penas dos novos títulos", F_LEP111))
        res.update({"inicio_cumprimento": ini.isoformat(), "termino_pena_em_curso": fim.isoformat(),
                    "dias_pena_em_curso": total, "cumprido_dias": cumprido, "restante_dias": restante,
                    "restante_calendario": fmt_ymd(ra, rm, rd)})
    res["soma_para_regime"] = fmt_ymd(*regime_base)

    a, m, d = regime_base
    acima_8 = (a > 8) or (a == 8 and (m or d))
    acima_4 = (a > 4) or (a == 4 and (m or d))
    reinc = e.get("reincidente")
    if reinc is not None and not isinstance(reinc, bool):
        raise EntradaInvalida("reincidente: verdadeiro, falso ou ausente")
    if acima_8:
        res["regime_cp33"] = "fechado"
        memoria.append(passo("regime pelo quantum", "fechado", "pena superior a 8 anos", F_CP33))
    elif reinc is False:
        res["regime_cp33"] = "semiaberto" if acima_4 else "aberto"
        memoria.append(passo("regime pelo quantum", res["regime_cp33"],
                             "não reincidente: >4 e ≤8 semiaberto; ≤4 aberto", F_CP33))
    else:
        res["regime_cp33"] = None
        alertas.append("regime até 8 anos para reincidente ou reincidência não informada: o CP 33 § 2º, b e c, "
                       "só trata do não reincidente; fonte do regime do reincidente não capturada")
    out = {"resultado": res, "memoria": memoria, "alertas": alertas}
    if res["regime_cp33"] is None:
        out["formula_aberta"] = {"formula": "regime pelo CP 33 § 2º sobre a soma para o regime",
                                 "motivo": "reincidência não informada ou reincidente com soma até 8 anos"}
        return EXIT_FORMULA, out
    return EXIT_OK, out


OPS = {"dias": op_dias, "nesimo": op_nesimo, "unificacao": op_unificacao}


def ler_entrada(args):
    try:
        if args.entrada:
            with open(args.entrada, encoding="utf-8") as fh:
                return json.load(fh)
        return json.load(sys.stdin)
    except (OSError, json.JSONDecodeError) as exc:
        raise EntradaInvalida(f"entrada: JSON ilegível ({exc.__class__.__name__}: {exc})")


def emitir(codigo, corpo, entrada):
    saida = {"script": SCRIPT, "versao": VERSAO,
             "status": {EXIT_OK: "calculado", EXIT_FORMULA: "formula_aberta"}.get(codigo, "erro"),
             "parametros_usados": entrada}
    saida.setdefault("alertas", [])
    saida.update(corpo)
    saida.setdefault("formula_aberta", None)
    saida["aviso"] = "Conta de apoio: conferir com os documentos do caso e revisar antes de usar."
    print(json.dumps(saida, ensure_ascii=False, indent=1))
    return codigo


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
        op = e.get("operacao")
        if op not in OPS:
            raise EntradaInvalida(f"operacao: uma de {list(OPERACOES)}")
        codigo, corpo = OPS[op](e)
        return emitir(codigo, corpo, entrada)
    except EntradaInvalida as exc:
        print(json.dumps({"script": SCRIPT, "versao": VERSAO, "status": "entrada_invalida",
                          "detalhe": str(exc), "parametros_usados": entrada}, ensure_ascii=False, indent=1))
        return EXIT_ENTRADA
    except Exception as exc:  # nunca traceback: toda falha não prevista sai como 2, com o motivo
        print(json.dumps({"script": SCRIPT, "versao": VERSAO, "status": "entrada_invalida",
                          "detalhe": f"falha não prevista: {exc.__class__.__name__}: {exc}",
                          "parametros_usados": entrada}, ensure_ascii=False, indent=1))
        return EXIT_ENTRADA


if __name__ == "__main__":
    sys.exit(main())
