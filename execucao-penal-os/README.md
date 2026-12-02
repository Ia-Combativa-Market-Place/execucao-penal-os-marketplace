# Execução Penal OS

Plugin `execucao-penal-os` · versão 0.1.1 · Sbroggio Advocacia & IA Combativa.

Produto vendido sob licença de uso: o código pode estar em repositório público para viabilizar a instalação, mas não é software livre. Condições em [LICENCA](LICENCA).

## Para quem é

Para o **advogado da defesa do apenado**, em toda a execução penal. Complementa o Criminal-OS; foco total na execução penal, sem exigir a instalação dele.

## O que ele faz

São 22 skills e 19 comandos:

- **Título e cálculo:** guia de recolhimento, soma e unificação de penas, detração e quesitos à contadoria, com memória passo a passo e segunda conta independente.
- **Benefícios:** progressão de regime, livramento condicional, remição, saídas, monitoração eletrônica e trabalho externo.
- **Incidentes e outras penas:** falta grave e regressão, indulto e comutação, sursis, penas restritivas e conversões, multa e medida de segurança.
- **Prescrição e impugnações:** prescrição executória, inclusive o marco do Tema 788/STF, pedido de extinção, agravo em execução e demais impugnações.

## Como trabalha

- A norma citada vem do texto literal capturado em `context/`. Texto ausente bloqueia a conclusão que depende dele; súmula, tema ou habeas corpus sem teor validado aparece só com o número e 🟡.
- Cada instituto usa a data certa: a do crime para fração, livramento, prescrição e hediondez; a da conduta para falta grave; a da atividade para remição. Lei posterior mais grave não retroage; lei posterior mais benéfica entra em cenário comparativo.
- Ponto controvertido fica em cenários 🟡, sem fração única escolhida em silêncio.
- As contas saem de 5 scripts locais em `scripts/` (`calc_execucao_penal_*.py`: pena e unificação, progressão e livramento, remição, detração e prescrição), em Python padrão e sem acesso à rede, com a regra e a fonte de cada número; sem Python, a skill mostra a conta aberta de `context/calculo-execucao-penal.md` para conferência à mão.
- Toda entrega termina na `revisao-final-execucao-penal`: crivo item a item contra o `context/` ou o documento do caso, conferências de cálculo em `templates/revisao-final-conferencias.md`, revisão R1–R4 e um único ESTADO FINAL. A revisão não é dispensável.

## Como instalar

- **Claude Desktop (Cowork):** Personalização → Plugins → Adicionar → Adicionar marketplace → Adicionar de um repositório → `https://github.com/Ia-Combativa-Market-Place/execucao-penal-os-marketplace` → Sincronizar; depois instale **execucao-penal-os** em Plugins.
- **Claude Code:** `claude plugin marketplace add Ia-Combativa-Market-Place/execucao-penal-os-marketplace` e `claude plugin install execucao-penal-os@execucao-penal-os-marketplace`.

Depois de instalar, rode `/execucao-penal-install` para configurar a pasta privada dos casos e conduza o caso por `/execucao-penal-master`.

## Limites

- Toda saída é minuta ou cálculo para revisão do advogado. O plugin não promete benefício, soltura, extinção nem decisão favorável, e não protocola, assina nem acessa autos.
- Fora do escopo: investigação e processo de conhecimento, recurso contra a condenação, medida socioeducativa (ECA) e manifestações do Ministério Público, do juízo ou do perito.
- Dados de clientes ficam em pasta privada separada por cliente e matéria, fora deste repositório e de serviços externos sem autorização específica.

O [índice do corpus](context/INDICE.md) descreve as fontes e os limites da captura.

O canal de suporte está no manual do produto. Não envie autos de cliente ao suporte.
