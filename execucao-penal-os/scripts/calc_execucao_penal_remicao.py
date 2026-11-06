#!/usr/bin/env python3
"""calc_execucao_penal_remicao.py — dias remidos (LEP 126, Res. CNJ 391/2021) e perda por falta (LEP 127).

Conta da camada C do Execução Penal OS (PLAYBOOK-CLAUDE-v2, cap. 02 §2.10). Regras do context/:
  estudo   1 dia a cada 12 horas (LEP 126 § 1º I); as horas além da média diária contam
           (HC 461.047/SP); acréscimo de 1/3 com conclusão certificada (§ 5º)
  trabalho 1 dia a cada 3 dias de trabalho (LEP 126 § 1º II)
  leitura  4 dias por obra, até 12 obras e 48 dias a cada 12 meses (Res. CNJ 391/2021, art. 5º V)
  perda    até 1/3 do tempo remido, no patamar da decisão (LEP 127); sem decisão, só o teto
Frações de dia desprezadas (CP 11). A data da atividade rege a regra; a da conduta, a perda.

USO:
    python3 calc_execucao_penal_remicao.py --entrada caso.json
    python3 calc_execucao_penal_remicao.py --versao

Saída: JSON em stdout. Exit 0 = calculado; 2 = entrada inválida; 3 = fórmula aberta (sem decisão
sobre a perda, regra da atividade fora do intervalo capturado ou requisito literal não cumprido).
Só biblioteca padrão, sem rede.
"""

import argparse
import datetime as dt
import json
import sys
from fractions import Fraction as Fr

VERSAO = "0.1.0"
SCRIPT = "calc_execucao_penal_remicao.py"
EXIT_OK, EXIT_ENTRADA, EXIT_FORMULA = 0, 2, 3
L = "context/lei-7210-lep-integral.md"
F_ESTUDO = f"{L}:1279 (LEP 126 § 1º I)"
F_TRAB = f"{L}:1281 (LEP 126 § 1º II)"
F_CONCL = f"{L}:1289 (LEP 126 § 5º)"
F_127 = f"{L}:1299 (LEP 127)"
F_128 = f"{L}:1301 (LEP 128)"
F_HC461 = "context/fontes-stj/jurisprudencia-verificada.md:76,79 (HC 461.047/SP)"
F_391 = "context/fontes-cep2/resolucao-cnj-391-2021.md:130 (Res. CNJ 391/2021, art. 5º V)"
F_CP11 = "context/REDACOES-POR-DATA.md:749 (CP 11)"
F_TRAB_1984 = "context/REDACOES-POR-DATA.md:1209 (LEP 126 § 1º original: 1 dia por 3 de trabalho)"
VIG_12433 = dt.date(2011, 6, 30)
VIG_391 = dt.date(2021, 5, 10)
TIPOS = ("estudo", "trabalho", "leitura")
CAMPOS = {
    "atividades": {"tipo": "lista", "obrigatorio": "sim",
                   "valores": "[{tipo, inicio, fim, horas, dias_distintos, dias_trabalho, obras, conclusao_certificada}]"},
    "perda_fracao": {"tipo": "texto", "obrigatorio": "nao", "valores": "fração da decisão, até 1/3 (ex.: 1/3)"},
    "data_falta": {"tipo": "data", "obrigatorio": "nao", "valores": "data da conduta"},
    "remicao_declarada": {"tipo": "bool", "obrigatorio": "nao", "valores": "LEP 126 § 8º"},
}


class EntradaInvalida(Exception):
    pass


def build_parser():
    p = argparse.ArgumentParser(prog=SCRIPT, description="Remição e perda por falta grave (Execução Penal OS).")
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


def numero(campo, v, minimo=0):
    if isinstance(v, bool) or not isinstance(v, (int, float, str)):
        raise EntradaInvalida(f"{campo}: número")
    try:
        x = Fr(str(v))
    except ValueError:
        raise EntradaInvalida(f"{campo}: número inválido '{v}'")
    if x < minimo:
        raise EntradaInvalida(f"{campo}: não pode ser negativo")
    return x


