# jurisprudencia-verificada

- **Fonte oficial:** Superior Tribunal de Justiça — scon.stj.jus.br (inteiro teor em PDF, `GetInteiroTeorDoAcordao`, e páginas de pesquisa de acórdãos); Supremo Tribunal Federal — portal.stf.jus.br (páginas dos Temas 1.319 e 1.454 de repercussão geral).
- **URLs:** uma por julgado, na própria seção.
- **Data da captura:** 25/10/2026, das 21:52 às 21:58 (UTC); a seção 13, em 06/11/2026, às 15:59 (UTC). A hora exata de cada captura está na seção do julgado.
- **HTTP:** o download direto do SCON por curl devolveu 403; os acórdãos foram capturados pelo firecrawl (sem cache, `maxAge` 0), com HTTP 200 em todos. As páginas do STF foram baixadas por curl, com HTTP 200.
- **Decodificação:** julgado em PDF: camada de texto extraída pelo leitor de PDF do firecrawl, não o PDF original; julgado em página HTML: HTML devolvido pelo firecrawl (`rawHtml`); STF: HTML original do portal, em UTF-8.
- **SHA-256 e tamanho:** do conteúdo capturado, em cada seção. Os originais não acompanham o pacote, porque contêm nome de pessoa física, número de inscrição de advogado e número do processo de origem.
- **Método:** cada trecho é um recorte contíguo da ementa, com a frase inteira (a condição do começo e a ressalva do fim; no título, os verbetes que trazem o sujeito e o objeto); quebras de linha e espaços do PDF juntados em um espaço e marcação de ênfase removida; sem correção editorial nem normalização Unicode. O trecho de cada julgado foi conferido letra por letra em leitura independente da fonte oficial em 25/10/2026 e reconfirmado nesta captura. Em 26/10/2026, os trechos das seções 1, 2, 3, 7, 8, 9 e 10 foram estendidos até a frase inteira, conferidos na mesma captura, sem nova leitura da fonte oficial.
- **O que decidiu:** linha curta, em palavras próprias, só com o dispositivo e a tese do julgado (e os fatos do caso que os acompanham) conferíveis no inteiro teor capturado. Não é tese ampliada nem aplicação a caso concreto.
- **Nota do plugin (não citável):** linha à parte, quando há, com observação do plugin (regra da lei, remissão a outra seção ou ao STF, ressalva acessória do voto, o que a ementa não traz). Não é resultado do julgado.
- **Regra de citação:** cite só a linha O que decidiu e o trecho entre aspas; a Nota do plugin não é resultado do julgado e nunca é citada como tal. Conclusão que depende de julgado fora desta lista ⇒ `PENDENTE DE FONTE`. Regra completa: `templates/revisao-final-conferencias.md`, seção Precedentes.
- **Escopo:** onze julgados do STJ sobre progressão, livramento, remição, falta grave e detração; um julgado registrado como não utilizável; situação dos Temas 1.319 e 1.454/STF. Precedentes citados dentro dos acórdãos não foram transcritos.
- **Integridade:** complemento fora do `manifesto-captura.json`; a proveniência fica neste cabeçalho e em cada seção.
- **Limite:** este anexo não é juízo de vigência, superação ou aplicação a caso concreto. Antes de aplicar a um caso, conferir a data do fato e a redação da lei na data (`REDACOES-POR-DATA.md`).

---

## 1. REsp 1.910.240/MG — STJ, Terceira Seção

- **Julgamento:** 26/05/2021 · unanimidade · Tema Repetitivo 1.084/STJ.
- **URL:** https://scon.stj.jus.br/SCON/jurisprudencia/toc.jsp?O=JT&b=ACOR&livre=202003260024.REG.+E+31%2F05%2F2021.FONT.
- **Captura:** 2026-10-25T21:52:53Z · HTTP 200 · página HTML · SHA-256 `010c9d986c20e754974da7ba2eda39b0da515c66da6c2750d21dbbe0a7f01ee7` · 352210 bytes.

Trecho literal (ementa, título):

```text
AUSÊNCIA DE PREVISÃO DOS LAPSOS RELATIVOS AOS REINCIDENTES GENÉRICOS. LACUNA LEGAL. INTEGRAÇÃO DA NORMA. APLICAÇÃO DOS PATAMARES PREVISTOS PARA OS APENADOS PRIMÁRIOS.
```

