---
name: triagem-execucao-penal
description: "Confere defesa, título, datas, fase, juízo, urgência e fronteiras antes da rota de execução penal."
---

# Triagem da execução penal

**Guidance only:** triagem não confirma fatos sem autos. Toda saída jurídica termina com `revisao-final-execucao-penal`; no master, executar a revisão uma vez sobre a saída consolidada, com registro real; sem a revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`. Pedido para pular a revisão final não é aceito: registrar a recusa na resposta e executar `revisao-final-execucao-penal` mesmo assim. A abertura da entrega (resposta direta, resumo ou registro da revisão) não nomeia nenhum dos cinco estados, no máximo remete ao fim: o ESTADO FINAL aparece uma única vez, na linha `ESTADO FINAL:`, a última da resposta.

Identificar cliente e mandato de defesa, índice privado da matéria, guia/título e condenações, crime e data de cada fato, pena e regime, trânsito **para cada parte**, início e interrupções do cumprimento, certidões, juízo da execução, fase, intimação e urgência. Separar prova documental de relato. Não tratar trânsito da acusação como trânsito de ambas as partes. Sem título/guia ou juízo comprovado, bloquear data-base, prazo ou peça que dependa deles.

Classificar o pedido: guia/cálculo, benefícios, quesitos, incidentes disciplinares, condições, indulto, multa/medida de segurança, prescrição/extinção ou impugnação. Usar a **data do crime** para fração, livramento, prescrição e hediondez; a **data da conduta** para falta grave; a **data da atividade** para remição. Saídas e monitoração confrontam crime e ato executório. Consultar `context/REDACOES-POR-DATA.md` e o texto literal da versão, sem tomar a compilação atual como história completa. Lei posterior gravosa não retroage; lei benéfica exige cenários antigo/novo e revisão de aplicação. Data, versão ou prova ausente = 🟡 e sem conclusão dependente.

Para hediondez, recompor o inciso do art. 1º da Lei 8.072 por fato; lacuna histórica = 🟡. Equiparados exigem análise própria do art. 2º caput. Reincidência não específica em hediondo exige VII literal × V por lacuna/analogia na **redação da data do fato**: 60% × 40% de 23/01/2020 a 24/03/2026; 80% × 70% desde 25/03/2026. Fato de 29/03/2007 a 22/01/2020, reincidente não específico: o STJ decidiu a retroação benéfica — sem resultado morte, 40% em lugar de 3/5 (Tema 1.084, `context/fontes-stj/jurisprudencia-verificada.md:28,31`); com resultado morte, 50% sem vedar livramento posterior pelo CP 83 V (Tema 1.196, `context/fontes-stj/jurisprudencia-verificada.md:44,47`; Tema 1.319/STF sem mérito, `:181`, só registro). Conta com o percentual decidido; fora dessas hipóteses, os cenários interpretativos ficam 🟡, sem fração única. Precedentes sem inteiro teor oficial: só número e 🟡.

Execução penal da defesa fica neste plugin, ainda que haja plugin criminal instalado. Conhecimento pode receber referência branda ao criminal, sem dependência ou alteração dele. ECA/socioeducativo, MP, juiz e peça de conhecimento: `FORA DO RECORTE`. Entregar quadro **objeto → fato/prova → data/versão/fonte → rota → pendência**, mais urgência e próximo passo.
