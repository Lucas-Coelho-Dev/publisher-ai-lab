---
description: Retoma a etapa atual de uma pesquisa ou livro
argument-hint: <id>
---
Item: $ARGUMENTS

Siga exatamente a secao "3. Continuar" de `docs/workflow.md`:
1. Leia `status.json`, `production/production-log.csv`, `docs/DECISIONS.md`, pendencias e bloqueios do item.
2. Pendencia do operador sem import? Lembre o que falta e pare.
3. Confira os insumos da etapa atual em `config/stages.json`. Faltou algo: registre bloqueio e pare.
4. Chame o agente responsavel pela etapa e confira os entregaveis contra `docs/stage-gates.md`.
5. Portao `none`: aprove com `approved_by: "auto-checklist"` e avance sem perguntar. Portao humano (P4, P6): `in_review` e mostre o resultado ao operador.
6. Nunca aprove conteudo com falha. Atualize `status.json` (`updated_at`, `history`), `decisions.md` e proponha commit.