O que decidiu: recurso especial não provido; ao condenado por crime hediondo ou equiparado sem resultado morte que não é reincidente em delito de natureza semelhante (no caso, estupro, com reincidência genérica) aplica-se retroativamente o percentual de 40% do art. 112, V, da LEP na redação da Lei 13.964/2019, inferior aos 3/5 antes exigidos.

Nota do plugin (não citável): a captura não nomeia o recorrente; o resultado favorece o apenado. O percentual é o da redação de 2020 do art. 112, V, e não se confunde com a redação de 2026.

## 2. REsp 2.012.101/MG — STJ, Terceira Seção

- **Julgamento:** 22/05/2024 · unanimidade · Tema Repetitivo 1.196/STJ.
- **URL:** https://scon.stj.jus.br/SCON/GetInteiroTeorDoAcordao?dt_publicacao=27%2F05%2F2024&num_registro=202202051073
- **Captura:** 2026-10-25T21:53:19Z · HTTP 200 · texto do PDF · SHA-256 `09fb045fb763f6b3c21252e3c3674f74f339937e065abb029ef2534519517edb` · 44401 bytes.

Trecho literal (ementa, item 4, tese do Tema 1.196):

```text
É válida a aplicação retroativa do percentual de 50% (cinquenta por cento), para fins de progressão de regime, a condenado por crime hediondo, com resultado morte, que seja reincidente genérico, nos moldes da alteração legal promovida pela Lei n. 13.964/2019 no art. 112, inc. VI, alínea a, da Lei n. 7.210/84 (Lei de Execução Penal), bem como a posterior concessão do livramento condicional, podendo ser formulado posteriormente com base no art. 83, inc. V, do Código Penal, o que não configura combinação de leis na aplicação retroativa de norma penal material mais benéfica
```

O que decidiu: recurso especial do órgão acusador não provido; mantida a decisão que aplicou retroativamente 50% para a progressão ao condenado por crime hediondo com resultado morte e reincidência genérica, sem prejuízo da eventual concessão de livramento condicional, que pode ser formulado posteriormente com base no CP 83 V; o livramento não foi concedido no julgado.

Nota do plugin (não citável): os requisitos do livramento (CP 83 V: mais de dois terços da pena e os demais) vêm da lei, não do acórdão. A questão constitucional está no Tema 1.319/STF, sem mérito julgado (seção 11).

## 3. RHC 200.670/GO — STJ, Sexta Turma

- **Julgamento:** 20/08/2024 · unanimidade · sem tema repetitivo.
- **URL:** https://scon.stj.jus.br/SCON/GetInteiroTeorDoAcordao?dt_publicacao=23%2F08%2F2024&num_registro=202402474924
- **Captura:** 2026-10-25T21:53:22Z · HTTP 200 · texto do PDF · SHA-256 `4b0b1d41b86d3872e6a102aaab034c43d1dcf2ce03d9118d6282402141e78121` · 14448 bytes.

Trecho literal (ementa, título):

```text
EXAME CRIMINOLÓGICO. LEI N. 14.843/2024. NOVATIO LEGIS IN PEJUS. IMPOSSIBILIDADE DE APLICAÇÃO RETROATIVA. CASOS COMETIDOS SOB ÉGIDE DA LEI ANTERIOR.
```

O que decidiu: recurso em habeas corpus provido para afastar a aplicação do § 1º do art. 112 da LEP, na redação da Lei 14.843/2024 (exame criminológico obrigatório), a condenações todas anteriores a essa lei, com retorno ao juízo da execução para prosseguir na análise do pedido de progressão; o regime não foi concedido.

Nota do plugin (não citável): ressalva do voto, fora da ementa e do dispositivo: para situações anteriores à lei nova, o exame pode ser exigido em decisão devidamente motivada, com remissão à Súmula 439/STJ. A súmula não tem verbete capturado no `context/`: só número e 🟡.

## 4. HC 461.047/SP — STJ, Sexta Turma

- **Julgamento:** 04/08/2020 · por maioria · sem tema repetitivo.
- **URL:** https://scon.stj.jus.br/SCON/GetInteiroTeorDoAcordao?dt_publicacao=14%2F08%2F2020&num_registro=201801856181
- **Captura:** 2026-10-25T21:53:25Z · HTTP 200 · texto do PDF · SHA-256 `19619b2f39d9f2b254c1db639376a687850fe76defd65c67e65b5ae038f08fd3` · 34323 bytes.

