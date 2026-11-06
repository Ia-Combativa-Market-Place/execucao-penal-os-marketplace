# Cálculo na execução penal — scripts e conta aberta

Método das contas do Execução Penal OS. Cada número de data, dias ou fração sai de um script em `scripts/` (só biblioteca padrão, sem rede) ou, sem ele, da conta aberta desta página, feita à mão e com a fonte de cada termo. A conta aberta é produto: o advogado confere por ela o número do script.

**Aviso fixo da conta aberta:** quando o número sair desta página, e não do script, a entrega diz em uma linha que o número não foi conferido por script.

Versão dos scripts: 0.1.0 (a mesma do plugin). Os campos de cada script estão na seção da conta; campo desconhecido é recusado (exit 2).

## 1. Como achar e rodar o script

Os scripts ficam em `scripts/` na raiz do plugin, com nome único `calc_execucao_penal_<conta>.py`. A variável `CLAUDE_PLUGIN_ROOT` pode chegar vazia; a ordem é:

1. `<pasta-base-da-skill>/../../scripts/<nome>` (subida relativa à pasta da skill).
2. Se não existir, busca pelo nome, primeiro na pasta do usuário e depois na raiz:

```bash
N='calc_execucao_penal_<conta>.py'
S=$(find "$HOME" -name "$N" -path '*/scripts/*' 2>/dev/null | head -1)
[ -z "$S" ] && S=$(find / -name "$N" -path '*/scripts/*' 2>/dev/null | head -1)
if [ -z "$S" ]; then echo SEM_SCRIPT
elif ! command -v python3 >/dev/null 2>&1; then echo SEM_PYTHON
else python3 "$S" --entrada caso.json; echo "EXIT=$?"; fi
```

3. Mais de uma cópia (versões antigas em cache): rodar `--versao` em cada uma e usar a que responde 0.1.0.

Leitura do código de saída, sempre pela linha `EXIT=`:

| EXIT | Significa | A skill faz |
|---|---|---|
| 0 | calculado | usa o resultado e mostra a memória (`memoria`, `fonte` de cada número) |
| 2 | entrada inválida | mostra o `detalhe` e pergunta de novo o dado recusado |
| 3 | fórmula aberta | entrega os cenários e a `formula_aberta` com `[VERIFICAR]` e o motivo; não escolhe cenário |
| SEM_SCRIPT, SEM_PYTHON ou outro | sem conferência | conta aberta desta página, com o aviso fixo |

O JSON de entrada fica na pasta privada do caso; nunca em repositório nem em serviço externo.

## 2. Pena, datas e unificação — `calc_execucao_penal_pena.py`

**Regra de data:** dia do começo incluído e calendário comum (CP 10, `context/REDACOES-POR-DATA.md:743`).

- Pena em dias: término = início + anos/meses/dias pelo calendário − 1 dia; dias = término − início + 1.
- N-ésimo dia: data-base + (N − 1) dias.
- Unificação: soma nominal dos títulos; restante da pena em curso no marco do novo título = término da pena em curso − marco + 1 (LEP 111 parágrafo único, `context/lei-7210-lep-integral.md:1117`); soma para o regime = restante + penas novas; regime pelo CP 33 § 2º (`context/codigo-penal-cep.md:41,43,45`), que só trata do não reincidente até 8 anos; teto do CP 75 pela data de cada crime: 30 anos até 22/01/2020 (`context/REDACOES-POR-DATA.md:539`), 40 anos desde 23/01/2020 (`:547`), limite de cumprimento que não muda o quantum.

| Campo | Tipo | Quando |
|---|---|---|
| `operacao` | `dias`, `nesimo` ou `unificacao` | sempre |
| `inicio`, `pena` {anos, meses, dias} | data, objeto | `dias` |
| `data_base`, `n` | data, inteiro | `nesimo` |
| `titulos` [{id, data_fato, pena, em_curso}] | lista | `unificacao` |
| `inicio_cumprimento`, `marco_novo_titulo` | data | `unificacao` com título em curso |
| `reincidente` | verdadeiro ou falso | `unificacao`, regime |

**Passo a passo à mão:** (1) somar meses ao início pelo calendário; (2) somar os dias; (3) tirar 1 dia; (4) contar os dias de cada mês do intervalo e somar (segunda conta); (5) as duas contas têm de dar o mesmo número.

