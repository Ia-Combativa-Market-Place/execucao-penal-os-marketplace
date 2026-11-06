# Índice — CEP · corpus de execução penal

Captura literal em 01/10/2026, exclusivamente de Planalto e CNJ, com complementos de 02/10/2026 (Planalto), de 22/10/2026 (portal do STF, Tema 788) e de 25/10/2026 (STJ, Súmulas 441, 471, 534 e 535). Cada cabeçalho registra fonte, URL, data, método, codificação e hash. O manifesto registra hashes do original e do corpo extraído.

## Anexos

| Anexo | Escopo | Tamanho do corpo |
| --- | --- | ---: |
| [lei-7210-lep-integral.md](lei-7210-lep-integral.md) | LEP compilada integral, arts. 1º–204, intercalares, preâmbulo e fecho | 107748 |
| [codigo-penal-cep.md](codigo-penal-cep.md) | CP 32–52, 59, 63–64, 75, 77–95, 107–120 | 39907 |
| [cpp-recursos-cep.md](cpp-recursos-cep.md) | CPP 581–592, recurso em sentido estrito para conferência da analogia | 5600 |
| [lei-8072-arts-1-2.md](lei-8072-arts-1-2.md) | Lei 8.072/1990, arts. 1º–2º | 6546 |
| [lei-11343-art-33-par4-e-44.md](lei-11343-art-33-par4-e-44.md) | Lei 11.343/2006, art. 33, § 4º, e art. 44 | 758 |
| [cf-art-5-incisos-cep.md](cf-art-5-incisos-cep.md) | CF art. 5º, XLV–L, LIV, LV, LXVIII, LXXV, incluindo alíneas | 1821 |
| [resolucao-cnj-113-compilada.pdf](resolucao-cnj-113-compilada.pdf) | Res. CNJ 113/2010, PDF compilado integral | 208381 |
| [resolucao-cnj-113-texto.md](resolucao-cnj-113-texto.md) | Camada textual integral do PDF da Res. 113 | 32824 |
| [resolucao-cnj-417-compilada.pdf](resolucao-cnj-417-compilada.pdf) | Res. CNJ 417/2021, PDF compilado integral | 278223 |
| [resolucao-cnj-417-texto.md](resolucao-cnj-417-texto.md) | Camada textual integral do PDF da Res. 417 | 51689 |

## Método e limites

- Captura original documentada no manifesto. HTML oficial baixado diretamente e extraído por `HTMLParser`; entidades decodificadas, tags removidas, espaços de layout normalizados, tachados HTML e marcadores literais de revogação preservados como `~~texto~~`. O PDF compilado oficial do CNJ acompanha a camada textual extraída por `pdftotext -layout -nopgbrk`, sem OCR. Os hashes identificam os bytes capturados em 01/10/2026; recapturas futuras podem diferir.
- LEP é a página **compilada** do Planalto, contendo as redações e notas presentes da Lei 13.964/2019, Lei 14.843/2024 e alterações posteriores. A página não reconstrói versões históricas que ela omite. Texto tachado não deve ser tratado como vigente.
- A Resolução CNJ 113/2010 é o PDF compilado com alterações até a Res. 251/2018; a Resolução 417/2021 é o PDF compilado com alterações até a Res. 577/2024, conforme seus cabeçalhos. Conferir novos atos antes do uso jurídico.
- O CPP 581–592 serve para **conferir** a analogia com o agravo em execução; o corpus não conclui por aplicação automática. O recorte da Lei 11.343 inclui somente o § 4º do art. 33 e o art. 44.
- **🟡 anual — decretos de indulto/comutação:** não capturados, porque mudam por ano. Verificar o decreto aplicável ao ano e ao caso em fonte oficial antes de qualquer conclusão.
- **NFC apenas declarada:** não houve normalização Unicode NFC/NFD. Transformações de HTML/PDF estão declaradas nos cabeçalhos. Este corpus não é juízo de vigência, constitucionalidade ou aplicação a caso concreto.

## Complemento CEP2 — redações por data

