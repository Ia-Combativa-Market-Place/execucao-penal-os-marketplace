---
name: execucao-penal-install
description: "Configura o Execução Penal OS para a defesa do apenado, com pasta privada por matéria, índice e primeira triagem."
---

# Instalação — execução penal

**Guidance only:** configuração não prova acesso, sigilo ou revisão jurídica.

## Pasta e índice privados

Solicitar ao advogado uma pasta privada fora do source, de qualquer repositório compartilhado e de qualquer pacote do plugin. Uma pasta por cliente e matéria. Antes de gravar, confirmar caminho e acesso; nunca vasculhar, copiar autos ou enviar dados a serviço externo por iniciativa própria. Se acesso faltar, registrar `PENDENTE DE PROVA` e não alegar persistência.

Ler o índice existente antes de criar matéria. Registrar apenas identificador privado, cliente, título/guia, juízo, caminho e estado, com o mínimo de dados necessário para localizar a execução e detectar duplicidade ou conflito. Preservar registros anteriores; não criar caso fictício. Documentos e dados do cliente permanecem na pasta privada da matéria.

## Perguntas e persistência

Perguntar uma coisa por vez. Em listas fechadas, usar `AskUserQuestion` com até quatro opções por pergunta; dividir lista maior. Se a ferramenta não existir, oferecer alternativas numeradas, sem afirmar que houve botões. Dados livres, como nome, OAB e caminho, devem ser digitados.

Confirmar papel de **advogado da defesa do apenado**, pasta/acesso, primeiro objetivo (`triagem`, `revisão`, `conhecer fluxos`, `a definir`) e tom (`objetivo`, `didático`, `técnico`). Outro papel não habilita atuação do MP ou juízo. Mostrar resumo e oferecer `confirmar`, `corrigir` ou `não salvar`. Gravar somente perfil e índice privado após confirmação e acesso efetivo, reconciliando arquivos existentes sem sobrescrevê-los. Não recolher autos durante a instalação.

## Primeiro uso

Orientar `/execucao-penal-master` com objetivo, guia/título, datas conhecidas, fase, juízo e documentos disponíveis. Conferir existência da triagem e dos três controles antes de anunciar percurso completo. O plugin complementa o Criminal-OS; foco total na execução penal, sem dependência de instalação do produto criminal.
