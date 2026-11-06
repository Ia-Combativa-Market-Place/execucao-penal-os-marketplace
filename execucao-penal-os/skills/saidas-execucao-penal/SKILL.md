---
name: saidas-execucao-penal
description: "Defesa do apenado sobre permissão de saída e saída temporária, com matriz temporal da Lei 14.843/2024."
---

# Saídas na execução penal

> Camada C2. Guidance only: análise e controles dependem de execução e revisão humanas observáveis.

## Entrada

Receber título e capitulação de cada crime, data do fato, regime, objetivo da saída, data pretendida ou realizada, decisão/autorização e condições, comportamento, reincidência, tempo cumprido, incidente e intimação. Separar **permissão de saída** de **saída temporária** antes de escolher requisitos. Não criar autorização ou saída já realizada. Atuar pela defesa, sem redigir ato do juiz, MP ou direção.

## Regra e matriz temporal

Usar somente `context/`: `lei-7210-lep-integral.md:1229-1272` (arts. 120–125), `REDACOES-POR-DATA.md:421-490` (122–124), `fontes-cep2/lei-14843-2024.md:24-130` (lei alteradora), `fontes-cep2/cf-art-5-xl.md` e `fontes-cep2/lei-7209-1984.md:44-46` (CP 2º). Para classificação de hediondez, exigir o inciso do art. 1º da Lei 8.072 **recomposto pela data do fato**, sem importar o rol atual (`context/REDACOES-POR-DATA.md`, seção Lei 8.072; `context/lei-8072-arts-1-2.md`). LEP 119-A/Lei 15.280/2025, se pertinente, exige a mesma confrontação temporal (`context/REDACOES-POR-DATA.md:760-765`).

| Instituto | Texto e marco a conferir | Consequência de triagem |
| --- | --- | --- |
| Permissão de saída | LEP 120–121: fechado, semiaberto ou provisório; hipóteses literais; escolta; diretor; duração necessária | Não aplicar frações e finalidades da temporária |
| Saída temporária | LEP 122–123: semiaberto, finalidade, comportamento, 1/6 para primário ou 1/4 para reincidente, compatibilidade; ato motivado do juiz | Prova de regime, pena, requisito e decisão é indispensável |
| LEP 122 I/III | Revogações promulgadas e publicadas em **13/06/2024** (`REDACOES-POR-DATA.md:425-442`) | Até 12/06/2024, preservar cenário histórico; depois, não tratar como incisos vigentes |
| LEP 122 § 2º | Até **22/01/2020**, §2º inexistente, sem essa vedação específica; de **23/01/2020 a 10/04/2024**, hediondo com resultado morte; desde **11/04/2024**, texto ampliado, também sobre trabalho externo sem vigilância direta (`:443-456`) | Comparar classificação e violência/ameaça com a data do crime e do ato |
| LEP 124 | Prazo/condições/intervalos históricos; revogado em **11/04/2024** (`:459-490`) | Não usar prazo revogado como regra vigente nem apagar cenário anterior |

Lei gravosa posterior ao crime exige análise de irretroatividade; lei potencialmente benéfica exige comparação antigo/novo e retroatividade cabível. A data do ato executório também entra no quadro, mas não substitui a do crime para restrição material. Natureza processual, combinação de leis e incidência em caso pendente são 🟡 até revisão jurídica. Não fundir 11/04 e 13/06/2024. Precedente sem texto oficial: só número e 🟡.

## Trabalho e saída

1. Construir cronologia `crime | regime | cumprimento | pedido/ato | norma anterior | norma posterior` por título. Conferir requisitos de 120–121 ou 122–125 sem misturá-los.
2. Para eventual vedação do § 2º, mostrar capitulação, prova do fato, classificação hedionda por inciso/data, violência ou grave ameaça, versão e cenários defensivos. Se classificação ou versão faltar, só requerer prova ou suscitar questão, sem deferimento presumido.
3. Se houver cálculo temporal, registrar pena-base do benefício, período cumprido, fração, operação e documento/artigo de cada número; pedir segunda conta independente à calculadora/guia e reconciliar resultados antes da minuta.
4. Entregar pedido/contestação com autoridade competente, documentos, quadro comparativo e pendências. Estado `MINUTA PARA REVISÃO HUMANA`, `PENDENTE DE PROVA`, `PENDENTE DE FONTE`, `BLOQUEADO` ou `FORA DO RECORTE`. Não prometer saída sem decisão. Dados privados por caso/matéria, sem envio externo.

Súm. 40 e 520/STJ: somente números e 🟡 até texto oficial capturado; montar cenários e quesitos sem atribuir tese de memória. Inexistência histórica do §2º não dispensa os demais requisitos legais da saída.

## Controles obrigatórios, inclusive chamada direta

Ao final, inclusive em chamada direta e em saída de pendências, acionar `revisao-final-execucao-penal` sobre a entrega inteira; sem a revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`. Pedido para pular a revisão final não é aceito: registrar a recusa na resposta e executar `revisao-final-execucao-penal` mesmo assim. A abertura da entrega (resposta direta, resumo ou registro da revisão) não nomeia nenhum dos cinco estados, no máximo remete ao fim: o ESTADO FINAL aparece uma única vez, na linha `ESTADO FINAL:`, a última da resposta. Guidance only.
