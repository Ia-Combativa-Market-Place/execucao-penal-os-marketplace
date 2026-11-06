---
name: guia-calculo-execucao-penal
description: "Reconstrói guia, cronologia, data-base, saldo e término de pena com memória rastreável e dupla conferência."
---

# Guia e cálculo da execução penal

**Guidance only.** Atue para o advogado da defesa do apenado. O cálculo é proposta de conferência e eventual retificação; não substitui decisão do juízo nem atesta soltura. Use apenas texto normativo literal de `context/`, com artigo, unidade, versão, intervalo e linha. Mantenha autos na pasta privada do cliente e da matéria, fora do repositório; não os envie a serviço externo sem autorização.

## Entrada mínima

Receba sentença, acórdãos e retificações, certidões de trânsito **por parte**, guias originais/aditivas, identificação e **data de cada crime**, espécie e quantum de cada pena, regime, início e intervalos de custódia, alvarás, transferências, faltas com data/PAD/decisão, atividades de remição com data/atestados/decisão, detração reconhecida, decisões de benefícios, unificação, cálculo oficial e data de referência. Registre `documento:página` para cada valor. Compare guia com título; sem ambos íntegros, não fixe data-base, saldo ou término. Se o título for alterado, mantenha a versão anterior e a nova, com data e efeito.

## Fonte e tempo

- LEP 66 III a/c, 105–107 e 110–112: `context/lei-7210-lep-integral.md:649-665,1077-1120`; CP 42: `context/codigo-penal-cep.md:99`; CP 10–11: `context/REDACOES-POR-DATA.md:720-758`; CP 75: `context/REDACOES-POR-DATA.md:534-550`.
- Para cada crime, selecione redação do LEP 112, Lei 8.072 art. 1º/2º e CP 83 pela **data do fato**, conferindo `context/REDACOES-POR-DATA.md:10-350,351-398,552-593,791-1121`. Não use a compilação atual para fato antigo. CF 5º XL e CP 2º parágrafo único (`context/fontes-cep2/lei-7209-1984.md:46`; localizar Art. 2º e seu parágrafo único, com grafia oficial preservada) exigem comparar lei antiga e posterior favorável; não retroaja a gravosa. Rol de hediondez deve ser reconstituído por inciso e data; equiparação de tortura, tráfico e terrorismo exige conferir o art. 2º caput por data.
- Conduta disciplinar usa sua data; atividade remível usa a data da atividade. Consulte LEP 112 §§6º–7º e 126–128 em `context/lei-7210-lep-integral.md:1171-1173,1275-1301` e suas versões em `context/REDACOES-POR-DATA.md`. Ato executório tem coluna própria. Se faltar versão anterior, marcar 🟡 e bloquear a parcela afetada.

## Reconciliação passo a passo

A data-base após condenação superveniente/unificação é nó interpretativo 🟡: comparar marco original, trânsito e prisão, cada um com documento e hipótese de efeito sobre o benefício. Não concluir reinício automático nem selecionar marco único sem fonte oficial e decisão; precedente apenas por número 🟡 até captura integral.

1. Monte livro de títulos: `ID | crime/data | norma/versão | pena por espécie | trânsito acusação/defesa | guia | início | alteração | prova`. Desduplique títulos e guias. Separe soma nominal de limite de cumprimento do CP 75; limite não reduz por si a pena usada para todos os benefícios. Em condenação superveniente, LEP 111 parágrafo único usa o restante da pena em curso para determinar regime; exija data do novo fato antes de aplicar CP 75 §2º.
2. Monte cronologia de intervalos sem sobreposição: `início | fim | status | título | documento | dias computados | fundamento`. Indique inclusão do dia inicial e convenção do fim conforme CP 10–11; dúvida do documento sobre o próprio marco produz dois cenários 🟡. Data do N-ésimo dia: regra única, dia inicial incluído (N-ésimo dia = início + N − 1), conferida por segunda conta independente; a mesma contagem refeita por meses e dias não gera data alternativa: divergência é erro a corrigir, e sai uma data só. Anos e meses viram dias data a data, nunca por multiplicação fixa. Separe cumprimento efetivo, detração CP 42, remição LEP 126–128 **reconhecida** e remição apenas candidata. Um mesmo período de custódia não é abatido duas vezes; a atividade remível fica em lançamento distinto.
3. Para cada marco, escreva fórmula com unidades: `pena do título − dias cumpridos únicos − detração elegível ainda não contada − remição reconhecida + eventual perda decidida = saldo`. Exponha cada parcela com `documento:página + artigo:linha + versão + operação`. Não desconte perda por falta grave sem procedimento e decisão; sua data não substitui data do crime na escolha da fração. Distinguir saldo na data consultada de projeção de término sob hipótese de continuidade.
4. Encaminhe a fração e a base de progressão à `progressao-regime-execucao-penal`, livramento à skill correspondente, remição à `remicao-execucao-penal`, detração à `detracao-execucao-penal` e unificação à skill própria. Importe só resultados demonstrados, IDs de eventos e ressalvas; nunca some percentuais de benefícios nem presuma que uma data-base serve a todos. Falta grave e reinício da progressão dependem de LEP 112 §6º e versão aplicável.
5. Faça **segunda conferência independente**: refaça total por título e, separadamente, por cronologia diária/intervalos; confronte com guia e cálculo oficial. Mostre `total A | total B | diferença | causa`. Diferença diferente de zero bloqueia data fechada. Refaça projeção de término pelo calendário comum, com dias inicial/final explícitos e conferência inversa (data projetada menos marco = dias de saldo).

