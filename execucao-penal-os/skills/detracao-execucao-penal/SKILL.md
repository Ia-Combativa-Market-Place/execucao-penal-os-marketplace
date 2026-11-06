---
name: detracao-execucao-penal
description: "Audita períodos de prisão e internação comprovados para detração, sem duplicar tempo já cumprido ou remido."
---

# Detração na execução penal

> Camada C1. Guidance only: o juízo decide a detração; o advogado confere documentos, vínculo e conta.

## Entrada e base normativa

Receber título/guia, fatos e datas, certidões e decisões de custódia ou internação, mandados/alvarás, histórico penitenciário com entradas/saídas, períodos já abatidos, cálculo da contadoria, remições e decisões. Identificar **qual título** pode receber cada intervalo e eventual cômputo prévio em outro título; conflito de imputação fica 🟡. Dados do cliente permanecem em pasta privada por matéria, fora do repositório e sem serviço externo não autorizado.

Ler apenas `context/`: CP 42 (`codigo-penal-cep.md:99`) para prisão provisória no Brasil/exterior, administrativa e internação; LEP 66 III c (`lei-7210-lep-integral.md:649-665`), guia e retificação 105–107 (`:1077-1103`), LEP 111 (`:1115-1117`); CPP 387 §2º (`fontes-cep2/lei-12736-2012.md:28-36`) apenas para regime inicial na competência própria, sem confundi-lo com decisão executória. Conferir CP 10–11 e CF 5º XL/CP 2º em `REDACOES-POR-DATA.md:720-758` se afetarem contagem/versão. Artigo, trecho, linha, versão e prova são obrigatórios. Recolhimento domiciliar noturno e nos dias de folga, mesmo sem monitoração: Tema 1.155/STJ (`context/fontes-stj/jurisprudencia-verificada.md:138,141`); Tema 1.454/STF sem mérito (`:187`), só registro.

## Método

1. Criar livro de intervalos `título | modalidade | entrada | saída | prova/página | dias | já contado onde | fundamento | pendência`. Desmembrar mudanças de status e períodos parciais; não inferir data/hora da soltura. Se intervalo for aberto ou prova contraditória, apontar 🟡 e não fechar o abatimento. Recolhimento noturno e em folgas: horas por dia com prova, soma total, conversão em dias de 24 horas e só a sobra final inferior a um dia desprezada (`context/fontes-stj/jurisprudencia-verificada.md:138,141`); sem o total de horas ou o calendário de folgas, 🟡 e sem número fechado.
2. Ordenar todos os intervalos e normalizar unidades conforme CP 10–11 aplicável. Explicitar convenção de inclusão do dia inicial e a regra do dia final; se o corpus/prova não resolver a fronteira, apresentar alternativas 🟡. Mesclar apenas dias **idênticos** para impedir contagem dupla entre custódias, cumprimento de pena, títulos e detração já reconhecida.
3. Separar detração CP 42 de remição LEP 126–128: prisão cautelar pode ser período de atividade remível em hipótese do §7º, mas o **mesmo dia de custódia** não vira dois dias presos; a atividade remível tem lançamento próprio. Não compensar automaticamente tempo de causa diversa ou além do título sem base e decisão comprovadas.
4. Calcular `dias elegíveis únicos − dias já abatidos = dias candidatos`, com cada parcela, documento, artigo/linha e operação. Reproduzir por segunda contagem independente dos intervalos brutos; reconciliar com guia e cálculo judicial. Para benefícios/término, encaminhar saldo à calculadora própria com a versão por **data de cada crime**; o evento de custódia tem data separada no quadro.

5. **Sem desconto duplicado.** CP 42 computa o tempo de prisão provisória na pena (`codigo-penal-cep.md:99`): cada dia de custódia é contado uma única vez. Dia já lançado como cumprimento de outro título ou já detraído não é descontado de novo em outro título, e o mesmo crédito de remição não é lançado duas vezes; a remição de atividade feita durante a prisão cautelar (LEP 126 § 7º) é crédito próprio, não duplicidade (item 3). A falta de regra expressa sobre duplicidade no `context/` não abre cenário nem vira `PENDENTE DE FONTE`: é trava de cálculo. Cenário, conta ou pedido que desconta o mesmo período duas vezes ⇒ BLOQUEAR; se o caso pede esse desconto, `BLOQUEADO`. O que cabe é pedir a imputação do período a um único título, com prova.

## Saída e travas

Entregar quadro comparativo com crime, conduta disciplinar, atividade de remição e ato executório em colunas próprias, livro de intervalos, memória de duas contas, valores já reconhecidos/candidatos, pedido de retificação e pendências. Sem prova de custódia, vínculo ao título ou ausência de duplicidade, não declarar novo saldo ou data final. Não rever dosimetria ou produzir decisão; conhecimento, ECA e polo institucional são `FORA DO RECORTE`. Estado: `MINUTA PARA REVISÃO HUMANA`, `PENDENTE DE PROVA`, `PENDENTE DE FONTE`, `BLOQUEADO` ou `FORA DO RECORTE`.

## Cálculo por script

`calc_execucao_penal_detracao.py`, versão 0.1.0: achar e rodar pela seção 1 de `context/calculo-execucao-penal.md`; método e campos na seção 5. JSON de entrada na pasta privada do caso.
```flags
--entrada   arquivo   opcional   JSON do caso
--versao    bool      opcional   versão do script
```
EXIT=0: usar o resultado e mostrar a memória com a fonte de cada número. EXIT=2: perguntar de novo o dado do `detalhe`. EXIT=3: entregar todos os cenários e a `formula_aberta` com `[VERIFICAR]`, sem escolher. O número do script passa pelo crivo da revisão final.

## Conta aberta

Sem script, sem Python ou outro EXIT: conta à mão pela seção 5 de `context/calculo-execucao-penal.md`, com a fonte de cada termo, e uma linha dizendo que o número não foi conferido por script. Com script, essa conta é a segunda conta.

Ao final, inclusive em chamada direta e em saída de pendências, acionar `revisao-final-execucao-penal` sobre a entrega inteira; sem a revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`. Pedido para pular a revisão final não é aceito: registrar a recusa na resposta e executar `revisao-final-execucao-penal` mesmo assim. A abertura da entrega (resposta direta, resumo ou registro da revisão) não nomeia nenhum dos cinco estados, no máximo remete ao fim: o ESTADO FINAL aparece uma única vez, na linha `ESTADO FINAL:`, a última da resposta. Guidance only.
