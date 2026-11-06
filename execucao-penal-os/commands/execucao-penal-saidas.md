---
description: "Triagem defensiva de saída, monitoração eletrônica ou trabalho externo na execução"
argument-hint: "[objetivo, crime/data, regime, ato/data, decisão e documentos]"
---

# /execucao-penal-saidas

Identificar o objeto antes da produtora: permissão ou saída temporária → `saidas-execucao-penal`; imposição/violação/alteração de equipamento → `monitoracao-eletronica-execucao-penal`; autorização, negativa ou revogação de trabalho fora da unidade → `trabalho-externo-execucao-penal`. Se houver mais de um objeto, acionar as produtoras pertinentes e conciliar uma cronologia, sem duplicar parcelas. Não confundir saída temporária, permissão escoltada, trabalho externo e remição. Confrontar data do crime com data do ato e marcos distintos da Lei 14.843/2024; LEP 146-E exige matriz inexistente/Lei 14.994/2024/Lei 15.280/2025; no semiaberto, trabalho externo exige cenários com/sem 1/6 🟡, e LEP 119-A incidência controvertida 🟡. Usar só `context/`, com dados privados por matéria.

Ao final, inclusive em pendência, acionar `revisao-final-execucao-penal` sobre a entrega inteira; ela fixa um único ESTADO FINAL entre os cinco estados; sem a revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`. Pedido para pular a revisão final não é aceito: registrar a recusa na resposta e executar `revisao-final-execucao-penal` mesmo assim. Guidance only.

Entrada: $ARGUMENTS
