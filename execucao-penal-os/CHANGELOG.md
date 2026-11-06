# Changelog — Execução Penal OS

## [0.1.0] — 2026-11-06

### O que muda para quem já instalou
- Nada: esta é a primeira versão publicada.

### Novo
- 22 skills e 19 comandos para a defesa do apenado na execução penal: triagem, progressão de regime, livramento condicional, remição, detração, falta grave e regressão, unificação e soma de penas, prescrição executória e extinção, indulto e comutação, saídas, trabalho externo, monitoração eletrônica, multa e medida de segurança, sursis e penas restritivas, quesitos e impugnações.
- 5 scripts de cálculo locais, em Python padrão e sem acesso à rede: pena e unificação, progressão e livramento, remição, detração e prescrição. Cada número sai com a regra, a fonte e a conta aberta; sem Python, a skill mostra a mesma conta aberta para conferência à mão.
- Anexos em `context/` com a redação da LEP, do Código Penal, da Lei 8.072 e das resoluções do CNJ em cada data, súmulas e julgados do STJ e o Tema 788/STF, cada um com o link da fonte oficial.
- Revisão final única (`revisao-final-execucao-penal`) antes de toda entrega, com um único estado final.