**Caso resolvido (fictício):** pena de 2 anos e 4 meses desde 01/09/2020. 01/09/2020 + 2 anos e 4 meses = 01/01/2023; − 1 dia = 31/12/2022. Dias: setembro a dezembro de 2020 = 30 + 31 + 30 + 31 = 122; 2021 = 365; 2022 = 365; total 852. O 142º dia é 01/09/2020 + 141 = 20/01/2021.

## 3. Progressão e livramento — `calc_execucao_penal_progressao.py`

**Âncora:** a fração vem da redação vigente na data do fato (`context/REDACOES-POR-DATA.md`, seção LEP art. 112). Cada redação posterior entra na comparação: a mais benéfica vira cenário (CF 5º XL, `context/REDACOES-POR-DATA.md:725`; CP 2º parágrafo único, `context/fontes-cep2/lei-7209-1984.md:46`); a já revogada é lei intermediária 🟡; a mais grave não retroage.

| Período da redação | Crime comum | Hediondo ou equiparado |
|---|---|---|
| 13/01/1985 a 22/01/2020 | 1/6 (`:15`, `:27`, `:37`) | até 28/03/2007, vedação original (`:356`) e 1/6 pela Súmula 471/STJ (`context/fontes-stj/sumulas-stj-execucao-penal.md:37`); de 29/03/2007 a 22/01/2020, 2/5 primário e 3/5 reincidente (`:378`, `:384`) |
| 23/01/2020 a 24/03/2026 | 16%, 20%, 25%, 30% (incisos I a IV, `:69-72`) | 40% (V), 50% (VI a, b, c), 60% (VII), 70% (VIII) (`:73-79`); feminicídio de primário 55% de 10/10/2024 a 24/03/2026 (`:170`) |
| 25/03/2026 a 07/05/2026 | 16%, 20%, 25%, 30% (`:193-196`) | 70% (V), 75% (VI a, b, c, d), 80% (VII), 85% (VIII) (`:197-204`) |
| desde 08/05/2026 | 1/6 (caput, `:224`); 25% primário com violência, 30% reincidente com violência, salvo Título XII (`:225-226`); 20% reincidente nos demais (`:227`); IV 30% sobrepõe o II 🟡 (`:228`) | como no período anterior (`:229-237`) |

Reincidente não específico em hediondo: para fato de 29/03/2007 a 22/01/2020, o STJ decidiu a retroação do patamar do primário — 40% sem resultado morte (Tema 1.084), 50% com morte (Tema 1.196), `context/fontes-stj/jurisprudencia-verificada.md:28,31,44,47` — e essa é a fração aplicável, com o 3/5 da data do fato como comparação histórica (`comparacao_historica` no script). Para fato desde 23/01/2020, o inciso literal (VII, ou VIII com morte) e o patamar do primário por lacuna (V, ou VI a) ficam em dois cenários 🟡, sem escolha. Tráfico privilegiado não é hediondo para a progressão desde 23/01/2020 (LEP 112 § 5º, `context/REDACOES-POR-DATA.md:214`). Mulher com os requisitos do § 3º provados: 1/8 (`:43`). Falta grave: a fração incide sobre a pena remanescente, contada da data da falta (LEP 112 § 6º, `:90`).

**Dias exigidos:** N = pena em dias × fração.
- Progressão (cumprir ao menos a fração): N inteiro vale; N com fração de dia dá dois cenários 🟡, fração desprezada (CP 11, `context/REDACOES-POR-DATA.md:749`) ou primeiro dia inteiro seguinte.
- Livramento (cumprir mais da fração): primeiro dia acima, piso de N + 1.
- Data: data-base + (N − 1) dias.

**Livramento (CP 83):** mais de 1/3 se não reincidente em crime doloso e com bons antecedentes (`:558`); mais da metade se reincidente em crime doloso (`:559`); mais de 2/3 em hediondo, tortura, tráfico e terrorismo desde 26/07/1990 (`:584`) e tráfico de pessoas desde 21/11/2016 (`:590`), vedado ao reincidente específico. Pena igual ou superior a 2 anos (`:557`). Vedações da LEP 112, só para fato desde a vigência: VI a e VIII desde 23/01/2020 (`:314`, `:338`); feminicídio de primário de 10/10/2024 a 24/03/2026 (`:266`); VI b (organização criminosa ultraviolenta) e VI d (feminicídio de primário) desde 25/03/2026 (`:326`, `:332`).

