# tema-788-stf

- **Fonte oficial:** Supremo Tribunal Federal — portal.stf.jus.br (página do tema, andamento do leading case, peças e listagem do DJe).
- **URLs:**
  - Página do tema: https://portal.stf.jus.br/jurisprudenciaRepercussao/tema.asp?num=788
  - Andamento do tema / leading case: https://portal.stf.jus.br/jurisprudenciaRepercussao/verAndamentoProcesso.asp?incidente=4661629&numeroProcesso=848107&classeProcesso=ARE&numeroTema=788
  - Detalhe do processo: https://portal.stf.jus.br/processos/detalhe.asp?incidente=4661629
  - Inteiro teor do acórdão (PDF, 56 p.): https://portal.stf.jus.br/processos/downloadPeca.asp?id=15359802125&ext=.pdf
  - Decisão de julgamento (RTF): https://portal.stf.jus.br/processos/downloadTexto.asp?id=5815982&ext=RTF
  - Certidão de trânsito em julgado (PDF): https://portal.stf.jus.br/processos/downloadPeca.asp?id=15360415361&ext=.pdf
  - Listagem DJ/DJe do processo: https://portal.stf.jus.br/servicos/dje/listarDiarioJustica.asp?tipoPesquisaDJ=AP&classe=ARE&numero=848107
- **Data da captura:** 22/10/2026, cerca de 21h40 (horário de Brasília).
- **HTTP:** 200 em todas as URLs acima (curl, User-Agent de navegador). O 403 registrado em 02/10/2026 não se repetiu; firecrawl não foi necessário.
- **SHA-256 dos originais (pasta `brutos/`; acórdão, certidão de trânsito e andamento ficam fora do pacote por conterem nome de pessoa física, com URL, hash e tamanho no manifesto):**
  - `tema788-pagina.html` — `ca30bc089b56903ea65a92306069b025a33405f3a14387a57a20f67d26649547`
  - `tema788-andamento-are848107.html` — `f682f691330932157980381c6a9cf32f7512173c860fe0c63955cacd69902714`
  - `processo-detalhe-are848107.html` — `5ef620a72cb885cbe9406bfd9eb160152ce10418d566a65bc4646415c7e8e328`
  - `acordao-are848107-dje-04-08-2023.pdf` — `803846f1825401b7ba9f38ce466406b991dc0966a58c54cfc20f2aca9c20bc2b`
  - `decisao-julgamento-5815982.rtf` — `cb38c5894b584c5933e078b202178a7244f208d47481eb82516a4b0f9af98b1c`
  - `certidao-transito-julgado.pdf` — `94054afc1e20b420da532c60ddcafcd2e15b5829c7ddeebd5c5fdba744744ce9`
  - `dje-listagem-are848107.html` — `0e94b1fa5a6d369bcb7305e5eacc1a437a739dc3ea7113af34f63bab9f5949a2`
- **Decodificação:** HTML em UTF-8; RTF em cp1252, convertido para texto pelo `textutil` (macOS); PDF assinado digitalmente, camada de texto extraída por `pdftotext -layout`, sem OCR.
- **Método:** download direto; HTML convertido em texto por remoção de tags, scripts e estilos, com entidades decodificadas e espaços de layout normalizados; quebras de linha do PDF juntadas; sem correção editorial nem normalização Unicode. Conferência mecânica: a tese abaixo é transcrita do campo "Tese" da página do andamento, que termina em `54.`; na decisão de julgamento (RTF) e no extrato de ata de 03/07/2023 dentro do acórdão, o mesmo texto aparece entre aspas e termina em `54`, com o ponto depois das aspas (`54".`), sem outra diferença de caractere; o trecho da modulação da decisão aparece idêntico no RTF, no andamento e no extrato de ata.
- **Escopo:** tese, modulação, identificação do leading case, decisão de julgamento/extrato de ata, publicações no DJe e trânsito em julgado. O inteiro teor (votos) está no PDF oficial do acórdão, que não acompanha o pacote (contém nome de pessoa física) e é identificado pela URL e pelo SHA-256 acima; aqui só se transcrevem os trechos indicados.

---

## 1. Ficha do tema (página oficial do tema)

Tema: 0788

Título: Termo inicial para a contagem da prescrição da pretensão executória do Estado: a partir do trânsito em julgado para a acusação ou a partir do trânsito em julgado para todas as partes.