- [REDACOES-POR-DATA.md](REDACOES-POR-DATA.md) contém 160 entradas documentais (89 entradas CEP2 por período + 51 unidades/versões do art. 1º da Lei 8.072 + 17 entradas EP3 + 3 entradas STF do Tema 788), com transcrição literal ou composição mecânica declarada. A matriz cobre G1–G4 do relatório RPEP: progressão (inclusive Lei 8.072, art. 2º, § 2º), regras temporais, Lei 14.843/2024 e mudanças posteriores. A revogação dos incisos I e III do art. 122 é datada pela promulgação de 13/06/2024; o § 7º do art. 112 pela promulgação de 30/04/2021.
- [fontes-cep2/](fontes-cep2/) arquiva 27 páginas oficiais complementares do Planalto e CNJ, incluindo leis alteradoras originais, a CF art. 5º, XL, o CPP 647–667 e a Resolução CNJ 391/2021. Cada anexo declara URL, data, método, codificação e hash do HTML. As páginas históricas compiladas da LEP e Lei 8.072 preservam os tachados.
- O [manifesto](manifesto-captura.json) agrega os 27 anexos e o hash da matriz. `DONE-CEP2` é marcador vazio da entrega de captura, não aprovação jurídica. Os scripts de captura e validação ficam na fonte de desenvolvimento e não integram este pacote.
- No art. 1º da Lei 8.072, a matriz recompõe 51 unidades e versões por data desde 1990. A classificação de um fato concreto requer conferir o inciso, o tipo penal histórico e a retroatividade benéfica; a matriz não emite conclusão jurídica automática.

## Integridade e limites

O manifesto registra os hashes da captura. Os textos históricos tachados não são versões atuais; `DONE` e `DONE-CEP2` certificam a captura, não a aplicação ao caso. Scripts de captura e validação não acompanham o plugin.

## Complemento EP3 — REP-A/REP-B

Capturado em 02/10/2026: [CP histórico integral](fontes-ep3/cp-historico-ep3.md), [Lei 11.466/2007](fontes-ep3/lei-11466-2007.md), [Lei 9.714/1998](fontes-ep3/lei-9714-1998.md) e [CF art. 5º XLIII](fontes-ep3/cf-art-5-xliii.md). Quatro páginas oficiais Planalto, extração literal sem emenda editorial; HTML original retido ao lado de cada anexo, com hash no manifesto. A matriz recebeu 17 entradas ao final, sem deslocar linhas antigas: CP2 p.ú., CP51 três redações, CP96–99 original/republicado, LEP50 VII–VIII, LEP146C VIII–IX/146E, CP44–48/77§2/78§2 e CF5XLIII.

Em 02/10/2026 o portal do STF devolveu HTTP 403 para o Tema 788; a lacuna foi fechada pelo complemento STF abaixo. Demais precedentes e decretos anuais mantêm as ressalvas existentes.

## Complemento STF — Tema 788 (22/10/2026)

- [fontes-stf/tema-788-stf.md](fontes-stf/tema-788-stf.md): tese, modulação, decisão de julgamento e extrato de ata, parte dispositiva, leading case ARE 848.107/DF, publicações no DJe e trânsito em julgado (25/08/2023), capturados do portal do STF com HTTP 200. Os sete originais têm URL, SHA-256 e tamanho no manifesto (`fontes` com prefixo `stf-`, `captura_stf` e `matriz_stf`). Quatro acompanham o pacote em [fontes-stf/brutos/](fontes-stf/brutos/): página do tema, detalhe do processo, listagem do DJe e decisão de julgamento (RTF). Três ficam fora do pacote por conterem nome de pessoa física: acórdão (PDF), certidão de trânsito (PDF) e andamento do tema (HTML); no manifesto, campo `original_fora_do_pacote`.
- A matriz recebeu 3 entradas ao final (tese, modulação e trecho do voto sobre os casos fora da modulação), sem deslocar linhas antigas: seção "Tema 788/STF" de [REDACOES-POR-DATA.md](REDACOES-POR-DATA.md).
- **Marco:** trânsito em julgado para ambas as partes, quando o trânsito para a acusação ocorreu após 12/11/2020 e a pena não foi declarada extinta pela prescrição; antes disso, vale a regra anterior (trânsito para a acusação), conforme o voto do Relator.
- **🟡 Ressalvas da própria fonte, não resolvidas:** a fronteira de 11–12/11/2020 aparece de formas diferentes na decisão e no voto; as ADCs citadas variam ("43, 44 e 53", "44, 53 e 54", "43, 44 e 54"); o cabeçalho da ementa diz "dá provimento" e a decisão diz "negou provimento". A 2ª parte do CP 112 I (revogação de sursis ou livramento), a certidão de julgamento da sessão virtual e as edições do DJe seguem **PENDENTE DE FONTE**.
- O nome do recorrido do leading case (pessoa física) não consta do pacote: o anexo `.md` o omite e os originais que o trazem não são distribuídos.