Trecho literal (ementa, título):

```text
TEMPO QUE EXCEDEU A CARGA DE 4 HORAS DIÁRIAS QUE DEVE SER COMPUTADO PARA REMIR A PENA.
```

O que decidiu: ordem concedida, por maioria, para computar na remição por estudo as horas que excederam a média de 4 horas diárias; no caso, estudo de 15/06/2016 a 29/03/2017, por 4 horas e 10 minutos diários (12 horas e 30 minutos a cada três dias), à razão de 1 dia de pena a cada 12 horas de estudo (LEP 126 § 1º I, Lei 12.433/2011).

Nota do plugin (não citável): o total de dias depende dos registros de frequência.

## 5. REsp 1.953.607/SC — STJ, Terceira Seção

- **Julgamento:** 14/09/2022 · unanimidade · Tema Repetitivo 1.120/STJ.
- **URL:** https://scon.stj.jus.br/SCON/jurisprudencia/toc.jsp?O=JT&b=ACOR&livre=202102579184.REG.+E+20%2F09%2F2022.FONT.
- **Captura:** 2026-10-25T21:53:49Z · HTTP 200 · página HTML · SHA-256 `71c7e77e799df0afa4c2a95b39b7c8d64f1a6169ac81f0482e0aac4725113cc9` · 364228 bytes.

Trecho literal (ementa, título):

```text
TRABALHO E ESTUDO. SUSPENSÃO DURANTE A PANDEMIA DE COVID-19.
```

O que decidiu: recurso especial provido; o tempo em que o trabalho ou o estudo ficaram suspensos exclusivamente pelas restrições sanitárias da pandemia de covid-19 deve ser computado (a tese diz 'impõem o cômputo') para remição em favor de quem já trabalhava ou estudava antes da suspensão.

Nota do plugin (não citável): a ementa não traz calendário individual nem total de dias.

## 6. AgRg no HC 835.709/SC — STJ, Sexta Turma

- **Julgamento:** 26/02/2024 (sessão virtual de 20/02/2024 a 26/02/2024) · unanimidade · sem tema repetitivo.
- **URL:** https://scon.stj.jus.br/SCON/pesquisar.jsp?O=JT&b=ACOR&i=1&livre=%28%28%27AGRHC%27.clas.+e+%40num%3D%27835709%27%29+ou+%28%27AgRg+no+HC%27+adj+%27835709%27%29.suce.%29
- **Captura:** 2026-10-25T21:53:53Z · HTTP 200 · página HTML · SHA-256 `b705413e2e417c385aae32a96256b48f39915b05cd052f52322e35adb005a3bf` · 339739 bytes.

Trecho literal (ementa, título):

```text
PERDA DOS DIAS REMIDOS. FRAÇÃO APLICADA. MOTIVAÇÃO IDÔNEA
```

O que decidiu: agravo regimental desprovido; desde a Lei 12.433/2011 a perda por falta grave alcança no máximo 1/3 do tempo remido, com o patamar fixado pelo juízo em decisão motivada nas circunstâncias concretas; no caso, mantida a perda de 1/3, cuja motivação foi considerada idônea.

## 7. REsp 1.364.192/RS — STJ, Terceira Seção

- **Julgamento:** 12/02/2014 · unanimidade · recurso representativo da controvérsia (art. 543-C do CPC/1973). O número do tema (709/STJ) foi conferido na página de repetitivos do STJ em 25/10/2026 e não aparece na captura do acórdão.
- **URL:** https://scon.stj.jus.br/SCON/GetInteiroTeorDoAcordao?dt_publicacao=17%2F09%2F2014&num_registro=201300298464
- **Captura:** 2026-10-25T21:53:39Z · HTTP 200 · texto do PDF · SHA-256 `c1692fea4c3abe1414084839db5e51b845d89030083999f85cf7bcd5a2168b55` · 13315 bytes.

Trecho literal (ementa, item 4):

```text
em razão da prática de falta grave, considerar interrompido o prazo tão somente para a progressão de regime.
```

O que decidiu: recurso especial do órgão acusador parcialmente provido; a falta grave (no caso, fuga por quase um ano) interrompe o prazo apenas para a progressão de regime, com nova data-base; não interrompe o do livramento condicional (Súmula 441/STJ) nem, automaticamente, o de comutação ou indulto, que seguem os requisitos do decreto.

