---
name: multa-medida-seguranca-execucao-penal
description: "Defesa do apenado na execução de multa ou medida de segurança, com título, guia e redação temporal conferidos."
---

# Multa e medida de segurança

**Guidance only.** Separar **pena de multa** de **medida de segurança**; nenhuma delas autoriza rever mérito da condenação ou atuar como MP/juízo. Entrada: sentença/título, certidão de trânsito, data do crime, guia, atos executórios, intimação, pagamento/cobrança, situação econômica, laudos e decisões médicas/judiciais pertinentes. Fonte exclusiva `context/`; guardar documentos do cliente em pasta privada por matéria.

## Multa

Ler CP 49–52/114 em `context/codigo-penal-cep.md`, LEP 164–170 em `context/lei-7210-lep-integral.md` e a matriz de `context/REDACOES-POR-DATA.md`. Confrontar as três redações do CP 51 pela data do crime: até **01/04/1996**, conversão da multa em detenção (`fontes-cep2/lei-7209-1984.md:476`); de **02/04/1996 a 22/01/2020**, dívida de valor (`fontes-cep2/lei-9268-1996.md:28`); desde **23/01/2020**, execução no juízo da execução (Lei 13.964/2019). Comparar retroatividade benéfica da Lei 9.268 que afastou a conversão, sem manter detenção pela lei revogada gravosa. Legitimidade do MP versus Fazenda e juízo competente: 🟡, com cenários e revisão jurídica; ADI 7032: apenas número e 🟡 até texto oficial íntegro, sem tratar a remissão (Vide) do texto compilado como tese capturada. Usar a seção CP 51 da matriz (`context/REDACOES-POR-DATA.md:1244-1280`) e não declarar fonte histórica ausente. LEP 164 registra requerimento do MP, não poder do defensor. Examinar intimação, parcelas (LEP 169), desconto (168/170), doença mental (167), recibos e atos provados. Para prescrição da multa, chamar `calculadora-prescricao-executoria`: CP 114 distingue exclusiva e alternativa/cumulativa e mudou em 1996; CP 51 também pode afetar causas de cobrança, que não devem ser inventadas.

## Medida de segurança

Ler **CP 96–99** capturado em `context/fontes-ep3/cp-historico-ep3.md:2306-2338`, original alterador em `context/fontes-cep2/lei-7209-1984.md:828-861` e matriz `context/REDACOES-POR-DATA.md:1282-1366` (desde 13/01/1985). Se o fato exigir intervalo anterior não capturado: **🟡 `PENDENTE DE FONTE`**, somente quesitos, sem suprir norma de memória. Confrontar LEP 171–179; exigir guia (LEP 171–173), modalidade da sentença, relatórios, exame de cessação da periculosidade, prazo mínimo e decisões de desinternação/liberação. LEP 175–177 permite examinar pedido de novo exame ou questionar procedimento; não afirmar periculosidade nem cessação sem laudo e decisão. Distinguir tratamento ambulatorial e internação; não converter modalidade por analogia. Alteração normativa posterior exige matriz pela data do crime, CF 5º XL/CP 2º e versões do corpus.

**Prescrição da medida de segurança:** abrir variação própria na `calculadora-prescricao-executoria`, com título, duração e marcos provados; não transplantar prazo mínimo da medida como prazo prescricional. Súm. 527/STJ: apenas número e 🟡, sem tese atribuída. Resultado dependente de jurisprudência ou redação ausente permanece condicional.

Entrega: duas trilhas separadas, cronologia `ato → prova → norma/versão → efeito`, valores ou períodos com cada número ligado ao documento/artigo, segunda conferência independente e divergência explícita. Se falta título, guia, versão ou laudo decisivo, somente quesitos e pendência. Súmula/tema/HC: número e 🟡 sem inteiro teor. Estados: `MINUTA PARA REVISÃO HUMANA`, `PENDENTE DE PROVA`, `PENDENTE DE FONTE`, `BLOQUEADO`, `FORA DO RECORTE`.

## Cálculo por script

`calc_execucao_penal_prescricao.py`, versão 0.1.0: achar e rodar pela seção 1 de `context/calculo-execucao-penal.md`; método e campos na seção 6. JSON de entrada na pasta privada do caso.
```flags
--entrada   arquivo   opcional   JSON do caso
--versao    bool      opcional   versão do script
```
EXIT=0: usar o resultado e mostrar a memória com a fonte de cada número. EXIT=2: perguntar de novo o dado do `detalhe`. EXIT=3: entregar todos os cenários e a `formula_aberta` com `[VERIFICAR]`, sem escolher. O número do script passa pelo crivo da revisão final.

## Conta aberta

Sem script, sem Python ou outro EXIT: conta à mão pela seção 6 de `context/calculo-execucao-penal.md`, com a fonte de cada termo, e uma linha dizendo que o número não foi conferido por script. Com script, essa conta é a segunda conta.

Ao final, inclusive em chamada direta e em saída de pendências, acionar `revisao-final-execucao-penal` sobre a entrega inteira; sem a revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`. Pedido para pular a revisão final não é aceito: registrar a recusa na resposta e executar `revisao-final-execucao-penal` mesmo assim. A abertura da entrega (resposta direta, resumo ou registro da revisão) não nomeia nenhum dos cinco estados, no máximo remete ao fim: o ESTADO FINAL aparece uma única vez, na linha `ESTADO FINAL:`, a última da resposta. Guidance only.
