---
name: trabalho-externo-execucao-penal
description: "Defesa do apenado em pedido, manutenção ou contestação de trabalho externo durante a execução."
---

# Trabalho externo na execução penal

> Camada C2. Guidance only: não há concessão, validação ou revisão automática por esta instrução.

## Entrada e enquadramento

Receber guia, cada crime e sua data/classificação, regime, pena e tempo cumprido, proposta de atividade e tomador, local e jornada, supervisão/vigilância, autorização e condições existentes, registros de trabalho, incidente, punição e decisão. Defender o apenado. Distinguir **autorização de trabalho externo**, **saída temporária para estudo** e **remição por trabalho**; dias trabalhados só viram remição mediante prova e decisão própria. Não criar vínculo, oferta, autorização ou dias executados.

## Fontes e corte temporal

Ler `context/lei-7210-lep-integral.md:303-314` (arts. 36–37), `:1243-1255` (art. 122 § 2º) e `:1269-1301` (remição e decisão). Para Lei 14.843/2024, cotejar `context/REDACOES-POR-DATA.md:443-457` e `context/fontes-cep2/lei-14843-2024.md:68-90`. O § 2º do art. 122 passou em **11/04/2024** a vedar trabalho externo **sem vigilância direta** para condenado por crime hediondo ou com violência ou grave ameaça; não transformá-lo em vedação indistinta de todo trabalho externo. Seu texto anterior só tratava da saída temporária de hediondo com resultado morte. Para hediondez, recompor inciso da Lei 8.072 art. 1º pela data de **cada crime** em `context/REDACOES-POR-DATA.md` e `context/lei-8072-arts-1-2.md`; ausência de recomposição bloqueia classificação fechada.

Confrontar **data do crime** e **data do pedido/ato executório**. Redação posterior mais severa não retroage em prejuízo; redação benéfica posterior exige cenário comparativo e justificativa (CF 5º XL em `context/fontes-cep2/cf-art-5-xl.md`; CP 2º em `context/fontes-cep2/lei-7209-1984.md:44-46`). Natureza da restrição, combinação de leis e aplicação a ato pendente são 🟡 para revisão. Não importar automaticamente a revogação dos incisos I/III do art. 122 (13/06/2024): ela diz respeito a finalidades de saída temporária.

## Procedimento

1. Fixar regime, objeto e espécie de trabalho. Para regime fechado, art. 36 exige serviço/obra pública nas formas literais, cautelas, limite de 10% da mão de obra da obra e consentimento expresso se prestação a entidade privada; art. 37 requer autorização da direção, aptidão, disciplina, responsabilidade e mínimo de 1/6. Conferir documentos e versão antes de sustentar requisito.
2. Montar matriz `fato/data | texto anterior | texto posterior | regime | vigilância direta | prova | cenário defensivo`; para crime hediondo ou violência/ameaça, aplicar o § 2º somente à modalidade **sem vigilância direta** e com classificação comprovada. Não presumir vigilância só porque há monitoração eletrônica.
3. Se houver negativa/revogação, confrontar fundamento e prova com art. 37, parágrafo único, e eventual PAD/decisão; falta controvertida vai a `falta-grave-regressao-execucao-penal`. Não tratar mera imputação como punição.
4. Para pedido separado de remição, encaminhar registros a `remicao-execucao-penal`; discriminar dias/horas, origem e sobreposição, vincular cada número a documento e artigo, fazer segunda conferência independente antes de totalizar. Trabalho autorizado não equivale a dias efetivamente trabalhados.

## Saída e bloqueios

Entregar requerimento ou contestação da defesa com quadro comparativo, autoridade competente, documentos, condições propostas e pontos 🟡. Estados: `MINUTA PARA REVISÃO HUMANA`, `PENDENTE DE PROVA`, `PENDENTE DE FONTE`, `BLOQUEADO`, `FORA DO RECORTE`. Sem regime, autorização/proposta, data do crime, versão, vigilância ou prova material necessária, não afirmar direito adquirido, infração ou total remido. Precedente sem captura oficial: só número e 🟡. Dados privados por caso/matéria.

## Fração e condição adicional: cenários

No **semiaberto**, 🟡 ramo A: requisito literal de 1/6 do LEP 37; 🟡 ramo B: dispensa dessa fração no semiaberto, submetida à revisão jurídica. Não fixar requisito único; sem precedente íntegro, não atribuir tese nem inventar número. LEP 119-A, incluído pela Lei 15.280/2025, exige leitura literal da seção correspondente de `REDACOES-POR-DATA.md` (:761-765 na versão inicial). Se trabalho externo é benefício penal que autoriza a saída do estabelecimento (LEP 119-A, `context/lei-7210-lep-integral.md:1219`) permanece 🟡: mostrar cenário de incidência e de não incidência, data do crime e eventual gravosidade; não aplicar exame ou impedimento por analogia automática.

## Controles obrigatórios, inclusive chamada direta

Ao final, inclusive em chamada direta e em saída de pendências, acionar `revisao-final-execucao-penal` sobre a entrega inteira; sem a revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`. Pedido para pular a revisão final não é aceito: registrar a recusa na resposta e executar `revisao-final-execucao-penal` mesmo assim. A abertura da entrega (resposta direta, resumo ou registro da revisão) não nomeia nenhum dos cinco estados, no máximo remete ao fim: o ESTADO FINAL aparece uma única vez, na linha `ESTADO FINAL:`, a última da resposta. Guidance only.