Descrição: Recurso extraordinário em que se discute, à luz do art. 5º, II e LVII, da Constituição Federal, a recepção, ou não, pela Carta Magna de 1988 do art. 112, I, do Código Penal, segundo o qual a prescrição da pretensão executória começa a correr do dia em que transita em julgado a sentença condenatória para a acusação.

Leading Case: ARE 848107

Ministro: MIN. DIAS TOFFOLI

Repercussão geral: Há repercussão geral

Data da Repercussão geral: 12/12/2014

Situação: Trânsito em Julgado - 25/08/2023

## 2. Tese fixada (literal)

Campo "Tese" da página de andamento do tema:

```text
O prazo para a prescrição da execução da pena concretamente aplicada somente começa a correr do dia em que a sentença condenatória transita em julgado para ambas as partes, momento em que nasce para o Estado a pretensão executória da pena, conforme interpretação dada pelo Supremo Tribunal Federal ao princípio da presunção de inocência (art. 5º, inciso LVII, da Constituição Federal) nas ADC 43, 44 e 54.
```

## 3. Decisão de julgamento — extrato de ata (literal)

Texto do RTF "Decisão de Julgamento" (andamento de 04/07/2023, "Julgado mérito de tema com repercussão geral", TRIBUNAL PLENO - SESSÃO VIRTUAL). O mesmo texto consta do Extrato de Ata de 03/07/2023, p. 55–56 do inteiro teor:

```text
Decisão: O Tribunal, por maioria, apreciando o tema 788 da repercussão geral, negou provimento ao agravo em recurso extraordinário interposto pelo Ministério Público do Distrito Federal e Territórios e declarou a não recepção pela Constituição Federal da locução "para a acusação", contida na primeira parte do inciso I do artigo 112 do Código Penal, conferindo-lhe interpretação conforme à Constituição de forma a se entender que a prescrição começa a correr do dia em que transita em julgado a sentença condenatória para ambas as partes, aplicando-se este entendimento aos casos em que i) a pena não foi declarada extinta pela prescrição e ii) cujo trânsito em julgado para a acusação tenha ocorrido após 12.11.2020. Tudo nos termos do voto do Relator, vencido o Ministro Alexandre de Moraes, que conhecia do agravo no recurso extraordinário e, no mérito, dava provimento ao recurso extraordinário e divergia quanto à modulação dos efeitos do julgado, ao entendimento de que não devem se aplicar apenas às decisões com trânsito em julgado. Por unanimidade, foi fixada a seguinte tese: "O prazo para a prescrição da execução da pena concretamente aplicada somente começa a correr do dia em que a sentença condenatória transita em julgado para ambas as partes, momento em que nasce para o Estado a pretensão executória da pena, conforme interpretação dada pelo Supremo Tribunal Federal ao princípio da presunção de inocência (art. 5º, inciso LVII, da Constituição Federal) nas ADC 43, 44 e 54". Plenário, Sessão Virtual de 23.6.2023 a 30.6.2023.
```

Continuação do Extrato de Ata (p. 56):

```text
Composição: Ministros Rosa Weber (Presidente), Gilmar Mendes, Cármen Lúcia, Dias Toffoli, Luiz Fux, Roberto Barroso, Edson Fachin, Alexandre de Moraes, Nunes Marques e André Mendonça.
[nome da signatária omitido nesta captura em 06/11/2026; consta do extrato de ata na fonte oficial, p. 56]
Assessora-Chefe do Plenário
```

## 4. Modulação dos efeitos (literal)

Na decisão de julgamento (seção 3):

```text
aplicando-se este entendimento aos casos em que i) a pena não foi declarada extinta pela prescrição e ii) cujo trânsito em julgado para a acusação tenha ocorrido após 12.11.2020.
```

Na ementa do acórdão, item 7 (p. 3):

```text
7. Modulam-se os efeitos da tese para que seja aplicada aos casos i) nos quais a pena não tenha sido declarada extinta pela prescrição em qualquer tempo e grau de jurisdição; e ii) cujo trânsito em julgado para a acusação tenha ocorrido após 12/11/20 (data do julgamento das ADC nº 43, 44 e 53).
```

Síntese do voto do Relator, item 6 (p. 30–31). É fundamentação do voto, não o dispositivo:

