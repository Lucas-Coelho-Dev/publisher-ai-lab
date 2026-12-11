---
description: Processa um resultado trazido de ferramenta externa ou um relatorio de vendas
argument-hint: <id|sales> <arquivo>
---
Argumentos: $ARGUMENTS

1. Localize o arquivo em `<item>/imports/` (ou `sales/imports/` para `sales`). Se nao existir, pare e diga onde salvar.
2. Identifique a pendencia correspondente em `pending_operator_actions`. Se nao houver, pergunte a que etapa pertence.
3. Valide o conteudo: atende ao que o prompt pediu? Tem data e fonte? Se nao, explique e gere prompt `-v2`.
4. Registre dados de mercado em `evidence.csv` com tipo e confianca (`docs/data-standards.md`).
   Imagens: avalie em `production/production-log.csv`. Vendas: siga `docs/sales-analysis.md`.
5. Mova o prompt atendido para `prompts/done/`, remova a pendencia, atualize `status.json` e `decisions.md`.
6. Continue a etapa se todos os insumos estiverem completos.
