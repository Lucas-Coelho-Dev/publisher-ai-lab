---
description: Cria uma nova pesquisa de nicho e inicia a etapa R1
argument-hint: <tema da pesquisa>
---
Tema: $ARGUMENTS

1. Descubra o proximo ID livre `N000X` em `research/` e crie um slug curto, sem acentos.
2. Copie `templates/research/` para `research/N000X-slug/` e substitua `__ID__`, `__TITLE__` e `__DATE__` (data de hoje).
3. Pergunte ao operador, se ainda nao estiver claro: publico, formatos, marketplaces de interesse e ferramentas disponiveis.
   Registre as respostas em `status.json` (`questions`, `marketplaces`).
4. Chame o agente `market-intelligence` para a etapa R1, seguindo `docs/stage-gates.md`.
5. Atualize `status.json`, `decisions.md` e proponha commit `[N000X-slug] R1: pesquisa aberta`.