Nota do plugin (não citável): julgado anterior à Lei 13.964/2019; a base na pena remanescente depois da falta vem do LEP 112 § 6º, não deste acórdão.

## 8. REsp 1.977.135/SC — STJ, Terceira Seção

- **Julgamento:** 23/11/2022 · unanimidade · Tema Repetitivo 1.155/STJ.
- **URL:** https://scon.stj.jus.br/SCON/jurisprudencia/toc.jsp?O=JT&b=ACOR&livre=202103921805.REG.+E+28%2F11%2F2022.FONT.
- **Captura:** 2026-10-25T21:53:56Z · HTTP 200 · página HTML · SHA-256 `8d560b192d8a80049611958cafeb35d093b750ff5bc9ff6b9a84b1706e566818` · 273928 bytes.

Trecho literal (ementa, item 4.3):

```text
As horas de recolhimento domiciliar noturno e nos dias de folga devem ser convertidas em dias para contagem da detração da pena. Se no cômputo total remanescer período menor que vinte e quatro horas, essa fração de dia deverá ser desprezada.
```

O que decidiu: recurso especial provido; o recolhimento domiciliar obrigatório noturno e nos dias de folga, mesmo sem monitoração eletrônica, é detraído da pena: somam-se as horas, convertem-se em dias de 24 horas e despreza-se só a sobra final inferior a um dia. A ementa (item 3) traz os marcos — prisão em 14/8/2018, recolhimento das 19h às 6h e nos dias de folga, fins de semana e feriados, soltura em 14 de dezembro de 2018, cautelares cumpridas até 19 de março de 2019 — e o andamento: o juízo da execução computou o período como detração e o Tribunal de Justiça, em recurso do órgão acusador, reformou.

Nota do plugin (não citável): a ementa não traz o total de horas nem o calendário de folgas. A questão constitucional está no Tema 1.454/STF, sem mérito julgado (seção 11).

## 9. REsp 1.970.217/MG — STJ, Terceira Seção

- **Julgamento:** 24/05/2023 · por maioria · Tema Repetitivo 1.161/STJ.
- **URL:** https://scon.stj.jus.br/SCON/GetInteiroTeorDoAcordao?dt_publicacao=01%2F06%2F2023&num_registro=202103611390
- **Captura:** 2026-10-25T21:53:45Z · HTTP 200 · texto do PDF · SHA-256 `71797a9fd7f7c3b8705eaf72d7fd57f9f7d7210446831ecf4b53b58807915479` · 31163 bytes.

Trecho literal (ementa, título):

```text
LIVRAMENTO CONDICIONAL. FALTA GRAVE. ÚLTIMOS 12 MESES. REQUISITO OBJETIVO. BOM COMPORTAMENTO. REQUISITO SUBJETIVO. AUSÊNCIA DE LIMITAÇÃO TEMPORAL. AFERIÇÃO DURANTE TODO O HISTÓRICO PRISIONAL.
```

O que decidiu: recurso especial do órgão acusador provido, por maioria; a valoração do bom comportamento para o livramento condicional (CP 83 III a) considera todo o histórico prisional, não só os 12 meses sem falta grave da alínea b; no caso, o STJ reformou o acórdão de origem e reconheceu que os requisitos do livramento não estavam preenchidos, diante de falta grave.

## 10. AgRg no HC 1.063.290/SC — STJ, Quinta Turma

- **Julgamento:** 18/03/2026 (sessão virtual de 12/03/2026 a 18/03/2026) · unanimidade · aplica o Tema Repetitivo 1.236/STJ.
- **URL:** https://scon.stj.jus.br/SCON/GetInteiroTeorDoAcordao?dt_publicacao=24%2F03%2F2026&num_registro=202505082259
- **Captura:** 2026-10-25T21:53:46Z · HTTP 200 · texto do PDF · SHA-256 `aaa7b60b086fe4d7f589b2985c7660f29d3de86fb04dd534bf060e8c8906e201` (camada HTML) · 37057 bytes.

Trecho literal (ementa, título):

```text
REMIÇÃO DE PENA POR ESTUDO À DISTÂNCIA. CURSO PROFISSIONALIZANTE. REQUISITOS LEGAIS. AUSÊNCIA DE CREDENCIAMENTO E FISCALIZAÇÃO.
```

