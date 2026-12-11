---
description: Abre um livro novo e inicia a etapa P1
argument-hint: <titulo provisorio> [id-da-pesquisa]
---
Argumentos: $ARGUMENTS

1. Descubra o proximo ID livre `B000Y` em `books/` e crie um slug curto sem acentos.
2. Copie `templates/book/` para `books/B000Y-slug/` e substitua `__ID__`, `__TITLE__`, `__RESEARCH_ID__` e `__DATE__`.
3. Se nao houver pesquisa com decisao R4, siga em paralelo e registre a premissa em `docs/DECISIONS.md`.
4. Preencha `status.json` (formato, idade, interior, bloco `biblical`, ferramentas, edicoes) com decisoes proprias.
5. Execute P1 (brief, paginas, biblia visual) e P2 (prompts, atividades, PDF-rascunho) sem pedir aprovacao.
6. Atualize o controle de producao, faca commit e responda no formato da secao 10 do CLAUDE.md.
