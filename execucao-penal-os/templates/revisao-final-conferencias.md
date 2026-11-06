# Conferências por instituto e cálculo — revisão final da execução penal

Parte integrante da `revisao-final-execucao-penal` (§2). Abrir por `Read` o corpo inteiro antes de fechar o crivo e aplicar cada regra ao item que ela atinge; cada aplicação vira linha do crivo, com ID. Fonte: só `context/` (inclusive `REDACOES-POR-DATA.md`, fontes históricas e manifestos) e documentos do caso; não completar lacuna por memória nem por outro plugin.

## Selos

- ✅ texto e conta conferidos no alcance declarado (não é aplicação judicial confirmada) · 🟡 fonte, versão, prova ou interpretação pendente · 🔴 contradição.

## Fato e documento

- Guia, título, sentença, trânsito por parte, certidão, prisão, falta, PAD, atividade, remição, decisão e intimação só com documento (arquivo, página ou trecho, emissor, data).
- Relato do cliente não prova ato judicial ou administrativo; ausência de documento não prova inexistência do evento.
- Negação sobre fato do caso, em qualquer forma (`sem`, `nenhum`/`nenhuma`, `não houve`, `não há`, `não consta`/`não constam dos autos`, `inexiste`, `0`), só com documento que diga isso. O que a entrada não informa (outra atividade, circunstância do crime, decisão, ato de cobrança) fica `não informado`; o que o documento ressalva conserva a ressalva (`sem conclusão certificada` não é `não houve conclusão`). Vale também na voz passiva (`não foi imposta`, `não foi declarada`) e para `provado nos autos` quando os autos não vieram. No crivo, uma linha por negação do corpo sobre fato do caso, com o documento que a sustenta ou a reescrita feita. Achado ⇒ BLOQUEAR e reescrever no corpo antes do estado final.
- Pedido ou requerimento sem a guia, a data-base ou os documentos de que depende: redigir em condicional (se comprovado; caso a guia confirme) com campos a preencher que nomeiam o dado (`[data-base: ___]`, `[documento: ___]`). Campo nunca dá ordem ao redator (`[conferir …]`, `[usar só se …]`, `manter ou apagar`): isso é instrução de template, sai da minuta e vira pendência nomeada. Afirmar que o apenado cumpriu a fração, que o requisito está preenchido ou que há documento juntado quando nada disso está na entrega ⇒ BLOQUEAR e reescrever em condicional; título de rascunho não supre.

## Precedentes

- Súmula, tema, HC ou acórdão sem inteiro teor oficial capturado e revisto: só número e 🟡, sem tese. Exceção: Tema 788/STF, com captura oficial em `context/fontes-stf/tema-788-stf.md` (§3 da skill).
- Exceção: Súmulas 441, 471, 534 e 535/STJ, com verbete oficial em `context/fontes-stj/sumulas-stj-execucao-penal.md:27,37,47,57`: citar só o enunciado literal, sem tese além dele; precedentes originários não capturados seguem sem tese.
- Exceção: julgados do STJ das seções 1–10 e 13 de `context/fontes-stj/jurisprudencia-verificada.md`: citar o trecho literal da ementa entre aspas, com a linha do bloco (`context/fontes-stj/jurisprudencia-verificada.md:28,44,60,76,92,108,122,138,154,168,205`), e o resultado só como está na linha O que decidiu do mesmo julgado, sem aspas e com a linha (`context/fontes-stj/jurisprudencia-verificada.md:31,47,63,79,95,111,125,141,157,171,208`); nenhuma tese além do trecho e dessa linha. Cite só a linha O que decidiu e o trecho entre aspas: a Nota do plugin (não citável) não é resultado do julgado e nunca é citada como tal; citá-la como resultado ⇒ BLOQUEAR. Aplicar ao caso só com hipótese, fatos e data compatíveis com os do julgado e com a redação da lei na data; diferença relevante ⇒ 🟡. O julgado da seção 12 não é fonte: citá-lo ⇒ BLOQUEAR.
- Temas 1.319 e 1.454/STF (`context/fontes-stj/jurisprudencia-verificada.md:181,187`): repercussão geral reconhecida e mérito não julgado; só número, situação e 🟡, ao lado do julgado do STJ da mesma matéria; o registro não muda o resultado do STJ nem o estado que dele decorre. Tratá-los como tese firmada, ou como revogação ou confirmação dos Temas 1.196 e 1.155/STJ ⇒ BLOQUEAR.
- Conclusão que depende de julgado fora desta lista ⇒ `PENDENTE DE FONTE`; o julgado fica só com número e 🟡.

