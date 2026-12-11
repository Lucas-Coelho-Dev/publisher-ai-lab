# Publisher AI Lab

Ambiente editorial semiautomatizado para pesquisar, criar, revisar, localizar e acompanhar livros infantis
(ilustrados, de colorir e de historias com atividades) publicados manualmente na Amazon KDP.
Hipotese inicial: conteudo cristao infantil, sujeita a validacao por pesquisa.

**Versão 0.2.** Livro-piloto B0001 (A Arca de Noé) em produção. Sem integrações automáticas e sem publicação automática.

## Como funciona
- O **Claude Code** (sessao principal) coordena o fluxo seguindo o `CLAUDE.md`.
- O Claude decide e executa o que é editorial e técnico; **agentes** em `.claude/agents/` entram só quando ajudam (revisão independente, pesquisa longa, localização).
- **Scripts** geram atividades exatas, prompts a partir da bíblia visual e o PDF do interior.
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
| `CLAUDE.md` | Regras permanentes, autonomia, proibições, convenções |
| `docs/DECISIONS.md` | Decisões e premissas |
| `books/B0001-arca-de-noe/` | Livro-piloto: brief, 24 páginas, bíblia visual, prompts, controle de produção |
| `docs/workflow.md` | Como iniciar, continuar e concluir pesquisas e livros |
| `docs/stage-gates.md` | Criterios de aprovacao de cada etapa |
| `docs/data-standards.md` | Fato x estimativa x hipotese, fontes, confianca |
| `docs/external-tools.md` | Ciclo de prompts e imports, registro de ferramentas |
| `docs/compliance.md` | Direitos, IA, idade, impressao, seguranca da conta |
| `docs/sales-analysis.md` | Importacao e analise de relatorios do KDP |
| `config/` | Etapas, modelo de pontuacao, mercados, politica biblica, referencias do KDP |

## Scripts
Python (rodam no ambiente do Claude): `tools/make_activities.py`, `tools/build_prompts.py`, `tools/build_interior.py`.

Windows PowerShell 5.1+, sem instalação:
```
powershell -ExecutionPolicy Bypass -File tools\check-project.ps1
powershell -ExecutionPolicy Bypass -File tools\new-item.ps1 -Type research -Title "Tema"
```

## Limites desta versao
- Sem APIs, scraping, login ou publicacao automatica (por decisao de projeto).
- Sem verificação automática de plágio. O PDF é checado pelo script (páginas, imagens, resolução) e pela prévia do KDP.
- Valores do KDP (royalties, especificacoes) precisam ser reconferidos periodicamente (`config/kdp-reference.json`).
