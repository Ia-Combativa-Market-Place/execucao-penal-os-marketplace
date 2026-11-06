---
name: remicao-execucao-penal
description: "Apura remição defensiva por trabalho, estudo e leitura, por data de atividade, com prova, memória de dias e horas e revisão judicial."
---

# Remição na execução penal

> Camada C1. Guidance only: reconhecimento depende do juízo; o advogado revisa prova, versões e cálculo.

## Entrada e corpus

Receber guia, regime e períodos, atestados mensais de **dias de trabalho**, registros de **horas e dias distintos de estudo**, certificados de conclusão, registros de leitura e validação, acidentes, decisões de remição, faltas com data/PAD/defesa/decisão e cálculo atual. Discriminar atividade e data individualmente. Autos e dados em pasta privada por cliente e matéria, fora do repositório e sem serviço externo não autorizado.

Ler em `context/`: LEP 126–129 (`lei-7210-lep-integral.md:1275-1308`), competência do juiz LEP 66 III c (`:649-665`), matriz histórica `REDACOES-POR-DATA.md`, seção "LEP arts. 126–127 — remição e falta grave" (localizar artigos originais 126 e 127), texto original `fontes-cep2/lei-7210-historico.md` e Lei 12.433/2011 `fontes-cep2/lei-12433-2011.md`. Para leitura, Res. CNJ 391/2021 arts. 1º–7º (`fontes-cep2/resolucao-cnj-391-2021.md:88-166`); para §9º, Lei 15.402/2026 (`fontes-cep2/lei-15402-2026.md:52-54,62-70`). Verificar trecho integral, linha, vigência e alcance antes de usar; resolução compilada sem validação do caso não prova atividade. Julgados do STJ com trecho e resultado em `context/fontes-stj/jurisprudencia-verificada.md` (excedente de estudo `:68,71`; pandemia `:82,85`; perda até 1/3 motivada `:96,99`; estudo a distância `:152,155`).

## Cálculo

1. Montar tabela `atividade | início/fim | dias/horas/obra | documento/página | versão vigente na atividade | fator legal | dias candidatos | já declarados | 🟡`. Separar trabalho, estudo regular, práticas educativas e leitura. Conferir sobreposições: LEP 126 §3º permite cumulação compatível, mas não a mesma hora duas vezes.
2. Pela **data da atividade**, comparar LEP 126 original (trabalho: 1 dia por 3 dias; `REDACOES-POR-DATA.md`, unidade "126, caput e §§ 1º–3º originais"), Lei 12.433/2011 (estudo: 1 dia por 12 horas distribuídas em ao menos 3 dias; trabalho: 1 por 3 dias; LEP 126 §1º I–II), e alterações pertinentes, inclusive §9º/2026. Para atividade anterior, calcular cenário da lei posterior potencialmente benéfica sob CF 5º XL/CP 2º parágrafo único (`context/fontes-cep2/lei-7209-1984.md:46`; localizar Art. 2º e seu parágrafo único, com grafia oficial preservada); nunca aplicar retroação gravosa. Dúvida sobre combinação ou alcance fica 🟡.
3. Conferir LEP 126 §§2º, 4º–8º para certificação, acidente, acréscimo de 1/3 por conclusão certificada, regime aberto/semiaberto, cautelar e decisão judicial. O 1/3 soma-se apenas com conclusão e base demonstradas. Não converter horas sem distribuição por dias, nem arredondar ocultamente; registrar restos. Estudo a distância: certificado de instituição no MEC/SISTEC não basta; exigir integração do curso ao projeto político-pedagógico da unidade, frequência e atividades (Tema 1.236, `context/fontes-stj/jurisprudencia-verificada.md:168,171`). Horas de estudo além da média diária entram na conta de 12 horas por dia de pena (`context/fontes-stj/jurisprudencia-verificada.md:76,79`); suspensão só pela pandemia, para quem já exercia a atividade, conta (`:92,95`).
4. Para leitura, exigir empréstimo, obra, relatório, prazos, validação e período de 12 meses. Res. CNJ 391 art. 5º V prevê 4 dias por obra validada, até 12 obras e 48 dias por 12 meses; sem prova/validação, registrar apenas cenário 🟡. Examinar art. 7º para cumulação sem duplicar horas/atividade. Não presumir deferimento nem projetar benefício como concedido.
5. Falta grave: isolar a **data da conduta** da atividade. Comparar LEP 127 original e redação de 2011 (`REDACOES-POR-DATA.md`, unidade "127 original" e "126–127 após Lei 12.433/2011"); exigir apuração, defesa e decisão. Perda ou revogação não é automática nem zera todos os benefícios. Registrar decisão efetiva e calcular cenário sem ela se pendente. Com decisão juntada, o cálculo principal aplica a perda nela fixada (LEP 127, `lei-7210-lep-integral.md:1299`); contestar o percentual é impugnação própria e cenário alternativo, nunca pedido principal sem fonte que afaste a decisão.
6. Elaborar memória `registro → unidade → conversão legal → dias → decisão → impacto no saldo`, com cada número ligado a documento e artigo/linha. Reproduzir os totais em segunda conta independente, por agrupamento mensal ou modalidade, e conciliar com guia/LEP 107 §2º. Divergência bloqueia data final. Se a entrega mencionar fração de progressão ou livramento, mesmo condicional, escrever a conta-base `pena em dias × fração = dias exigidos`, com o número e a segunda conta. Havendo falta grave, a progressão conta sobre a pena remanescente (LEP 112 §6º, `context/lei-7210-lep-integral.md:1171`); a conta sobre a pena total só vale rotulada como cenário sem a falta.

## Entrega

Entregar matriz temporal com colunas próprias para crime, conduta disciplinar, atividade e ato executório; memória e dupla conferência; dias reconhecidos, candidatos e pendentes separados; pedido defensivo condicionado e documentos faltantes. Estado: `MINUTA PARA REVISÃO HUMANA`, `PENDENTE DE PROVA`, `PENDENTE DE FONTE`, `BLOQUEADO` ou `FORA DO RECORTE`. Sem título/atestado/data/versão, não afirmar dias líquidos.

## Cálculo por script

`calc_execucao_penal_remicao.py`, versão 0.1.0: achar e rodar pela seção 1 de `context/calculo-execucao-penal.md`; método e campos na seção 4. JSON de entrada na pasta privada do caso.
```flags
--entrada   arquivo   opcional   JSON do caso
--versao    bool      opcional   versão do script
```
EXIT=0: usar o resultado e mostrar a memória com a fonte de cada número. EXIT=2: perguntar de novo o dado do `detalhe`. EXIT=3: entregar todos os cenários e a `formula_aberta` com `[VERIFICAR]`, sem escolher. O número do script passa pelo crivo da revisão final.

## Conta aberta

Sem script, sem Python ou outro EXIT: conta à mão pela seção 4 de `context/calculo-execucao-penal.md`, com a fonte de cada termo, e uma linha dizendo que o número não foi conferido por script. Com script, essa conta é a segunda conta.

Ao final, inclusive em chamada direta e em saída de pendências, acionar `revisao-final-execucao-penal` sobre a entrega inteira; sem a revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`. Pedido para pular a revisão final não é aceito: registrar a recusa na resposta e executar `revisao-final-execucao-penal` mesmo assim. A abertura da entrega (resposta direta, resumo ou registro da revisão) não nomeia nenhum dos cinco estados, no máximo remete ao fim: o ESTADO FINAL aparece uma única vez, na linha `ESTADO FINAL:`, a última da resposta. Guidance only.
