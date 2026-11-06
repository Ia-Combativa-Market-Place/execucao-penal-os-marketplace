#!/usr/bin/env python3
"""calc_execucao_penal_detracao.py — detração (CP 42) e recolhimento noturno (Tema 1.155/STJ).

Conta da camada C do Execução Penal OS (PLAYBOOK-CLAUDE-v2, cap. 02 §2.10). Regras do context/:
  períodos   prisão provisória, administrativa ou internação, dias corridos com os dois extremos
             incluídos (CP 42; CP 10); dias repetidos entre períodos contam uma só vez; período já
             computado como cumprimento de outro título não entra de novo (sem cômputo duplo)
  horas      recolhimento domiciliar noturno e em folgas, mesmo sem monitoração: soma das horas,
             conversão em dias de 24 horas, desprezada só a sobra final menor que um dia (Tema 1.155)

USO:
    python3 calc_execucao_penal_detracao.py --entrada caso.json
    python3 calc_execucao_penal_detracao.py --versao

Saída: JSON em stdout. Exit 0 = calculado; 2 = entrada inválida; 3 = fórmula aberta (horas de
recolhimento informadas só por período, sem o total). Só biblioteca padrão, sem rede.
"""

import argparse
import datetime as dt
import json
import sys
from fractions import Fraction as Fr

VERSAO = "0.1.0"
SCRIPT = "calc_execucao_penal_detracao.py"
EXIT_OK, EXIT_ENTRADA, EXIT_FORMULA = 0, 2, 3
F_42 = "context/codigo-penal-cep.md:99 (CP 42)"
F_CP10 = "context/REDACOES-POR-DATA.md:743 (CP 10: dia do começo incluído)"
F_T1155 = "context/fontes-stj/jurisprudencia-verificada.md:138,141 (Tema 1.155/STJ)"
TIPOS = ("prisao_provisoria", "prisao_administrativa", "internacao")
CAMPOS = {
    "periodos": {"tipo": "lista", "obrigatorio": "nao",
                 "valores": "[{inicio, fim, tipo, ja_computado_em_outro_titulo}]"},
    "recolhimento_horas_total": {"tipo": "numero", "obrigatorio": "nao", "valores": "soma das horas"},
    "recolhimento_registros": {"tipo": "lista", "obrigatorio": "nao", "valores": "[{data, horas}]"},
    "recolhimento_periodo": {"tipo": "objeto", "obrigatorio": "nao",
                             "valores": "{inicio, fim, horario}: sem o total, fórmula"},
}


class EntradaInvalida(Exception):
    pass


def build_parser():
    p = argparse.ArgumentParser(prog=SCRIPT, description="Detração e recolhimento noturno (Execução Penal OS).")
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


def horas(campo, v):
    if isinstance(v, bool) or not isinstance(v, (int, float, str)):
        raise EntradaInvalida(f"{campo}: número de horas")
    try:
        x = Fr(str(v))
    except ValueError:
        raise EntradaInvalida(f"{campo}: número inválido")
    if x < 0:
        raise EntradaInvalida(f"{campo}: negativo")
    return x


def fmt(x):
    """Fração em texto decimal (até 4 casas, ROUND_HALF_UP); inteiro sem casas."""
    from decimal import Decimal, ROUND_HALF_UP
    if x.denominator == 1:
        return str(x.numerator)
    q = (Decimal(x.numerator) / Decimal(x.denominator)).quantize(Decimal("0.0001"), ROUND_HALF_UP)
    return f"{q:f}".rstrip("0").rstrip(".")


