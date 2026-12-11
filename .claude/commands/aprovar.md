---
description: Registra a aprovacao do operador (producao no Color Koala P4 ou publicacao P6). So o operador usa este comando.
argument-hint: <id> <etapa> [nota]
---
Argumentos: $ARGUMENTS

Este comando so vale quando digitado pelo operador. Nunca execute por iniciativa propria.

1. Confira se a etapa esta pronta pelos criterios de `docs/stage-gates.md`. Se houver falha bloqueante, nao aprove: liste o que falta.
2. Marque `approved`, `approved_by` com o nome do operador, `approved_at` com a data e a nota.
3. Avance `current_stage`, registre em `history` e em `docs/DECISIONS.md`, faca commit.
