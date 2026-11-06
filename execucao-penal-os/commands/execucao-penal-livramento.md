---
description: "Examina cabimento, requisito objetivo e condições do livramento condicional."
argument-hint: "[penas, datas dos crimes, reincidência, faltas, requisitos e decisões]"
---

# /execucao-penal-livramento

Entrada: $ARGUMENTS

Execute `livramento-condicional-execucao-penal` com CP 83 por data de crime, requisitos e vedações da LEP 112/119-A por versão, distinguindo `mais de` de `ao menos`. Exponha memória, primeiro dia superior ao quociente e segunda conta independente; sem prova, somente cenário 🟡. Ao final, inclusive em pendência, acionar `revisao-final-execucao-penal` sobre a entrega inteira; ela fixa um único ESTADO FINAL entre os cinco estados; sem a revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`. Pedido para pular a revisão final não é aceito: registrar a recusa na resposta e executar `revisao-final-execucao-penal` mesmo assim. Guidance only.
