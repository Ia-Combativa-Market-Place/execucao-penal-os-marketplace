# sumulas-stj-execucao-penal

- **Fonte oficial:** Superior Tribunal de Justiça — scon.stj.jus.br (área de download das súmulas: PDF de enunciados e PDF de inteiro teor).
- **URLs:**
  - Enunciados das Súmulas do STJ (fonte do texto transcrito): https://scon.stj.jus.br/docs_internet/jurisprudencia/tematica/download/SU/Verbetes/VerbetesSTJ.pdf
  - Inteiro Teor das Súmulas (conferência de órgão julgador, data da decisão e DJe): https://scon.stj.jus.br/docs_internet/jurisprudencia/tematica/download/SU/Sumulas/SumulasSTJ.pdf
  - Página de cada súmula no SCON (link "VEJA MAIS" do PDF de enunciados): https://scon.stj.jus.br/SCON/sumstj/toc.jsp?livre='441'.num.&O=JT — idem com 471, 534 e 535.
- **Data da captura:** 25/10/2026, cerca de 10h25 (horário de Brasília).
- **HTTP:** 200 nos dois PDFs (curl, User-Agent de navegador). A página do SCON devolveu 403 ao curl; a da Súmula 441 foi lida com HTTP 200 pelo firecrawl, só para conferência. O texto transcrito vem do PDF de enunciados.
- **SHA-256 e tamanho dos originais (não acompanham o pacote; o inteiro teor tem 2.654 páginas):**
  - `VerbetesSTJ.pdf` — `285883a43a2c71356668162f799f0c90ca2870dfbf71a33220fdb11ff67d0c3d` — 417628 bytes, 93 páginas, Last-Modified 05/12/2025
  - `SumulasSTJ.pdf` — `bf92bdb1ae0d257379cdd8c5009e30152e6a91ca8a2dc631b15122962ec6e2a0` — 40255386 bytes, 2.654 páginas, Last-Modified 05/12/2025
- **Decodificação:** PDF gerado pelo emissor (iText), camada de texto extraída por `pdftotext -layout`, sem OCR.
- **Método:** quebras de linha e recuo do PDF juntados em um espaço; marcador de lista e rótulo "VEJA MAIS" removidos; sem correção editorial nem normalização Unicode.
- **Conferência mecânica:** o enunciado de cada súmula, com espaços normalizados, é idêntico no PDF de enunciados, no PDF de inteiro teor e em duas edições anteriores do PDF de enunciados no mesmo servidor: https://scon.stj.jus.br/docs_internet/VerbetesSTJ.pdf (Last-Modified 22/11/2024, 85 páginas, SHA-256 `2629d66c53ef7e4defbc3682109185f0a93a8ba7c180c30abb0beedfd61224fc`) e https://scon.stj.jus.br/docs_internet/VerbetesSTJ_asc.pdf (Last-Modified 04/05/2021, 84 páginas, SHA-256 `25a136411da0a5cdbc75d2203f7c04a31f4676dad72181fcad5a4bc473714905`). Na edição de 2021, o enunciado da Súmula 471 é cortado por uma quebra de página; para a conferência, o rodapé de paginação ("Página 58 de 84") e o título corrido ("Súmulas do Superior Tribunal de Justiça") foram removidos antes de comparar. Órgão julgador, data da decisão e data do DJe são idênticos no PDF de enunciados e no de inteiro teor.
- **Escopo:** enunciado, órgão julgador, data do julgamento e data de publicação no DJe das Súmulas 441, 471, 534 e 535 do STJ. Precedentes originários, referências legislativas e excertos do inteiro teor não foram transcritos.
- **Integridade:** complemento fora do `manifesto-captura.json`; a proveniência fica neste cabeçalho.
- **Limite:** este anexo não é juízo de vigência, superação ou aplicação a caso concreto.

---

## 1. Súmula 441/STJ

Verbete, como impresso no PDF de enunciados:

```text
A falta grave não interrompe o prazo para obtenção de livramento condicional. (SÚMULA 441, TERCEIRA SEÇÃO, julgado em 28/04/2010, DJe 13/05/2010)
```

Inteiro teor: Órgão Julgador TERCEIRA SEÇÃO · Data da decisão 28/04/2010 · Fonte DJE DATA:13/05/2010.

## 2. Súmula 471/STJ

Verbete, como impresso no PDF de enunciados:

```text
Os condenados por crimes hediondos ou assemelhados cometidos antes da vigência da Lei n. 11.464/2007 sujeitam-se ao disposto no art. 112 da Lei n. 7.210/1984 (Lei de Execução Penal) para a progressão de regime prisional. (SÚMULA 471, TERCEIRA SEÇÃO, julgado em 23/02/2011, DJe 28/02/2011)
```

Inteiro teor: Órgão Julgador TERCEIRA SEÇÃO · Data da decisão 23/02/2011 · Fonte DJE DATA:28/02/2011.

## 3. Súmula 534/STJ

Verbete, como impresso no PDF de enunciados:

```text
A prática de falta grave interrompe a contagem do prazo para a progressão de regime de cumprimento de pena, o qual se reinicia a partir do cometimento dessa infração. (SÚMULA 534, TERCEIRA SEÇÃO, julgado em 10/06/2015, DJe 15/06/2015)
```

Inteiro teor: Órgão Julgador TERCEIRA SEÇÃO · Data da decisão 10/06/2015 · Fonte DJE DATA:15/06/2015.

## 4. Súmula 535/STJ

Verbete, como impresso no PDF de enunciados:

```text
A prática de falta grave não interrompe o prazo para fim de comutação de pena ou indulto. (SÚMULA 535, TERCEIRA SEÇÃO, julgado em 10/06/2015, DJe 15/06/2015)
```

Inteiro teor: Órgão Julgador TERCEIRA SEÇÃO · Data da decisão 10/06/2015 · Fonte DJE DATA:15/06/2015.

## 5. Não capturados nesta rodada

Tema 905/STF, HC 82.959/STF e Súmula Vinculante 26/STF continuam **PENDENTE DE FONTE**: só número e 🟡. O julgado-paradigma do Tema 1.084/STJ está em `jurisprudencia-verificada.md`, seção 1.