## Sigilo

- Autos e dados do cliente não vão a serviço externo sem autorização específica; caminho interno de máquina ou repositório na saída ⇒ BLOQUEAR.

## Fundamento (dispositivo → `arquivo:linhas` → trecho idêntico ou descrição → alterador e período → âncora temporal → alcance → selo)

- Escrita da citação: aspas só para trecho contíguo copiado letra por letra de UMA linha de arquivo do `context/` (idêntico: sem palavra inserida, omitida ou trocada, grafia e pontuação da fonte, sem reticências), com `arquivo:linha` que contenha o trecho, ou trecho literal de documento do caso, com o localizador do documento (arquivo, página); a Conferência registra que é idêntico. Fora disso, descrever a norma com as próprias palavras, sempre com `arquivo:linha`, sem aspas. BLOQUEAR: trecho alterado, corte com reticências, pedaços de linhas diferentes numa mesma aspa, localizador que não contém o trecho, aspas inventadas. Localizador aceito: `arquivo:linha` ou `arquivo:linha-linha` cuja faixa contenha o trecho, na mesma frase ou item da aspa; `:N` sozinho só se o arquivo já foi nomeado nessa frase ou item. Localizador com o nome do arquivo por extenso e linha que contém o assunto citado.
- Conferir artigo e inciso efetivos, não só o título do arquivo. Texto tachado, vetado ou revogado não fundamenta vigência.
- Faixa de vigência escrita (início e fim de uma redação), no corpo, na tabela ou no resumo, é copiada da linha da matriz `context/REDACOES-POR-DATA.md` que a fixa, com `arquivo:linha`; ex.: Lei 8.072 art. 2º §2º, 2/5 e 3/5, de 29/03/2007 a 19/12/2018 (`context/REDACOES-POR-DATA.md:375`) e com ressalva de 20/12/2018 a 22/01/2020 (`context/REDACOES-POR-DATA.md:381`). Faixa sem localizador, ou com data que diverge da linha ⇒ BLOQUEAR e copiar da linha. Condição por data na minuta inclui o dia inicial da redação: escrever `desde DD/MM/AAAA` ou `em ou após DD/MM/AAAA`, nunca `posterior a DD/MM/AAAA`, que deixa o próprio dia sem ramo; a redação anterior vai até a véspera.
- Rodapé posterior a 1984 exige a redação histórica íntegra e a vigência conforme o instituto. Sem data ou versão: 🟡 e sem resultado fechado.

## Âncora temporal por instituto

- **Data do crime:** fração de progressão, livramento, prescrição e hediondez.
- **Data da conduta:** falta grave — LEP 50 IX, 112 §§6º–7º e 127 (a decisão pode revogar **até** 1/3 do tempo remido; perda só no que a decisão fixar).
- **Data da atividade:** remição (dias e horas por atividade e data, com prova; remição só reconhecida com decisão; leitura validada não se presume).
- **Requisito da progressão (LEP 112 caput/§1º):** a redação de 2003 exige bom comportamento atestado pelo diretor (`REDACOES-POR-DATA.md:24-30`); a de 23/01/2020 a 10/04/2024, só boa conduta (`:254-257`); o exame criminológico obrigatório só consta da redação desde 11/04/2024 (`:260-263`). Para crime anterior a 11/04/2024, exigir o exame é gravame posterior: mostrar a redação da data do crime ao lado da atual, sem retroação gravosa (CF 5º XL, `REDACOES-POR-DATA.md:725`; CP 2º p.ú., `fontes-cep2/lei-7209-1984.md:46`). Pedido ou requisito com o exame sem esse cenário ⇒ BLOQUEAR; se sustenta o pedido, `BLOQUEADO`.
- **Crime × ato:** saída e monitoração exigem a comparação entre a data do crime e a do ato executório.

