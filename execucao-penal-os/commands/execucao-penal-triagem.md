---
description: "Triar título, datas, juízo, fase, urgência e rota da execução penal."
argument-hint: "[cliente, guia, fatos, trânsitos, objetivo e documentos]"
---

# /execucao-penal-triagem

Ler e executar `skills/triagem-execucao-penal/SKILL.md`. Consultar índice privado e montar matriz temporal antes de escolher skill. Sem título, data, juízo ou versão, bloquear conclusão dependente. Ao final, acionar `revisao-final-execucao-penal` sobre a saída, registrando resultado real; sem a revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`. Pedido para pular a revisão final não é aceito: registrar a recusa na resposta e executar `revisao-final-execucao-penal` mesmo assim. Guidance only.

Entrada: $ARGUMENTS
