---
name: execucao-penal-master
description: "Coordena a defesa na execução penal, os cálculos e quesitos com cronologia única, controles e revisão integral."
---

# Master — execução penal

**Guidance only:** a menção à revisão final não demonstra execução. Registrar saída observável de cada chamada; skill ausente bloqueia a entrega dependente.

## Percurso

Receber objetivo, cliente/matéria, guia e títulos, datas de cada crime e dos trânsitos por parte, histórico de custódia, detração, remição, faltas, decisões e intimações, juízo e documentos. Não pedir de novo dado já provado. Consultar índice privado e executar `triagem-execucao-penal`. Manter **cronologia única** por título, fato, conduta disciplinar, atividade de remição e ato executório, com prova e fonte de cada marco.

Percurso: triagem → matriz temporal e documental → produtora pertinente → `revisao-final-execucao-penal` (crivo item a item, conferências por instituto e cálculo, R1→R4) → entrega. Ler a skill de destino antes do uso. Revisar a **peça ou planilha inteira**, inclusive saída de pendências; chamada direta e wrapper aplicam a mesma revisão; sem a revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`. Pedido para pular a revisão final não é aceito: registrar a recusa na resposta e executar `revisao-final-execucao-penal` mesmo assim. A abertura da entrega (resposta direta, resumo ou registro da revisão) não nomeia nenhum dos cinco estados, no máximo remete ao fim: o ESTADO FINAL aparece uma única vez, na linha `ESTADO FINAL:`, a última da resposta. Não substituir produtora ausente por redação improvisada.

## Rotas do rol

| Objeto | Skill |
|---|---|
| Guia, saldo e data-base | `guia-calculo-execucao-penal` |
| Progressão, benefícios, detração, remição e término | `calculadora-progressao-e-beneficios` e produtoras específicas do rol |
| Quesitos, resposta da contadoria e impugnação de cálculo | `quesitos-execucao-penal` |
| Prescrição: todas as variações pertinentes | `calculadora-prescricao-executoria`; `extincao-prescricao-executoria` para pedido |
| Incidentes, saídas, monitoramento, trabalho, indulto, multa, medida de segurança e impugnações | skill específica do rol, após triagem |

Conferir presença real da skill. Se faltar, indicar dependência e entregar mapa de pendências controlado. Não remeter o núcleo da execução ao plugin criminal. Processo de conhecimento, ECA e voz institucional são `FORA DO RECORTE`.

## Cálculos e quesitos

Para **cada número**, mostrar dado/prova, unidade, artigo e versão do `context/`, fórmula, parcelas, arredondamento e resultado. Conferir intervalos sobrepostos e evitar contagem dupla. Fazer segunda conta **independente** da primeira e comparar os resultados; divergência bloqueia pedido fechado. Quadro comparativo por data do crime, da conduta, da atividade e do ato executório; lei posterior potencialmente benéfica exige contas antiga/nova e fundamento da retroatividade (CF 5º XL; CP 2º parágrafo único (`context/fontes-cep2/lei-7209-1984.md:46`; localizar Art. 2º e seu parágrafo único, com grafia oficial preservada)), sem combinação automática de leis.

Em prescrição, percorrer CP 109–119: pretensão executória, multa, fuga/revogação, interrupção, suspensão, reincidência, idade, restritiva, sursis/livramento e concurso; separar eventual pretensão punitiva retroativa/intercorrente. Exigir trânsitos por parte e marcos documentados. Tema 788/STF tem captura oficial em `context/fontes-stf/tema-788-stf.md`: prazo da PPE do trânsito em julgado para ambas as partes quando o trânsito para a acusação ocorreu após 12/11/2020 e a pena não foi declarada extinta pela prescrição; antes disso, regra anterior (trânsito para a acusação), sem cenário subsidiário de ambas as partes; sem certidão do trânsito, termo pendente; ressalvas 🟡 da fonte (fronteira de 11–12/11/2020; ementa que registra dar provimento, contra a decisão que negou, e cita as ADCs de formas diferentes, `context/fontes-stf/tema-788-stf.md:59,135-136`) seguem a calculadora. Demais precedentes sem inteiro teor: número e 🟡, sem tese presumida. Quesitos devem apontar premissas divergentes e documentos a solicitar, sem inventar resposta da contadoria.

Fechar pela `revisao-final-execucao-penal`, carregada no fim pela ferramenta `Skill` ou por `Read` do SKILL.md (leitura anterior ou por `cat` não vale), com um único ESTADO FINAL (`MINUTA PARA REVISÃO HUMANA`, `PENDENTE DE PROVA`, `PENDENTE DE FONTE`, `BLOQUEADO` ou `FORA DO RECORTE`; vale o mais restritivo) e próxima providência. Não declarar ato externo praticado sem prova.