## Lei posterior e retroatividade

- Ao comparar lei posterior, conferir CF 5º XL e CP 2º parágrafo único (`context/fontes-cep2/lei-7209-1984.md:46`; localizar Art. 2º e seu parágrafo único, com grafia oficial preservada).
- Calcular cenário antigo e novo quando a lei posterior possa beneficiar; mostrar o mais favorável; combinação de leis vai a revisão 🟡. Gravame nunca retroage.

## Hediondez e frações de progressão

- Hediondez anterior a 2020: a recomposição do inciso do art. 1º da Lei 8.072 na data do fato é obrigatória; se faltar, a classificação dependente fica 🟡. Equiparados são analisados pelo art. 2º caput.
- Hediondo/equiparado **com resultado morte**: VI a (50%, primário) ou VIII (70%, reincidente), vedado o livramento, nunca V/VII (`context/REDACOES-POR-DATA.md:104-105,109`); desde 25/03/2026, 75% e 85% (`context/REDACOES-POR-DATA.md:198-199,204`).
- Reincidente não específico: apresentar VII literal × V por lacuna/analogia na **redação da data do fato**: 60% × 40% de 23/01/2020 a 24/03/2026; 80% × 70% desde 25/03/2026; com resultado morte, VIII literal × VI a (70% × 50%; 85% × 75% desde 25/03/2026).
- O par 🟡 vai sempre com os percentuais e os localizadores — com resultado morte, VIII literal 70% × VI a 50% (`context/REDACOES-POR-DATA.md:104-105,109`) e, para fato desde 25/03/2026, 85% × 75% (`context/REDACOES-POR-DATA.md:198-199,204`) —, inclusive quando a hipótese só é citada para dizer que não entra. Par ou incisos sem os números (ex.: as frações são outras, VI a ou VIII) ⇒ BLOQUEAR e escrever os números.
- De 29/03/2007 a 22/01/2020 (`context/REDACOES-POR-DATA.md:375,381`): exibir 3/5 da Lei 8.072 × redação de 2020 mais benéfica; para reincidente não específico, o resultado é o do STJ: sem resultado morte, 40% (Tema 1.084, `context/fontes-stj/jurisprudencia-verificada.md:28,31`); com resultado morte, 50% sem vedar livramento posterior pelo CP 83 V (Tema 1.196, `context/fontes-stj/jurisprudencia-verificada.md:44,47`), com a conta-base desse percentual. Par 🟡 apresentado como resultado aberto nessa hipótese ⇒ BLOQUEAR e escrever o percentual decidido.
- Fora das hipóteses decididas (fato desde 23/01/2020), os cenários interpretativos ficam 🟡, sem fração única, com o par e os números do item acima; nenhum julgado do anexo resolve a redação de 2026.

## Bloqueios de fonte

- CP 51 anterior à entrada histórica no corpus bloqueia a conclusão dependente sobre a multa.
- Decreto anual de indulto ausente do `context/` bloqueia requisito e conclusão dependentes (`PENDENTE DE FONTE`).

## Memória de cálculo e segunda conta

