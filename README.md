# Publisher AI Lab

Ambiente editorial semiautomatizado para pesquisar, criar, revisar, localizar e acompanhar livros infantis
(ilustrados, de colorir e de historias com atividades) publicados manualmente na Amazon KDP.
Hipotese inicial: conteudo cristao infantil, sujeita a validacao por pesquisa.

**Versao 0.1 — estrutura inicial.** Nenhum livro produzido, nenhuma integracao externa, nenhuma publicacao automatica.

## Como funciona
- O **Claude Code** (sessao principal) coordena o fluxo seguindo o `CLAUDE.md`.
- **Seis agentes** em `.claude/agents/` executam etapas especializadas.
- O **operador** usa ferramentas externas manualmente (Book Bolt, Color Koala, Picsart Flow...), importa os resultados,
  aprova os portoes e publica no KDP.
- Todo estado fica em arquivos Markdown, JSON e CSV, versionados com Git.

## Comecar
1. Clonar o repositorio e abrir o Claude Code na pasta.
2. Ler `docs/workflow.md` (10 minutos).
3. `/nova-pesquisa <tema>` para a primeira pesquisa de nicho.
4. `/status` a qualquer momento.

## Documentacao
| Documento | Conteudo |
|---|---|
| `CLAUDE.md` | Regras permanentes, papeis, proibicoes, convencoes |
| `docs/workflow.md` | Como iniciar, continuar e concluir pesquisas e livros |
| `docs/stage-gates.md` | Criterios de aprovacao de cada etapa |
| `docs/data-standards.md` | Fato x estimativa x hipotese, fontes, confianca |
| `docs/external-tools.md` | Ciclo de prompts e imports, registro de ferramentas |
| `docs/compliance.md` | Direitos, IA, idade, impressao, seguranca da conta |
| `docs/sales-analysis.md` | Importacao e analise de relatorios do KDP |
| `config/` | Etapas, modelo de pontuacao, mercados, politica biblica, referencias do KDP |

## Scripts (Windows PowerShell 5.1+, sem instalacao)
```
powershell -ExecutionPolicy Bypass -File tools\check-project.ps1
powershell -ExecutionPolicy Bypass -File tools\new-item.ps1 -Type research -Title "Tema"
```

## Limites desta versao
- Sem APIs, scraping, login ou publicacao automatica (por decisao de projeto).
- Sem verificacao automatica de plagio ou de PDFs: sao checklists com conferencia humana.
- Valores do KDP (royalties, especificacoes) precisam ser reconferidos periodicamente (`config/kdp-reference.json`).
