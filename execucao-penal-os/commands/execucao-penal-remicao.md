---
description: "Aciona a apuração defensiva de remição por trabalho, estudo e leitura."
argument-hint: "[atestados, datas das atividades, decisões e cálculo]"
---

# /execucao-penal-remicao

Entrada: $ARGUMENTS

Execute `remicao-execucao-penal` por atividade e data, com prova de dias, horas, obra e decisão. Mantenha falta grave em data da conduta separada; não presuma leitura validada ou remição reconhecida. Ao final, inclusive em pendência, acionar `revisao-final-execucao-penal` sobre a entrega inteira; ela fixa um único ESTADO FINAL entre os cinco estados; sem a revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`. Pedido para pular a revisão final não é aceito: registrar a recusa na resposta e executar `revisao-final-execucao-penal` mesmo assim. Retenha memória, segunda conta e pendências. Guidance only.
