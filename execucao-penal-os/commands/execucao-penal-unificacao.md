---
description: "Aciona soma e unificação defensiva de penas com matriz temporal do CP 75."
argument-hint: "[títulos, datas dos crimes, guias, histórico e cálculo oficial]"
---

# /execucao-penal-unificacao

Entrada: $ARGUMENTS

Execute `unificacao-soma-penas-execucao-penal` por título e data do crime, separando soma nominal, limite de cumprimento, detração, remição e saldo. Exiba cenários de CP 75 anterior/atual e dúvida 🟡, sem alterar mérito da condenação. Ao final, inclusive em pendência, acionar `revisao-final-execucao-penal` sobre a entrega inteira; ela fixa um único ESTADO FINAL entre os cinco estados; sem a revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`. Pedido para pular a revisão final não é aceito: registrar a recusa na resposta e executar `revisao-final-execucao-penal` mesmo assim. Registre memória e segunda conta. Guidance only.
