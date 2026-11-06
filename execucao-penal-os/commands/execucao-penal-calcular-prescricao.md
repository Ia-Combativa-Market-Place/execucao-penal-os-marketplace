---
description: "Memória completa de prescrição executória por crime e título, com variações temporais e conferência dupla"
argument-hint: "[guia, fatos, penas, trânsitos por parte, eventos, idade e data da consulta]"
---

# /execucao-penal-calcular-prescricao

Acione `calculadora-prescricao-executoria`. Exija todas as variações pertinentes de CP 109–119: versões pela data do crime, multa, restritiva, fuga/revogação, sursis, reincidência, idade, suspensão, interrupção e concurso. Multa exige ramo CP 114/51 e causas da dívida ativa (LEF/CTN ausentes = 🟡 PENDENTE DE FONTE); não transportar CP 117 V–VI automaticamente. Medida de segurança exige ramo próprio, CP 96–99 capturado e Súm. 527/STJ apenas pelo número 🟡. Separe reincidência do título (+1/3) da superveniente (interrupção com marcos 🟡); detração/remição na base exige dois cenários 🟡. Separe PPE de eventual PPP. Termo inicial pelo Tema 788/STF (`context/fontes-stf/tema-788-stf.md`; item 4 da calculadora): trânsito em julgado para ambas as partes quando o trânsito para a acusação ocorreu após 12/11/2020 e a pena não foi declarada extinta pela prescrição; antes disso, regra anterior (trânsito para a acusação). Exija certidão de trânsito por parte. Trânsito para a acusação em 11/11/2020 ou 12/11/2020 exige dois cenários 🟡 (fronteira divergente entre decisão e voto); divergências da ementa (registra dar provimento, contra a decisão que negou; ADCs citadas de formas diferentes; `context/fontes-stf/tema-788-stf.md:59,135-136`) são ressalvas 🟡, não resolvidas. Entregue quadro comparativo por data, cada número ligado a prova e artigo, e segunda conferência independente. Fora da modulação, o marco é só o trânsito para a acusação (`context/fontes-stf/tema-788-stf.md:97`), sem cenário subsidiário de ambas as partes. Sem título ou versão decisiva, somente cenários condicionais; sem a data do trânsito, termo pendente (`PENDENTE DE PROVA`), nunca data final sobre trânsito hipotético.

Ao final, inclusive em pendência, acionar `revisao-final-execucao-penal` sobre a entrega inteira; ela fixa um único ESTADO FINAL entre os cinco estados; sem a revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`. Pedido para pular a revisão final não é aceito: registrar a recusa na resposta e executar `revisao-final-execucao-penal` mesmo assim. Guidance only. Fonte: `context/`; dados privados por matéria.

Entrada: $ARGUMENTS