| Campo | Tipo | Quando |
|---|---|---|
| `data_fato`, `pena_dias`, `perfil`, `hediondo` | data, inteiro, enum, verdadeiro ou falso | sempre |
| `perfil` | `primario`, `reincidente`, `reincidente_especifico`, `reincidente_nao_especifico` | em hediondo, específico ou não |
| `violencia_grave_ameaca` | verdadeiro ou falso | crime comum |
| `resultado_morte`, `titulo_xii_cp`, `comando_orcrim`, `milicia`, `feminicidio`, `trafico_privilegiado`, `trafico_de_pessoas`, `mulher_requisitos_par3`, `bons_antecedentes` | verdadeiro ou falso | quando o caso tiver |
| `base_da_fracao` | `pena_total` ou `pena_remanescente` | padrão `pena_total` |
| `beneficio` | `progressao`, `livramento` ou `ambos` | padrão `ambos` |
| `data_base` | data | sem ela, só os dias |

**Caso resolvido (fictício):** furto de 2001, primário, sem violência, 2.190 dias. Data do fato: 1/6 = 365 dias. Lei posterior benéfica intermediária (23/01/2020 a 07/05/2026): 16% = 2.190 × 16 ÷ 100 = 350,4 → 350 dias (CP 11) ou 351 dias, cenários 🟡. Segunda conta: 2.190 × 4 ÷ 25 = 350,4. Tráfico de 2001, primário, 2.190 dias, livramento: 2/3 = 1.460, primeiro dia acima = 1.461º.

## 4. Remição — `calc_execucao_penal_remicao.py`

- Estudo: 1 dia a cada 12 horas (LEP 126 § 1º I, `context/lei-7210-lep-integral.md:1279`); as horas além da média diária contam (HC 461.047/SP, `context/fontes-stj/jurisprudencia-verificada.md:76,79`); conclusão certificada acrescenta 1/3 (§ 5º, `:1289`), com fração de dia desprezada (CP 11).
- Trabalho: 1 dia a cada 3 dias de trabalho (LEP 126 § 1º II, `:1281`).
- Leitura: 4 dias por obra, até 12 obras e 48 dias em 12 meses (Res. CNJ 391/2021, art. 5º V, `context/fontes-cep2/resolucao-cnj-391-2021.md:130`).
- Perda por falta grave: até 1/3 do tempo remido, no patamar da decisão (LEP 127, `:1299`), recomeçando da data da infração; sem decisão, só o teto. O tempo remido conta como pena cumprida (LEP 128, `:1301`).

| Campo | Tipo | Quando |
|---|---|---|
| `atividades` [{tipo, inicio, fim, horas, dias_distintos, dias_trabalho, obras, conclusao_certificada}] | lista | sempre |
| `perda_fracao` | fração, até 1/3 | com decisão |
| `data_falta` | data | com falta grave |
| `remicao_declarada` | verdadeiro ou falso | quando informado |

**Caso resolvido (fictício):** 360 horas de estudo em 90 dias, sem conclusão certificada: 360 ÷ 12 = 30 dias; segunda conta, 90 dias × 4 h = 360 h. Decisão revoga 1/3: 30 × 1/3 = 10 dias; saldo 30 − 10 = 20. Sem a decisão: perda de até 10 dias. Curso de 180 horas: 180 ÷ 12 = 15 dias.

## 5. Detração — `calc_execucao_penal_detracao.py`

- Períodos de prisão provisória, administrativa ou internação: dias corridos com os dois extremos incluídos (CP 42, `context/codigo-penal-cep.md:99`; CP 10). Dia repetido entre períodos conta uma vez; período já computado como cumprimento de outro título não entra de novo.
- Recolhimento domiciliar noturno e nas folgas, mesmo sem monitoração: somam-se as horas, convertem-se em dias de 24 horas e despreza-se só a sobra final menor que um dia (Tema 1.155/STJ, `context/fontes-stj/jurisprudencia-verificada.md:138,141`).