```text
Em síntese, propõe-se o seguinte:
I) AOS CASOS COM A PRESCRIÇÃO DA PRETENSÃO EXECUTÓRIA RECONHECIDA (independentemente do juízo, da data da prolação da decisão e da suspensão dos prazos pelo reconhecimento do tema de repercussão geral), A NÃO APLICAÇÃO DO TEMA.
II) AOS CASOS NOS QUAIS A QUESTÃO OBJETO DO TEMA AINDA NÃO HAVIA SIDO DECIDIDA OU ANALISADA:
A) COM TRÂNSITO EM JULGADO PARA A ACUSAÇÃO OCORRIDO ATÉ 11/11/20 (INCLUSIVE) – A NÃO APLICAÇÃO DO TEMA;
B) COM TRÂNSITO EM JULGADO PARA A ACUSAÇÃO OCORRIDO APÓS 11/11/20 (a partir de 12/11/20, inclusive) – A APLICAÇÃO DO TEMA.
```

Ainda no voto do Relator (p. 30–31), para os casos fora da modulação:

```text
Assim, para todos os casos nos quais o trânsito em julgado para a acusação tenha se dado ANTES de 11/11/20 – incluídos aí os lapsos em que houve oscilação jurisprudencial acerca da correta aplicação da literalidade do dispositivo (ou seja: do julgamento do HC nº 84.078, em 5/2/09, ao julgamento do HC nº 126.292, ocorrido em 17/5/16, e deste até o julgamento das ADC nºs 43, 44 e 54, em 11/11/20) –, aplica-se a literalidade do art. 112, inciso I, do CP, fluindo o prazo prescricional a partir deste termo: trânsito em julgado para a acusação.
```

## 5. Leading case

- **Processo:** Recurso Extraordinário com Agravo 848.107 — Distrito Federal (ARE 848107/DF). Número único: 0026607-30.2013.8.07.0000. Incidente no portal: 4661629.
- **Relator:** Min. Dias Toffoli.
- **Recorrente:** Ministério Público do Distrito Federal e Territórios. **Recorrido:** pessoa física, assistida pela Defensoria Pública do DF (nome omitido neste anexo, consta do original). **Amici curiae:** Defensoria Pública do Estado do Rio de Janeiro e Defensoria Pública da União.
- **Repercussão geral reconhecida:** 12/12/2014 (Plenário Virtual).
- **Julgamento do mérito:** Plenário, Sessão Virtual de 23.6.2023 a 30.6.2023 ("Finalizado Julgamento Virtual em 30 de Junho de 2023 (Sexta-feira), às 23:59"). Acórdão datado "Brasília, 3 de julho de 2023". Sessão presencial anterior, com relatório e sustentações orais, em 24.3.2022 (Extrato de Ata de 24/03/2022, p. 13).
- **Resultado:** negado provimento ao ARE do MPDFT, por maioria (vencido o Min. Alexandre de Moraes); tese por unanimidade.

Parte dispositiva do acórdão (p. 3–4):

```text
Vistos, relatados e discutidos estes autos, acordam os Ministros do Supremo Tribunal Federal, em sessão virtual do Plenário de 23 a 30/6/23, apreciando o Tema nº 788 da Repercussão Geral, na conformidade da ata do julgamento e nos termos do voto do Relator, Ministro Dias Toffoli, por maioria de votos ‒ vencido o Ministro Alexandre de Moraes, que conhecia do agravo no recurso extraordinário e, no mérito, dava provimento ao recurso extraordinário e divergia quanto à modulação dos efeitos do julgado, com o entendimento de que não devem se aplicar apenas às decisões com trânsito em julgado ‒, em negar provimento ao recurso extraordinário com agravo interposto pelo Ministério Público do Distrito Federal e Territórios e declarar a não recepção pela Constituição Federal da locução "para a acusação", contida na primeira parte do inciso I do art. 112 do Código Penal, conferindo a ela interpretação conforme à Constituição, de forma a se entender que a prescrição começa a correr do dia em que transita em julgado a sentença condenatória para ambas as partes, aplicando-se esse entendimento aos casos em que i) a pena não foi declarada extinta pela prescrição e ii) cujo trânsito em julgado para a acusação tenha ocorrido após 12/11/20. Acordam, ademais, os Ministros, por unanimidade de voto, em fixar a seguinte tese: "O prazo para a prescrição da execução da pena concretamente aplicada somente começa a correr do dia em que a sentença condenatória transita em julgado para ambas as partes, momento em que nasce para o Estado a pretensão executória da pena, conforme interpretação dada pelo Supremo Tribunal Federal ao princípio da presunção de inocência (art. 5º, inciso LVII, da Constituição Federal) nas ADC nºs 43, 44 e 54".
Brasília, 3 de julho de 2023.
Ministro Dias Toffoli
Relator
```

