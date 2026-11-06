---
name: monitoracao-eletronica-execucao-penal
description: "Defesa do apenado sobre imposição, alteração, cumprimento e alegada violação de monitoração eletrônica."
---

# Monitoração eletrônica na execução penal

> Camada C2. Guidance only: a existência desta instrução não prova que controle ou revisão ocorreu.

## Entrada e limites

Receber título, data e classificação de cada crime, decisão que impôs monitoração, fundamento e condições precisas, ciência e instrução ao apenado, datas dos atos executórios, registros técnicos auditáveis e eventual notificação/defesa. Registrar objetivo: impor, alterar, revogar ou contestar incidente. Não inferir localização, alerta, rompimento ou intenção de descumprir sem logs íntegros e cadeia documental. Defesa do apenado apenas; não emitir decisão judicial ou laudo técnico.

## Corpus e versão

Ler `context/lei-7210-lep-integral.md:1403-1461` (arts. 146-B–E), `:1185-1193` (art. 115), `:1331-1340` (condições do livramento), `context/REDACOES-POR-DATA.md:510-535` (146-B antes/depois de 11/04/2024) e `context/fontes-cep2/lei-14843-2024.md:65-115`. A lei de 2024 inseriu LEP 146-B VI–VIII e 146-C parágrafo único VIII–IX, além de mexer em condições de regime aberto, livramento e saídas; cotejar também os respectivos dispositivos quando forem o benefício de origem. Para art. 146-E, examinar redação e vigência da Lei 15.280/2025 em `context/fontes-cep2/lei-15280-2025.md` antes de tratar fiscalização como obrigatória.

Montar matriz com **data do crime** e **data do ato de imposição/violação** em colunas distintas. Identificar o texto anterior e o posterior, sua vigência e eventual consequência gravosa/benéfica; CF 5º XL (`context/fontes-cep2/cf-art-5-xl.md`) e CP 2º (`context/fontes-cep2/lei-7209-1984.md:44-46`) exigem não retroagir gravame e comparar benefício posterior. Natureza da medida e aplicação intertemporal discutível ficam 🟡, com cenários e revisão jurídica, sem automatismo. Incisos vetados do 146-B ou 146-C não são autorização.

## Análise e entrega

1. Relacionar hipótese legal específica, regime/benefício real, decisão, condições individualizadas, ciência e prova de execução. O art. 146-B usa faculdade judicial nas hipóteses literais; não converter possibilidade em imposição genérica.
2. Para alegada violação, confrontar condição efetivamente comunicada com registros verificáveis, falha técnica, oportunidade de explicação e defesa. LEP 146-C requer oitiva do MP e defesa para consequências, a critério do juiz; distinguir advertência, regressão, revogação de saída/domiciliar/livramento e conversão de restritiva conforme a versão. Art. 146-D admite revogação da monitoração nas hipóteses próprias; não confundir com revogação de benefício.
3. Produzir matriz `fato alegado | documento/log | condição | artigo/redação/data | resposta defensiva | pendência`. Se houver cálculo de prazo/pena afetado, cada número deve ter documento, artigo e operação, com segunda conta independente e divergência registrada.
4. Entregar requerimento ou contestação condicionada, sem inventar geolocalização, infração ou deferimento. Estados: `MINUTA PARA REVISÃO HUMANA`, `PENDENTE DE PROVA`, `PENDENTE DE FONTE`, `BLOQUEADO`, `FORA DO RECORTE`. Falta de decisão, ciência, versão aplicável ou registro indispensável impede conclusão dependente. Súmula/tema/HC sem texto oficial: somente número e 🟡. Dados em pasta privada do caso/matéria.

## LEP 146-E e 146-C: intervalos separados

Ler `fontes-cep2/lei-14994-2024.md:146-148`, `fontes-cep2/lei-15280-2025.md`, `fontes-cep2/lei-14843-2024.md:104-115` e matriz `REDACOES-POR-DATA.md:1400-1440` (146-C/146-E).

| Data do crime | LEP 146-E a confrontar com a data do ato |
| --- | --- |
| Até 09/10/2024 | Dispositivo inexistente |
| 10/10/2024 a 07/12/2025 | Redação de origem: feminicídio |
| Desde 08/12/2025 | Feminicídio e crimes contra a dignidade sexual |

Não aplicar expansão posterior gravosa a fato anterior; natureza jurídica e incidência intertemporal ficam 🟡, com cenários. LEP 146-C parágrafo único VIII–IX foi inserido pela Lei 14.843/2024 em 11/04/2024; antes desse marco, os incisos não existiam. Conferir benefício de origem, data do crime e da suposta violação; não retroagir consequência gravosa. Nenhuma matriz dispensa decisão individualizada e defesa.

## Controles obrigatórios, inclusive chamada direta

Ao final, inclusive em chamada direta e em saída de pendências, acionar `revisao-final-execucao-penal` sobre a entrega inteira; sem a revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`. Pedido para pular a revisão final não é aceito: registrar a recusa na resposta e executar `revisao-final-execucao-penal` mesmo assim. A abertura da entrega (resposta direta, resumo ou registro da revisão) não nomeia nenhum dos cinco estados, no máximo remete ao fim: o ESTADO FINAL aparece uma única vez, na linha `ESTADO FINAL:`, a última da resposta. Guidance only.