| Campo | Tipo | Quando |
|---|---|---|
| `periodos` [{inicio, fim, tipo, ja_computado_em_outro_titulo}] | lista | prisão |
| `recolhimento_horas_total` | número | recolhimento |
| `recolhimento_registros` [{data, horas}] | lista | recolhimento, dia a dia |
| `recolhimento_periodo` {inicio, fim, horario} | objeto | só período: sai como fórmula |

**Caso resolvido (fictício):** cautelar de 15/08/2023 a 15/11/2023: agosto 17 + setembro 30 + outubro 31 + novembro 15 = 93 dias. Se esses dias já contam como cumprimento de outro título, a detração neste título é 0.

## 6. Prescrição executória — `calc_execucao_penal_prescricao.py`

- Prazo pela pena aplicada (CP 110 caput, `context/REDACOES-POR-DATA.md:623`, remetendo ao CP 109): mais de 12 anos, 20; mais de 8 a 12, 16; mais de 4 a 8, 12; mais de 2 a 4, 8; de 1 a 2, 4 (`:600-604`); menos de 1 ano, 2 anos para fato até 05/05/2010 (`:605`) e 3 anos desde 06/05/2010 (`:613`).
- Reincidência reconhecida no título: + 1/3 (CP 110 caput, `:623`). Menor de 21 no fato ou maior de 70 na sentença: metade (CP 115, `:672`; desde 04/07/2025, salvo violência sexual contra a mulher, `:678`, que não retroage).
- Marco: CP 112 I pelo Tema 788/STF. Trânsito para a acusação após 12/11/2020 e pena não declarada extinta: trânsito para ambas as partes (`context/fontes-stf/tema-788-stf.md:51,75`); antes, trânsito para a acusação (`:97`); 11 ou 12/11/2020, dois cenários.
- Termo: marco + prazo pelo calendário − 1 dia (CP 10, `context/REDACOES-POR-DATA.md:743`), mais os dias preso por outro motivo (CP 116 parágrafo único, `context/codigo-penal-cep.md:559`).
- Multa: prazo-base do CP 114 (antes de 02/04/1996, `:656`; depois, `:663-664`); sem termo, porque as causas da dívida ativa (CP 51) não estão no `context/`.

| Campo | Tipo | Quando |
|---|---|---|
| `data_fato`, `pena` {anos, meses, dias} | data, objeto | sempre |
| `reincidente`, `menor_21_no_fato`, `maior_70_na_sentenca` | verdadeiro ou falso | ausente = dois cenários |
| `violencia_sexual_contra_mulher` | verdadeiro ou falso | exceção do CP 115 |
| `transito_acusacao`, `transito_ambas` | data | certidões por parte |
| `pena_declarada_extinta` | verdadeiro ou falso | padrão falso |
| `marco_manual` {data, fundamento} | objeto | CP 112 I 2ª parte, 112 II ou 117 |
| `suspensoes` [[inicio, fim]] | lista | preso por outro motivo |
| `multa` | `nenhuma`, `unica`, `cumulativa` ou `alternativa` | padrão `nenhuma` |
| `data_referencia` | data | data da consulta |

**Caso resolvido (fictício):** pena de 8 meses, fato de 2022, maior de 70 na sentença, trânsito para a acusação em 02/05/2023 e para a defesa em 01/06/2023. Faixa: menos de 1 ano, fato após 06/05/2010 = 3 anos; metade = 1 ano e 6 meses. Marco: 02/05/2023 é após 12/11/2020, logo 01/06/2023. Termo: 01/06/2023 + 18 meses = 01/12/2024; − 1 dia = 30/11/2024. Dias: junho a dezembro de 2023 = 214; de 01/01/2024 a 30/11/2024 = 335; total 549.

## 7. O que não tem script

- Prazo do agravo em execução: 5 dias por analogia ao CPP 586 (`context/cpp-recursos-cep.md:93`); a regra de contagem (CPP 798) não está no `context/`, então a data final fica `[VERIFICAR]`.
- Indulto e comutação: dependem do decreto do ano, que não está no `context/`.
- Saída temporária e trabalho externo: fração com conta aberta na própria skill.