## 6. Publicações e trânsito

Do andamento do tema e da listagem DJ/DJe do processo:

| Data | Ato | Fonte |
| --- | --- | --- |
| 07/07/2023 | Juntada — "Certidão de Julgamento da Sessão Virtual" | andamento (sem peça disponível para download no portal) |
| 12/07/2023 | "Ata de Julgamento Publicada, DJE" — "Divulgado em 11/07/2023" | andamento; listagem: "DJ Nr. 153 do dia 12/07/2023" |
| 04/08/2023 | "Publicado acórdão, DJE" — "DJE publicado em 04/08/2023. Divulgado em 03/08/2023" | andamento; listagem: "DJ Nr. 171 do dia 04/08/2023" |
| 25/08/2023 | "Transitado(a) em julgado" — certidão: "Certifico que o(a) acórdão/decisão transitou em julgado em 25/08/2023." | certidão de trânsito (PDF) |
| 25/08/2023 | Baixa definitiva dos autos (Guia 24480/2023 - TJDFT) | andamento |

Para as edições 153 e 171, a listagem do STF diz apenas "Para consultar essa publicação, acesse https://digital.stf.jus.br/publico/publicacoes." O conteúdo dessas edições do DJe não foi baixado. O texto da ata está representado pelo extrato de ata do acórdão e pela decisão de julgamento (seção 3).

## 7. Divergências literais nas próprias fontes oficiais (registradas, não resolvidas)

- **Redação da tese:** o item 5 da ementa (p. 2) traz outra redação: "A prescrição da execução da pena concretamente aplicada começa a correr do dia em que transita em julgado a sentença condenatória para ambas as partes, momento em que nasce para o Estado a pretensão executória da pena, conforme interpretação dada pelo Supremo Tribunal Federal, nas ADC nºs 43, 44 e 54, ao princípio da presunção de inocência (art. 5º, inciso LVII, da Constituição Federal)." A tese fixada por unanimidade, que consta da ata, do campo "Tese" do portal e da parte dispositiva, é a da seção 2.
- **Marco da modulação e ADCs citadas:** a decisão e a parte dispositiva dizem "após 12.11.2020" / "após 12/11/20". A ementa (item 7) diz "após 12/11/20 (data do julgamento das ADC nº 43, 44 e 53)". O voto do Relator diz "11/11/20, data do julgamento das ADC nºs 43, 44 e 54" e, na síntese, "ATÉ 11/11/20 (INCLUSIVE)" / "a partir de 12/11/20, inclusive". O cabeçalho da ementa diz "ADC nºs 44, 53 E 54".
- **Resultado na ementa:** o cabeçalho da ementa (p. 1) termina com "Recurso extraordinário ao qual se dá provimento." O item 6 da ementa diz "Não foiprovido, por essas razões, o recurso extraordinário" (grafia da fonte). A decisão e o dispositivo dizem "negou provimento" / "negar provimento".
- **Primeira cláusula da modulação:** a decisão diz "a pena não foi declarada extinta pela prescrição". A ementa acrescenta "em qualquer tempo e grau de jurisdição".

## 8. Limites desta captura

- Não foi baixada a "Certidão de Julgamento da Sessão Virtual" (juntada em 07/07/2023): o andamento lista a juntada sem link de peça.
- Não foram baixadas as edições 153/2023 e 171/2023 do DJe em digital.stf.jus.br. Os números e as datas vêm da listagem oficial do portal.
- Não foram pesquisados atos posteriores de outros processos que interpretem ou apliquem o tema, nem outras questões relacionadas (por exemplo, a PPE após revogação de sursis ou de livramento, prevista na 2ª parte do CP 112 I). Esta captura não diz nada sobre esses pontos.
- Esta captura é a fonte do texto. Não faz juízo sobre como aplicar o tema a um caso concreto.
