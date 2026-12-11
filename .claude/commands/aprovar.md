---
description: Registra a aprovacao humana de um portao (so o operador usa este comando)
argument-hint: <id> <etapa> [edicao] [nota]
---
Argumentos: $ARGUMENTS

Este comando so tem efeito quando digitado pelo operador. Nunca execute-o por iniciativa propria.

1. Confira se a etapa esta `in_review` e se todos os itens obrigatorios de `docs/stage-gates.md` estao cumpridos.
   Para portao "revisor + humano", confira tambem `reviewer_verdict` APROVADO ou APROVADO COM RESSALVAS.
2. Se algo faltar ou houver falha bloqueante: NAO aprove. Liste o que falta e pergunte se o operador quer pedir mudancas.
3. Se estiver completo: marque `approved`, `approved_by` com o nome do operador, `approved_at` com a data de hoje e a nota.
   Para etapas por edicao, atualize o status da edicao em `target_editions`.
4. Avance `current_stage` para a proxima etapa, registre em `decisions.md` e `history`, e proponha commit.