O que decidiu: agravo regimental desprovido, mantida a decisão que não conheceu do habeas corpus; pelo Tema 1.236/STJ, a remição por estudo a distância exige prévia integração do curso ao projeto político-pedagógico da unidade ou do sistema prisional, não bastando o certificado de instituição cadastrada no MEC/SISTEC, além da comprovação da frequência e das atividades; mantido o indeferimento dos 15 dias pedidos; rever essas conclusões exigiria reexame de prova.

## 11. Temas 1.319 e 1.454/STF — repercussão geral reconhecida, mérito NÃO julgado

- **URLs:** https://portal.stf.jus.br/jurisprudenciaRepercussao/tema.asp?num=1319 · https://portal.stf.jus.br/jurisprudenciaRepercussao/tema.asp?num=1454
- **Captura:** 2026-10-25T21:58:18Z · HTTP 200 (curl) · HTML original · SHA-256 `494d9950208000b96b786cb1347c25d48576440a21ce107e5f477910c503ac91` (1.319, 62581 bytes) e `00436e639da11e4538f4a5a416b477eaf494824b289683e73ff47591e2e21cec` (1.454, 62030 bytes). Nenhuma das duas páginas traz campo de tese.

Tema 1.319 (leading case RE 1.464.013): aplicação retroativa do art. 112, VI, a, da LEP, redação da Lei 13.964/2019, à progressão de condenado por crime hediondo sem a vedação ao livramento condicional — a matéria do REsp 2.012.101/MG (seção 2).

```text
Situação: Acórdão de Repercussão Geral publicado - Publicado em: 12/09/2024
```

Tema 1.454 (leading case RE 1.598.180): detração do recolhimento domiciliar noturno — a matéria do REsp 1.977.135/SC (seção 8).

```text
Situação: Acórdão de Repercussão Geral publicado - Publicado em: 06/05/2026
```

Regra: os dois temas têm repercussão geral reconhecida e mérito NÃO julgado. O plugin não os trata como tese firmada nem como revogação ou confirmação dos Temas 1.196 e 1.155/STJ: cita número, situação e 🟡, e a pendência constitucional fica registrada ao lado do julgado do STJ.

## 12. Não usar como fonte

- **AgRg no REsp 2.104.810/RO — STJ, Sexta Turma** (sessão virtual de 04/09/2025 a 10/09/2025), https://scon.stj.jus.br/SCON/GetInteiroTeorDoAcordao?dt_publicacao=15%2F09%2F2025&num_registro=202303889943 — **não usar como fonte**: a própria ementa dá duas datas de trânsito em julgado para a acusação (12/1/2019 e 12/1/2009). Não foi recapturado; sem trecho e sem resultado neste anexo.

## 13. REsp 1.184.597/RS — STJ, Quinta Turma

- **Julgamento:** 17/06/2010 · unanimidade · DJe 02/08/2010.
- **URL:** https://scon.stj.jus.br/SCON/jurisprudencia/toc.jsp?O=JT&b=ACOR&livre=1184597.NUM.
- **Captura:** 2026-11-06T15:59:27Z · HTTP 200 (firecrawl, `maxAge` 0; o curl direto devolveu 403) · página HTML de pesquisa de acórdãos (`rawHtml`) · SHA-256 `5ea15eceefe2fc9d4c55488124956d1e83db4b8660b379370fb04f3d462ae84c` · 337733 bytes.

Trecho literal (ementa, item 1):

```text
O cometimento de falta grave implica a regressão de regime, a perda dos dias remidos e o reinício da contagem do prazo da pena remanescente para a concessão do benefício da progressão.
```

O que decidiu: recurso especial conhecido e parcialmente provido, por unanimidade, para alterar a data-base apenas para a progressão de regime; a falta grave reinicia a contagem do prazo da progressão sobre a pena remanescente (item 1) e não interrompe o prazo do livramento condicional, do indulto ou da comutação (item 2, com a Súmula 441/STJ no item 3).

Nota do plugin (não citável): julgado de turma, anterior à Lei 13.964/2019 e não repetitivo; é a fonte do plugin para a base na pena remanescente em falta grave anterior a 23/01/2020. Desde essa data, a regra está no texto do LEP 112 § 6º.