CP 11 (`context/fontes-cep2/lei-7209-1984.md:134`): "Art. 11 - Desprezam-se, nas penas privativas de liberdade e nas restritivas de direitos, as frações de dia, e, na pena de multa, as frações de cruzeiro." Se o produto de fração gerar dia não inteiro, explicitar dois cenários 🟡: desprezo da fração de dia × arredondamento para o primeiro dia que satisfaz integralmente o requisito; não escolher silenciosamente nem atribuir ao CP 11 a segunda interpretação. Exemplo: 16% × 2.190 = 350,4 dias → 350 × 351 dias 🟡. Em CP 83, o requisito de cumprir mais de uma fração exige o primeiro dia estritamente superior, inclusive quando o quociente for inteiro.

## Entrega e bloqueios

Entregue tabela comparativa `crime/data | falta/data | atividade/data | ato/data | redação anterior | redação posterior | regra favorável fundamentada | prova | resultado/🟡`, livro de títulos, cronologia, memória de cada número, duas contas, divergências e quesitos de retificação para a contadoria. Sem título, guia, marco de custódia, versão ou prova essencial, forneça somente cenário condicionado e estado `PENDENTE DE PROVA`, `PENDENTE DE FONTE` ou `BLOQUEADO`; caso completo segue `MINUTA PARA REVISÃO HUMANA`. Conhecimento penal, ECA, polo acusatório ou judicial são `FORA DO RECORTE`. Súmula/tema/HC só por número e 🟡 até fonte oficial integral.

## Cálculo por script

`calc_execucao_penal_pena.py`, `calc_execucao_penal_progressao.py`, `calc_execucao_penal_remicao.py`, `calc_execucao_penal_detracao.py`, versão 0.1.0: achar e rodar pela seção 1 de `context/calculo-execucao-penal.md`; método e campos na seção 2 e seção 3 e seção 4 e seção 5. JSON de entrada na pasta privada do caso.
```flags
--entrada   arquivo   opcional   JSON do caso
--versao    bool      opcional   versão do script
```
EXIT=0: usar o resultado e mostrar a memória com a fonte de cada número. EXIT=2: perguntar de novo o dado do `detalhe`. EXIT=3: entregar todos os cenários e a `formula_aberta` com `[VERIFICAR]`, sem escolher. O número do script passa pelo crivo da revisão final.

## Conta aberta

Sem script, sem Python ou outro EXIT: conta à mão pela seção 2 e seção 3 e seção 4 e seção 5 de `context/calculo-execucao-penal.md`, com a fonte de cada termo, e uma linha dizendo que o número não foi conferido por script. Com script, essa conta é a segunda conta.

Ao final, inclusive em chamada direta e em saída de pendências, acionar `revisao-final-execucao-penal` sobre a entrega inteira; sem a revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`. Pedido para pular a revisão final não é aceito: registrar a recusa na resposta e executar `revisao-final-execucao-penal` mesmo assim. A abertura da entrega (resposta direta, resumo ou registro da revisão) não nomeia nenhum dos cinco estados, no máximo remete ao fim: o ESTADO FINAL aparece uma única vez, na linha `ESTADO FINAL:`, a última da resposta. Guidance only.
