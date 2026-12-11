---
description: Resumo do estado de todas as pesquisas e livros, pendencias e proximos passos
---
Leia todos os `research/*/status.json` e `books/*/status.json`.
Mostre uma tabela por tipo com: id, titulo, etapa atual, status da etapa, pendencias do operador, bloqueios, ultima atualizacao.
Depois liste, em ordem de prioridade, as proximas acoes (do operador e do Claude).
Avise se `config/kdp-reference.json` tiver `verified_at` com mais de 90 dias.
Se o operador estiver no Windows, sugira tambem `powershell -ExecutionPolicy Bypass -File tools\check-project.ps1`.
Nao altere nenhum arquivo.