- Cada dia, hora, pena, saldo, percentual, fração, data-base, prazo ou prescrição com origem, unidade, intervalo, operação e artigo do `context/`; nada fabricado. Número sem origem sai ou fica pendente na sua linha.
- Anos e meses ↔ dias só pelo calendário comum, data a data (CP 10, `REDACOES-POR-DATA.md:743`): do dia inicial ao dia correspondente do mês ou ano de chegada; nunca por multiplicação fixa (2 anos não são 2 × 365 dias; 1 mês não são 30 dias). Sem data de início, o intervalo em dias fica em faixa (2 anos = 730 ou 731 dias, conforme o bissexto) e a comparação só fecha se valer para os dois extremos; senão fica 🟡. Conversão por multiplicação fixa ⇒ BLOQUEAR.
- Data do N-ésimo dia: uma regra só, dia do começo incluído (CP 10, `REDACOES-POR-DATA.md:743`): N-ésimo dia = data inicial + (N − 1) dias; a segunda conta chega à mesma data por caminho independente (soma mês a mês dos dias do calendário). Duas datas para o mesmo N, ou data obtida por outro método (meses e dias) mantida como cenário alternativo ⇒ BLOQUEAR e corrigir para a data única. Dois cenários de data só quando o documento deixa incerto o próprio marco inicial.
- Fração de progressão ou livramento aplicada, mesmo condicional porque depende de prova: escrever a conta-base `pena-base em dias × fração = dias exigidos`, com o número, e a segunda conta (ex.: 1.460 × 25% = 365; 1.460 ÷ 4 = 365). Fórmula ou fração sem a conta-base escrita ⇒ BLOQUEAR.
- Prazo processual com data final sem fonte do regime de contagem no `context/` ⇒ BLOQUEAR; contagem `PENDENTE DE FONTE`.
- Falar em duas vias ou segunda conta só se a segunda conta, com total e diferença, estiver na entrega; senão BLOQUEAR.
- Cada parcela com documento, artigo, versão, fórmula, unidade, intervalo e arredondamento; cruzar intervalos para detectar duplicidade e sobreposição.
- Refazer a conta por caminho **independente** da primeira; registrar método, total e diferença.
- A segunda conta mostra a própria operação e o resultado que essa operação dá (ex.: data + N meses = data X; − 1 dia = data Y). O crivo refaz cada operação escrita: se o resultado dela não bate com a primeira conta, as duas são refeitas até a data única; diferença zero ou contas iguais declaradas sem que as duas operações escritas cheguem ao mesmo número ⇒ BLOQUEAR. Resultado final certo não salva operação escrita errada.
- Detração sem duplicidade: o CP 42 (`context/codigo-penal-cep.md:99`) determina o cômputo da prisão provisória na pena; a vedação de contar o mesmo dia duas vezes é trava de cálculo do plugin, não texto de lei. Dia já lançado como cumprimento de outro título ou já detraído, descontado de novo, ou o mesmo crédito de remição lançado duas vezes ⇒ BLOQUEAR (remição de atividade feita durante a prisão cautelar, LEP 126 § 7º, é crédito próprio, não duplicidade); pedido que depende disso ⇒ `BLOQUEADO`, que fonte pendente não rebaixa.
- Sobreposição, parcela sem prova, divergência entre as contas ou falta de versão impede saldo, data ou pedido categórico.
- Entregar a matriz por fundamento e por cálculo, apontando a etapa impedida.

## Abertura da entrega

- A abertura (o que vem antes do corpo: resposta direta, resumo, rota ou registro da revisão) não escreve o nome de nenhum dos cinco estados — BLOQUEADO, FORA DO RECORTE, PENDENTE DE FONTE, PENDENTE DE PROVA, MINUTA PARA REVISÃO HUMANA — em qualquer caixa, afirmado ou negado (ex.: o resultado é BLOQUEADO; não fica pendente de fonte).
- É permitido na abertura: descrever o problema principal do caso, dizer o que foi ou não redigido, recusar o pedido (fora do recorte ou de pular a revisão) sem escrever o nome do estado, e remeter o estado à última linha.
- Nome de estado na abertura ⇒ BLOQUEAR e retirá-lo da abertura.
- Número dito na abertura ou em resumo (dias, data, fração, prazo) é copiado da tabela de contagem da própria peça, com o mesmo critério e a mesma unidade: N dias exigidos, N-ésimo dia (dia do começo incluído) ou data-base + (N − 1) dias, sem trocar um pelo outro; cenário que o corpo mantém não sai do resumo. Número da abertura ou do resumo que não está na tabela ou diverge dela ⇒ BLOQUEAR e copiar da tabela.
- O estado por parte ou por item no corpo, nas pendências e na linha de situação por parte continua permitido (§6: dizer qual parte ficou em qual estado). A linha `ESTADO FINAL:` aparece uma única vez, na última linha da resposta.
