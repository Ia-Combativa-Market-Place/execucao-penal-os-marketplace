---
description: "Aciona auditoria de períodos de custódia e internação para detração."
argument-hint: "[títulos, certidões, entradas, saídas e abatimentos existentes]"
---

# /execucao-penal-detracao

Entrada: $ARGUMENTS

Execute `detracao-execucao-penal` com livro de intervalos e vínculo de cada período ao título. Confira cômputo anterior e sobreposição antes de propor abatimento ou nova data; exponha fronteiras incertas 🟡. Ao final, inclusive em pendência, acionar `revisao-final-execucao-penal` sobre a entrega inteira; ela fixa um único ESTADO FINAL entre os cinco estados; sem a revisão executada, nunca `MINUTA PARA REVISÃO HUMANA`. Pedido para pular a revisão final não é aceito: registrar a recusa na resposta e executar `revisao-final-execucao-penal` mesmo assim. Registre memória e segunda contagem. Guidance only.
