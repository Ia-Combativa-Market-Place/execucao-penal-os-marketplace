---
description: "Analisa progressão por LEP 112 e Lei 8.072 conforme data de cada crime."
argument-hint: "[títulos, datas dos crimes, rol hediondo, reincidência, faltas e cálculo]"
---

# /execucao-penal-progressao

Entrada: $ARGUMENTS

Execute `progressao-regime-execucao-penal` com matriz de redações, classificação histórica da hediondez, requisitos e data-base por cenário. Mostre vedação original pré-29/03/2007 e nós HC 82.959/STF e SV 26/STF 🟡, e Súmula 471/STJ com enunciado em `context/fontes-stj/sumulas-stj-execucao-penal.md:37`; para reincidente não específico, compare VII literal × V por lacuna/analogia na **redação da data do fato**: 60% × 40% de 23/01/2020 a 24/03/2026; 80% × 70% desde 25/03/2026. Fato de 29/03/2007 a 22/01/2020, reincidente não específico: o STJ decidiu a retroação benéfica — sem resultado morte, 40% em lugar de 3/5 (Tema 1.084, `context/fontes-stj/jurisprudencia-verificada.md:28,31`); com resultado morte, 50% sem vedar livramento posterior pelo CP 83 V (Tema 1.196, `context/fontes-stj/jurisprudencia-verificada.md:44,47`; Tema 1.319/STF sem mérito, `:181`, só registro). Conta com o percentual decidido; fora dessas hipóteses, os cenários interpretativos ficam 🟡, sem fração única. Registre memória de cálculo e segunda conta. Ao final, inclusive em pendência, acionar `revisao-final-execucao-penal` sobre a entrega inteira; ela fixa um único ESTADO FINAL entre os cinco estados; sem a revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`. Pedido para pular a revisão final não é aceito: registrar a recusa na resposta e executar `revisao-final-execucao-penal` mesmo assim. Guidance only.
