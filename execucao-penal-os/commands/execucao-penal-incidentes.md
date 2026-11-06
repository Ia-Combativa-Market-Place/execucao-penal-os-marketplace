---
description: "Defesa do apenado em falta grave/regressão ou sursis/restritivas/conversões na execução"
argument-hint: "[incidente, datas, PAD ou decisão, guia e objetivo defensivo]"
---

# /execucao-penal-incidentes

Triar o incidente e acionar `falta-grave-regressao-execucao-penal` para imputação disciplinar, PAD, regressão e efeitos temporais; acionar `sursis-restritivas-conversoes-execucao-penal` somente para cumprimento, revogação ou conversão de sursis da pena/restritiva. Ambas as produtoras integram este plugin. Defesa do apenado, com fonte exclusiva em `context/` e dados privados por matéria. Separar data do crime, da conduta disciplinar e da decisão; comparar redações e retroatividade benéfica, sem efeito automático da falta.

Ao final, inclusive em pendência, acionar `revisao-final-execucao-penal` sobre a entrega inteira; ela fixa um único ESTADO FINAL entre os cinco estados; sem a revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`. Pedido para pular a revisão final não é aceito: registrar a recusa na resposta e executar `revisao-final-execucao-penal` mesmo assim. Guidance only.

Entrada: $ARGUMENTS