## Complemento STJ — Súmulas 441, 471, 534 e 535 (25/10/2026)

- [fontes-stj/sumulas-stj-execucao-penal.md](fontes-stj/sumulas-stj-execucao-penal.md): verbete literal (enunciado, órgão julgador, data do julgamento e DJe) das Súmulas 441, 471, 534 e 535 do STJ, transcrito do PDF oficial de enunciados do STJ (scon.stj.jus.br, HTTP 200) e conferido no PDF oficial de inteiro teor e em duas edições anteriores do PDF de enunciados. A pesquisa do SCON devolveu 403 ao curl.
- Os originais (PDFs) não acompanham o pacote; URL, SHA-256, tamanho e Last-Modified ficam no cabeçalho do anexo. Este complemento não integra o manifesto nem a matriz [REDACOES-POR-DATA.md](REDACOES-POR-DATA.md).
- Precedentes originários e excertos do inteiro teor não foram transcritos. Tema 905/STF, HC 82.959/STF e Súmula Vinculante 26/STF seguem **PENDENTE DE FONTE**; o julgado-paradigma do Tema 1.084/STJ está no complemento abaixo.

## Complemento STJ — jurisprudência verificada (25/10/2026)

- [fontes-stj/jurisprudencia-verificada.md](fontes-stj/jurisprudencia-verificada.md): onze julgados do STJ sobre progressão, livramento, remição, falta grave e detração (Temas 1.084, 1.120, 1.155, 1.161 e 1.196, Tema 709 e quatro julgados de turma; um deles aplica o Tema 1.236, e o REsp 1.184.597/RS, capturado em 06/11/2026, trata da base na pena remanescente depois de falta grave anterior a 2020). Cada um traz tribunal, número, órgão, data do julgamento, votação (unanimidade ou maioria), tema repetitivo quando há, URL oficial, hora da captura em UTC, SHA-256, um trecho literal da ementa numa linha só (a frase inteira), a linha "O que decidiu" (dispositivo e tese conferíveis na captura) e, quando há, a linha "Nota do plugin (não citável)", que não é resultado do julgado. Um julgado fica registrado como **não usar como fonte** (duas datas de trânsito na própria ementa).
- Seção 11: Temas 1.319 e 1.454/STF com repercussão geral reconhecida e mérito **não julgado**; não são tese firmada.
- Os originais não acompanham o pacote, porque contêm nome de pessoa física, inscrição de advogado e número do processo de origem; URL, SHA-256 e tamanho ficam no anexo. Este complemento não integra o manifesto nem a matriz [REDACOES-POR-DATA.md](REDACOES-POR-DATA.md).

## Definição dos contadores da matriz

O manifesto conta **160 entradas documentais**: 89 cabeçalhos CEP2 por dispositivo/período, 51 unidades/versões no quadro integral do art. 1º da Lei 8.072, 17 entradas EP3 e 3 entradas STF (Tema 788). São **159 blocos literais `text`**: 88 dos 89 cabeçalhos CEP2 possuem transcrição, somados aos 51 blocos do rol integral, aos 17 EP3 e aos 3 STF. A entrada CEP2 “126–127 após Lei 12.433/2011” é uma remissão à fonte, sem bloco literal próprio; por isso entradas e blocos diferem em um. Esses contadores documentais não medem dispositivos únicos nem decisões jurídicas. O campo legado `matriz_cep2` contém o hash e os contadores da matriz completa, incluindo EP3 e STF.