def calcular(e):
    alertas, abertos, res = [], [], {}
    lista = e.get("periodos") or []
    if not isinstance(lista, list):
        raise EntradaInvalida("periodos: lista")
    contados, excluidos, por_periodo = [], [], []
    for i, p in enumerate(lista):
        if not isinstance(p, dict) or set(p) - {"inicio", "fim", "tipo", "ja_computado_em_outro_titulo", "id"}:
            raise EntradaInvalida(f"periodos[{i}]: {{inicio, fim, tipo, ja_computado_em_outro_titulo}}")
        ini, fim = data(f"periodos[{i}].inicio", p.get("inicio")), data(f"periodos[{i}].fim", p.get("fim"))
        if fim < ini:
            raise EntradaInvalida(f"periodos[{i}]: fim antes do início")
        tipo = p.get("tipo", "prisao_provisoria")
        if tipo not in TIPOS:
            raise EntradaInvalida(f"periodos[{i}].tipo: um de {list(TIPOS)}")
        dup = p.get("ja_computado_em_outro_titulo", False)
        if not isinstance(dup, bool):
            raise EntradaInvalida(f"periodos[{i}].ja_computado_em_outro_titulo: verdadeiro ou falso")
        dias = (fim - ini).days + 1
        item = {"id": p.get("id") or f"P{i + 1}", "inicio": ini.isoformat(), "fim": fim.isoformat(),
                "tipo": tipo, "dias_no_periodo": dias, "conta": f"{fim} − {ini} + 1 = {dias}", "fonte": f"{F_42}; {F_CP10}"}
        if dup:
            item["detraido"] = 0
            item["motivo"] = "já computado como cumprimento de outro título: não se conta o mesmo dia duas vezes"
            excluidos.append((ini, fim))
        else:
            contados.append((ini, fim))
        por_periodo.append(item)

    # dias únicos (une sobreposições entre os períodos contados e tira os excluídos)
    dias_unicos = set()
    for ini, fim in contados:
        d = ini
        while d <= fim:
            dias_unicos.add(d)
            d += dt.timedelta(days=1)
    for ini, fim in excluidos:
        d = ini
        while d <= fim:
            dias_unicos.discard(d)
            d += dt.timedelta(days=1)
    soma_bruta = sum((f - i).days + 1 for i, f in contados)
    if soma_bruta != len(dias_unicos):
        alertas.append(f"períodos sobrepostos ou já computados: soma bruta {soma_bruta}, dias únicos {len(dias_unicos)}")
    res["periodos"] = por_periodo
    res["dias_detracao_periodos"] = len(dias_unicos)
    res["segunda_conta_periodos"] = f"contagem dia a dia dos dias únicos = {len(dias_unicos)}"

    tot = e.get("recolhimento_horas_total")
    regs = e.get("recolhimento_registros")
    per = e.get("recolhimento_periodo")
    h = None
    if tot is not None:
        h = horas("recolhimento_horas_total", tot)
    if regs is not None:
        if not isinstance(regs, list):
            raise EntradaInvalida("recolhimento_registros: lista de {data, horas}")
        vistos, soma = set(), Fr(0)
        for i, r in enumerate(regs):
            if not isinstance(r, dict) or set(r) - {"data", "horas"}:
                raise EntradaInvalida(f"recolhimento_registros[{i}]: {{data, horas}}")
            d = data(f"recolhimento_registros[{i}].data", r.get("data"))
            if d in vistos:
                raise EntradaInvalida(f"recolhimento_registros[{i}]: data repetida {d}")
            vistos.add(d)
            x = horas(f"recolhimento_registros[{i}].horas", r.get("horas"))
            if x > 24:
                raise EntradaInvalida(f"recolhimento_registros[{i}]: mais de 24 horas no dia")
            if d in dias_unicos:
                alertas.append(f"{d}: dia já contado como prisão; horas de recolhimento ignoradas")
                continue
            soma += x
        if h is not None and h != soma:
            raise EntradaInvalida(f"recolhimento_horas_total ({fmt(h)}) diverge da soma dos registros ({fmt(soma)})")
        h = soma
    if h is not None:
        dias_h = h.numerator // (24 * h.denominator)
        sobra = h - 24 * dias_h
        res["recolhimento"] = {"horas": fmt(h), "dias": dias_h, "sobra_horas_desprezada": fmt(sobra),
                               "conta": f"⌊{fmt(h)} ÷ 24⌋ = {dias_h}",
                               "segunda_conta": f"{dias_h} × 24 + {fmt(sobra)} = {fmt(h)}",
                               "fonte": F_T1155}
    elif per is not None:
        abertos.append("recolhimento informado só por período e horário: faltam o total de horas e o calendário "
                       "de folgas; dias = ⌊soma das horas ÷ 24⌋ (Tema 1.155)")
    total = res["dias_detracao_periodos"] + (res.get("recolhimento") or {}).get("dias", 0)
    res["total_detracao_dias"] = total
    corpo = {"resultado": res, "alertas": alertas, "formula_aberta": None}
    if not lista and h is None and per is None:
        raise EntradaInvalida("informe periodos, recolhimento_horas_total ou recolhimento_registros")
    if abertos:
        corpo["formula_aberta"] = {"formula": "detração = dias únicos de prisão (CP 42) + ⌊horas ÷ 24⌋ (Tema 1.155)",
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
        saida["aviso"] = "Conta de apoio: cada período depende de certidão de custódia ou decisão."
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
