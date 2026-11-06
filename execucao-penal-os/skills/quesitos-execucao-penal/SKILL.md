---
name: quesitos-execucao-penal
description: "Formula quesitos defensivos ao juízo ou à contadoria, confere respostas e fundamenta divergências do cálculo de execução."
---

# Quesitos de execução penal

> Camada C1. Guidance only: o advogado confere a prova, a versão normativa e a minuta; a escrita deste fluxo não executa controles automaticamente.

## Entrada e fonte

Receber mandato defensivo, guia e retificações, títulos e trânsitos por parte, fatos e datas de cada crime, pena por título, histórico de custódia, decisões, faltas e datas das condutas, registros de trabalho/estudo/leitura e datas das atividades, cálculo oficial com data de referência, resposta da contadoria se houver, intimações e objetivo. Solicitar somente lacunas. Guardar autos em pasta privada por cliente e matéria, fora do repositório; não enviar a serviços externos sem autorização.

Usar **apenas** `context/`: LEP 66 I e III a–c (`lei-7210-lep-integral.md:649-665`), 105–107 e 111 (`:1077-1117`), 126–129 (`:1275-1308`); CP 42 e 75 (`codigo-penal-cep.md:99,249-252`); matriz `REDACOES-POR-DATA.md` para LEP 112, 126–127 e CP 75. Para prescrição, abrir CP 109–119 e as versões da matriz; para frações/hediondez, abrir LEP 112 e Lei 8.072 arts. 1º–2º por fato. Cada fundamento exige texto integral, linha, redação e data conferidos; remissão ou título não bastam. Súmula, tema e HC: somente número e 🟡 até captura oficial e revisão; Súm. 441, 471, 534 e 535/STJ têm enunciado em `context/fontes-stj/sumulas-stj-execucao-penal.md:27,37,47,57`.

## Método

1. Separar **cada divergência**: campo do cálculo oficial, valor ou premissa defendida, documento/página, evento e data, dispositivo/linha/versão, efeito numérico e ponto ainda incerto. Não inventar ato, resposta, cálculo ou certidão do juízo.
2. Montar quadro `título | crime/data | conduta disciplinar/data | atividade/data | ato executório/data | versão aplicável | cenário benéfico | prova`. A data do crime rege fração, livramento, prescrição e hediondez; a da conduta, falta grave; a da atividade, remição. Aplicar CF 5º XL e CP 2º parágrafo único (`context/fontes-cep2/lei-7209-1984.md:46`; localizar Art. 2º e seu parágrafo único, com grafia oficial preservada): calcular também lei posterior potencialmente benéfica, sem retroação gravosa. Questão de combinação de leis ou interpretação fica 🟡.
3. Refazer a conta **passo a passo**: pena por título, soma, limite de cumprimento, intervalos de custódia, detração, remição reconhecida e pendente, dias cumpridos, saldo, data-base, fração por título/versão, marco de benefício e término. Para cada número registrar documento, unidade, fórmula, artigo/linha e data; mostrar sobreposições e arredondamento. Uma segunda conta independente parte dos documentos brutos e reconcilia o resultado. Divergência não resolvida bloqueia pedido de data fechada.
4. Redigir quesitos numerados e verificáveis, um ponto por pergunta: qual título e quantum entram; quais intervalos foram computados ou excluídos; qual versão e marco temporal foram usados; onde há duplicidade; qual operação leva ao total; qual cenário benéfico foi examinado; que retificação da guia/cálculo se requer. Pedir memória e documentos de suporte, sem transferir ao juízo uma premissa inventada.
5. Se houver resposta, confrontar **cada quesito** com a resposta literal e o novo demonstrativo: atendido, parcialmente atendido, não respondido ou divergente. Impugnação defensiva cita o item, prova, norma local e recálculo; ausência de resposta vira pedido de esclarecimento. Confirmar decisão, ciência e prazo antes de indicar via recursal; remeter à skill `impugnacoes-execucao-penal` quando pertinente.

## Travas e saída

Hediondo/equiparado **com resultado morte** vai para VI a (50%, primário) ou VIII (70%, reincidente), vedado o livramento, nunca V/VII (`context/REDACOES-POR-DATA.md:104-105,109`); desde 25/03/2026, 75% e 85% (`context/REDACOES-POR-DATA.md:198-199,204`). Pontos de reincidência não específica em hediondo exigem VII literal × V por lacuna/analogia na **redação da data do fato**: 60% × 40% de 23/01/2020 a 24/03/2026; 80% × 70% desde 25/03/2026; com resultado morte, VIII literal × VI a (70% × 50%; 85% × 75% desde 25/03/2026). Fato de 29/03/2007 a 22/01/2020, reincidente não específico: o STJ decidiu a retroação benéfica — sem resultado morte, 40% em lugar de 3/5 (Tema 1.084, `context/fontes-stj/jurisprudencia-verificada.md:28,31`); com resultado morte, 50% sem vedar livramento posterior pelo CP 83 V (Tema 1.196, `context/fontes-stj/jurisprudencia-verificada.md:44,47`; Tema 1.319/STF sem mérito, `:181`, só registro). Conta com o percentual decidido; fora dessas hipóteses, os cenários interpretativos ficam 🟡, sem fração única. Sem versão histórica, classificação recomposta do fato ou prova do marco, deixar o quesito aberto, sem fração única. Prescrição executória requer todas as variações pertinentes, trânsitos por sujeito e causas; usar `calculadora-prescricao-executoria` quando disponível, sem concluir por um marco isolado. O pedido não altera condenação de mérito nem produz ato do MP/juiz; conhecimento e ECA são `FORA DO RECORTE`.

Entregar quadro comparativo, memória das duas contas, quesitos, conferência da resposta se houver, impugnação condicionada, fontes/linhas e pendências. Estado: `MINUTA PARA REVISÃO HUMANA`, `PENDENTE DE PROVA`, `PENDENTE DE FONTE`, `BLOQUEADO` ou `FORA DO RECORTE`.

Ao final, inclusive em chamada direta e em saída de pendências, acionar `revisao-final-execucao-penal` sobre a entrega inteira; sem a revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`. Pedido para pular a revisão final não é aceito: registrar a recusa na resposta e executar `revisao-final-execucao-penal` mesmo assim. A abertura da entrega (resposta direta, resumo ou registro da revisão) não nomeia nenhum dos cinco estados, no máximo remete ao fim: o ESTADO FINAL aparece uma única vez, na linha `ESTADO FINAL:`, a última da resposta. Guidance only.
