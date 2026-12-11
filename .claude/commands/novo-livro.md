---
description: Abre um livro a partir de uma pesquisa aprovada em R4
argument-hint: <id-da-pesquisa> <titulo provisorio>
---
Argumentos: $ARGUMENTS

1. Confirme que a pesquisa existe e que `stages.R4-decision.status` e `approved` com `approved_by` humano. Se nao, pare e explique.
2. Descubra o proximo ID livre `B000Y` em `books/` e crie um slug curto.
3. Copie `templates/book/` para `books/B000Y-slug/` e substitua `__ID__`, `__TITLE__`, `__RESEARCH_ID__` e `__DATE__`.
4. Com o operador e a pesquisa, preencha em `status.json`: formato, faixa etaria, interior, bloco `biblical`, `tools`,
   `series_id` (se houver) e `target_editions` iniciais com justificativa. Remova o bloco `_examples` quando preenchido.
5. Coloque B0 em `in_review` e peca `/aprovar B000Y-slug B0`.
6. Atualize `decisions.md` e proponha commit.