def fmt(x):
    """Fração em texto decimal (até 4 casas, ROUND_HALF_UP); inteiro sem casas."""
    from decimal import Decimal, ROUND_HALF_UP
    if x.denominator == 1:
        return str(x.numerator)
    q = (Decimal(x.numerator) / Decimal(x.denominator)).quantize(Decimal("0.0001"), ROUND_HALF_UP)
    return f"{q:f}".rstrip("0").rstrip(".")


def calcular(e):
    ativ = e.get("atividades")
    if not isinstance(ativ, list) or not ativ:
        raise EntradaInvalida("atividades: lista com ao menos uma atividade")
    memoria, alertas, abertos, por_ativ = [], [], [], []
    total = 0
    for i, a in enumerate(ativ):
        if not isinstance(a, dict):
            raise EntradaInvalida(f"atividades[{i}]: objeto")
        extra = set(a) - {"tipo", "inicio", "fim", "horas", "dias_distintos", "dias_trabalho", "obras",
                          "conclusao_certificada", "id"}
        if extra:
            raise EntradaInvalida(f"atividades[{i}]: campo(s) desconhecido(s) {sorted(extra)}")
        tipo = a.get("tipo")
        if tipo not in TIPOS:
            raise EntradaInvalida(f"atividades[{i}].tipo: um de {list(TIPOS)}")
        ini = data(f"atividades[{i}].inicio", a["inicio"]) if a.get("inicio") else None
        fim = data(f"atividades[{i}].fim", a["fim"]) if a.get("fim") else None
        if ini and fim and fim < ini:
            raise EntradaInvalida(f"atividades[{i}]: fim antes do início")
        rid = a.get("id") or f"{tipo}-{i + 1}"
        item = {"id": rid, "tipo": tipo, "inicio": ini and ini.isoformat(), "fim": fim and fim.isoformat()}
        if tipo == "estudo":
            if ini is None or ini < VIG_12433:
                abertos.append(f"{rid}: estudo antes de 30/06/2011 ou sem data: a remição por estudo não estava "
                               "na LEP original; conferir a regra da data da atividade")
            horas = numero(f"atividades[{i}].horas", a.get("horas"))
            dias = (horas.numerator // horas.denominator) // 12
            sobra = horas - 12 * dias
            item.update({"horas": fmt(horas), "dias": dias, "conta": f"⌊{fmt(horas)} ÷ 12⌋ = {dias}",
                         "sobra_horas": fmt(sobra), "fonte": f"{F_ESTUDO}; {F_HC461}",
                         "segunda_conta": f"{dias} × 12 = {dias * 12} h ≤ {fmt(horas)} h < {(dias + 1) * 12} h"})
            dd = a.get("dias_distintos")
            if dd is not None:
                if isinstance(dd, bool) or not isinstance(dd, int) or dd < 0:
                    raise EntradaInvalida(f"atividades[{i}].dias_distintos: inteiro")
                if dd < 3 and dias > 0:
                    abertos.append(f"{rid}: horas em menos de 3 dias; LEP 126 § 1º I exige no mínimo 3 dias")
                elif dd // 3 < dias:
                    alertas.append(f"{rid}: as {fmt(horas)} h estão em {dd} dias; o HC 461.047/SP computou as horas além "
                                   "da média diária (1 dia a cada 12 horas) — a média diária não limita o total")
            cc = a.get("conclusao_certificada", False)
            if not isinstance(cc, bool):
                raise EntradaInvalida(f"atividades[{i}].conclusao_certificada: verdadeiro ou falso")
            if cc:
                exato = Fr(dias) * Fr(4, 3)
                novo = exato.numerator // exato.denominator
                item.update({"acrescimo_1_3": f"{dias} × 4/3 = {fmt(exato)}", "dias": novo,
                             "fonte": item["fonte"] + f"; {F_CONCL}"})
                if exato.denominator != 1:
                    item["acrescimo_1_3"] += f" → {novo} (fração de dia desprezada, {F_CP11})"
                dias = novo
            else:
                item["acrescimo_1_3"] = "não: sem conclusão certificada (LEP 126 § 5º)"
        elif tipo == "trabalho":
            dt_ = a.get("dias_trabalho")
            if isinstance(dt_, bool) or not isinstance(dt_, int) or dt_ < 0:
                raise EntradaInvalida(f"atividades[{i}].dias_trabalho: inteiro")
            dias = dt_ // 3
            item.update({"dias_trabalho": dt_, "dias": dias, "conta": f"⌊{dt_} ÷ 3⌋ = {dias}",
                         "sobra_dias_trabalho": dt_ - 3 * dias,
                         "fonte": F_TRAB if (ini and ini >= VIG_12433) else F_TRAB_1984,
                         "segunda_conta": f"{dias} × 3 = {dias * 3} ≤ {dt_} < {(dias + 1) * 3}"})
        else:
            if ini is None or ini < VIG_391:
                abertos.append(f"{rid}: leitura sem data ou antes de 10/05/2021: conferir o ato normativo da época")
            ob = a.get("obras")
            if isinstance(ob, bool) or not isinstance(ob, int) or ob < 0:
                raise EntradaInvalida(f"atividades[{i}].obras: inteiro")
            dias = 4 * ob
            item.update({"obras": ob, "dias": dias, "conta": f"{ob} × 4 = {dias}", "fonte": F_391,
                         "segunda_conta": f"{dias} ÷ 4 = {ob}"})
            if ob > 12:
                if ini and fim and (fim - ini).days < 365:
                    dias = 48
                    item.update({"dias": 48, "teto": f"até 12 obras e 48 dias em 12 meses ({F_391})"})
                else:
                    abertos.append(f"{rid}: mais de 12 obras; o teto é por 12 meses e o período não fecha a conta")
        total += item["dias"]
        por_ativ.append(item)

    res = {"atividades": por_ativ, "total_remido": total,
           "regra_total": f"soma dos dias por atividade; tempo remido conta como pena cumprida ({F_128})"}
    declarada = e.get("remicao_declarada")
    if declarada is not None and not isinstance(declarada, bool):
        raise EntradaInvalida("remicao_declarada: verdadeiro, falso ou ausente")
    if declarada is False:
        alertas.append("remição ainda não declarada (LEP 126 § 8º): o número é candidato, não tempo remido")

    pf = e.get("perda_fracao")
    if pf is not None:
        try:
            fr = Fr(str(pf))
        except ValueError:
            raise EntradaInvalida("perda_fracao: fração (ex.: 1/3)")
        if not 0 < fr <= 1:
            raise EntradaInvalida("perda_fracao: entre 0 e 1")
        if fr > Fr(1, 3):
            alertas.append(f"perda de {fr} acima do teto legal de 1/3 (LEP 127): ilegal no excesso")
            fr = Fr(1, 3)
        exato = total * fr
        perda = exato.numerator // exato.denominator
        res["perda"] = {"fracao": str(fr), "conta": f"{total} × {fr} = {fmt(exato)}", "dias": perda,
                        "regra": "patamar da decisão, até 1/3" + (" (fração de dia desprezada, CP 11)"
                                                                  if exato.denominator != 1 else ""),
                        "fonte": F_127 + (f"; {F_CP11}" if exato.denominator != 1 else "")}
        res["saldo_remido"] = total - perda
        res["segunda_conta_saldo"] = f"{total} − {perda} = {total - perda}"
        if e.get("data_falta"):
            res["recomeca_contagem_em"] = data("data_falta", e["data_falta"]).isoformat()
    else:
        teto = total // 3
        res["perda"] = {"fracao": None, "dias": None, "teto_dias": teto,
                        "regra": f"sem decisão: perda de até 1/3, ou seja, até {teto} dias", "fonte": F_127}
        if e.get("data_falta"):
            abertos.append("falta grave informada sem a decisão: perda só como teto (até 1/3), nunca presumida")

    corpo = {"resultado": res, "memoria": memoria, "alertas": alertas, "formula_aberta": None}
    if abertos:
        corpo["formula_aberta"] = {"formula": "estudo ⌊h ÷ 12⌋; trabalho ⌊d ÷ 3⌋; leitura 4 × obras; perda ≤ 1/3",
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
                 "status": "calculado" if codigo == EXIT_OK else "formula_aberta", "parametros_usados": entrada}
        saida.update(corpo)
        saida["aviso"] = "Conta de apoio: a remição depende de atestado, certificação e declaração do juízo."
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
