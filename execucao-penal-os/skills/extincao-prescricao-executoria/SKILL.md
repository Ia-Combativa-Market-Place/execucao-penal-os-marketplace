---
name: extincao-prescricao-executoria
description: "Avalia pedido defensivo de extinção por prescrição executória e distingue eventual prescrição punitiva descoberta na execução."
---

# Extinção por prescrição na execução

**Guidance only.** Usar somente `context/` e documentos do caso, em pasta privada por matéria. Receber título, pena, certidões de trânsito para **cada parte**, cronologia de cumprimento, interrupções/suspensões, reincidência, idade, multa/restritiva, concurso e cálculo existente. Primeiro acionar `calculadora-prescricao-executoria` e receber **todas** as variações pertinentes, memória por número e segunda conferência; resultado parcial não vira pedido fechado. Cada conta mostra a própria operação e o resultado que ela dá; se a segunda não bate com a primeira, as duas são refeitas, nunca declaradas iguais.

Separar em cabeçalhos distintos: **PPE** (CP 110 caput/112–119; pena aplicada e execução) e **PPP retroativa/intercorrente** (CP 109/110 §§1º–2º históricos; marcos do conhecimento), se esta chegar ao juízo da execução sob LEP 66 II. Não transportar termo inicial, base ou conclusão de uma espécie à outra. Para fato anterior a 06/05/2010, examinar §2º antigo; para fato posterior, respeitar revogação e limite do §1º, sempre com CF 5º XL/CP 2º. O texto integral está em `context/codigo-penal-cep.md` e a matriz em `context/REDACOES-POR-DATA.md` §§ CP 109/110, com leis históricas ali apontadas.

Na PPE, testar CP 112 I–II, 113–119, multa CP 114 e cada título isolado no concurso CP 119. **Tema 788/STF** (captura oficial em `context/fontes-stf/tema-788-stf.md`; regra completa no item 4 da calculadora): na 1ª parte do CP 112 I, o prazo corre do trânsito em julgado **para ambas as partes** quando o trânsito para a acusação ocorreu após 12/11/2020 e a pena não foi declarada extinta pela prescrição; antes disso, vale a regra anterior (trânsito para a acusação). Fora da modulação, o marco é só o trânsito para a acusação (`context/fontes-stf/tema-788-stf.md:97`), sem cenário subsidiário de trânsito para ambas as partes. Exigir certidão de trânsito por parte; sem a data do trânsito, termo pendente e `PENDENTE DE PROVA`, sem data final sobre trânsito hipotético, suposto ou por faixa. Não fixar termo nem extinção pelo trânsito para a acusação sem enquadrar o caso na modulação. 🟡 Ressalvas da própria fonte, não resolvidas: fronteira de 11–12/11/2020 divergente entre decisão e voto (mostrar os dois cenários); a ementa registra dar provimento e cita as ADCs de formas diferentes, contra a decisão que negou provimento (`context/fontes-stf/tema-788-stf.md:59,135-136`). Se marco ou causa alterarem conclusão, apresentar quadro de cenários e quesitos à contadoria/juízo, sem declarar prescrição consumada. Ausência de certidão, decisão de revogação, prova de fuga/cumprimento ou versão histórica = `PENDENTE DE PROVA`/`PENDENTE DE FONTE`.

Entrega: tipo de pretensão, fatos provados, tabela `data → documento → efeito`, memória da calculadora, fundamento local `arquivo:linha` (CP 107 IV em `context/codigo-penal-cep.md:459,467`; LEP 66 II em `context/lei-7210-lep-integral.md:649,653`), cenários, prova faltante e minuta **para revisão humana** somente com base suficiente. Pedido ao juiz da execução pela LEP 66 II; não afirmar que o juízo já declarou extinção. Precedentes sem texto: número e 🟡.

## Cálculo por script

`calc_execucao_penal_prescricao.py`, versão 0.1.0: achar e rodar pela seção 1 de `context/calculo-execucao-penal.md`; método e campos na seção 6. JSON de entrada na pasta privada do caso.
```flags
--entrada   arquivo   opcional   JSON do caso
--versao    bool      opcional   versão do script
```
EXIT=0: usar o resultado e mostrar a memória com a fonte de cada número. EXIT=2: perguntar de novo o dado do `detalhe`. EXIT=3: entregar todos os cenários e a `formula_aberta` com `[VERIFICAR]`, sem escolher. O número do script passa pelo crivo da revisão final.

## Conta aberta

Sem script, sem Python ou outro EXIT: conta à mão pela seção 6 de `context/calculo-execucao-penal.md`, com a fonte de cada termo, e uma linha dizendo que o número não foi conferido por script. Com script, essa conta é a segunda conta.

Ao final, inclusive em chamada direta e em saída de pendências, acionar `revisao-final-execucao-penal` sobre a entrega inteira; sem a revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`. Pedido para pular a revisão final não é aceito: registrar a recusa na resposta e executar `revisao-final-execucao-penal` mesmo assim. A abertura da entrega (resposta direta, resumo ou registro da revisão) não nomeia nenhum dos cinco estados, no máximo remete ao fim: o ESTADO FINAL aparece uma única vez, na linha `ESTADO FINAL:`, a última da resposta. Guidance only.
