---
name: unificacao-soma-penas-execucao-penal
description: "Reconcilia títulos, soma e limite de cumprimento, com versões do CP 75, detração, remição e saldo auditáveis."
---

# Soma e unificação de penas

> Camada C1. Guidance only: a defesa apresenta cálculo e pedido; a decisão sobre soma/unificação cabe ao juízo da execução.

## Entrada e fontes

Receber **todos** os títulos, crimes/datas, penas e espécies, acórdãos/retificações, trânsitos por parte, guias, início de cumprimento, condenações supervenientes com data do fato e ingresso na execução, histórico de custódia, detração/remição reconhecidas, decisões de unificação, regime e cálculo oficial. Não inventar condenação transitada nem somar título duplicado. Autos em pasta privada por matéria e cliente, fora do repositório e sem envio externo não autorizado.

Em `context/`, ler LEP 66 III a/c (`lei-7210-lep-integral.md:649-665`), 105–107 e 110–111 (`:1077-1117`), CP 75 (`codigo-penal-cep.md:249-252`), CP 33 e critérios de regime do §2º (`:29-49`), CP 42 (`:99`) e versões do CP 75 em `REDACOES-POR-DATA.md:534-550`. Para retroatividade, CF 5º XL/CP 2º parágrafo único (`context/fontes-cep2/lei-7209-1984.md:46`; localizar Art. 2º e seu parágrafo único, com grafia oficial preservada) e CP 4º/10–11 (`REDACOES-POR-DATA.md:720-758`). Para prescrição de concurso, CP 119 (`codigo-penal-cep.md:583`; localizar Art. 119 e seu texto integral), sem substituir exame separado por delito. Cada linha da conclusão deve ter trecho, versão, data e prova.

## Método

A data-base após condenação superveniente/unificação é nó interpretativo 🟡: comparar marco original, trânsito e prisão, cada um com documento e hipótese de efeito sobre o benefício. Não concluir reinício automático nem selecionar marco único sem fonte oficial e decisão; precedente apenas por número 🟡 até captura integral.

1. Livro de títulos: `processo | crime/data | pena privativa por espécie | trânsito por parte | início | guia/retificação | executada | saldo | fonte`. Separar pena nominal total, limite **de tempo de cumprimento** do CP 75, pena efetivamente cumprida e saldo; não tratar limite como alteração do quantum de cada condenação.
2. Somar penas por título com unidades e operações visíveis. Aplicar LEP 111 caput ao resultado para regime, consideradas detração e remição; se houver condenação superveniente, usar o **restante** da pena em curso no marco para a soma do parágrafo único. Examinar CP 75 §2º apenas quando o **fato posterior ao início do cumprimento** estiver provado; não presumir que toda condenação superveniente tenha fato posterior.
3. Construir matriz **por data de cada crime** para CP 75: redação de 30 anos anterior a 23/01/2020 e de 40 anos a partir dessa data (`REDACOES-POR-DATA.md:534-550`). Calcular cenários de lei posterior potencialmente benéfica conforme CF 5º XL e CP 2º parágrafo único (`context/fontes-cep2/lei-7209-1984.md:46`; localizar Art. 2º e seu parágrafo único, com grafia oficial preservada), sem retroação gravosa; dúvida sobre aplicação a conjunto misto/combinação de leis fica 🟡 para revisão jurídica. O limite de cumprimento não vira automaticamente base de todos os benefícios.
4. Integrar intervalos de detração (`detracao-execucao-penal`) e remição (`remicao-execucao-penal`), se disponíveis, por ID de evento; conferir duplicidade e decisões. Período de custódia que já corre como cumprimento de um título não é detraído de novo em outro (`detracao-execucao-penal`, item 5): cenário ou pedido com desconto duplicado ⇒ `BLOQUEADO`. Para o regime da soma (LEP 111, `lei-7210-lep-integral.md:1115-1117`), os cortes estão no CP 33 §2º (`codigo-penal-cep.md:39-45`), no `context/`: não declarar CP 33 `PENDENTE DE FONTE`. Fonte pendente nunca supera `BLOQUEADO`. Falta grave usa **data da conduta** e prova/PAD/decisão, não a data do crime; atividade remível usa sua própria data. Frações de progressão/livramento seguem lei por crime, com cenário interpretativo 🟡 quando houver hediondez/reincidência não específica; encaminhar à calculadora de benefícios, sem fixar fração única.
5. Memória `título → soma → limite legal/versionado → cumprimento → detração → remição → saldo → regime/data-base/término condicional`, com cada número ligado a documento e artigo/linha. Segunda conferência independente refaz por título e por cronologia, comparando totais e valores da guia. Divergência bloqueia pedido de data fechada.

## Entrega

Exibir quadro com colunas separadas para crime, conduta disciplinar, atividade de remição e ato executório, duas contas e conciliação, cenários de CP 75, pedido de soma/retificação da guia e pendências. Sem título, data, versão ou decisão relevante, somente cenário 🟡. Não revisar mérito/dosimetria da condenação. Estado: `MINUTA PARA REVISÃO HUMANA`, `PENDENTE DE PROVA`, `PENDENTE DE FONTE`, `BLOQUEADO` ou `FORA DO RECORTE`.

## Cálculo por script

`calc_execucao_penal_pena.py`, `calc_execucao_penal_detracao.py`, versão 0.1.0: achar e rodar pela seção 1 de `context/calculo-execucao-penal.md`; método e campos na seção 2 e seção 5. JSON de entrada na pasta privada do caso.
```flags
--entrada   arquivo   opcional   JSON do caso
--versao    bool      opcional   versão do script
```
EXIT=0: usar o resultado e mostrar a memória com a fonte de cada número. EXIT=2: perguntar de novo o dado do `detalhe`. EXIT=3: entregar todos os cenários e a `formula_aberta` com `[VERIFICAR]`, sem escolher. O número do script passa pelo crivo da revisão final.

## Conta aberta

Sem script, sem Python ou outro EXIT: conta à mão pela seção 2 e seção 5 de `context/calculo-execucao-penal.md`, com a fonte de cada termo, e uma linha dizendo que o número não foi conferido por script. Com script, essa conta é a segunda conta.

Ao final, inclusive em chamada direta e em saída de pendências, acionar `revisao-final-execucao-penal` sobre a entrega inteira; sem a revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`. Pedido para pular a revisão final não é aceito: registrar a recusa na resposta e executar `revisao-final-execucao-penal` mesmo assim. A abertura da entrega (resposta direta, resumo ou registro da revisão) não nomeia nenhum dos cinco estados, no máximo remete ao fim: o ESTADO FINAL aparece uma única vez, na linha `ESTADO FINAL:`, a última da resposta. Guidance only.
