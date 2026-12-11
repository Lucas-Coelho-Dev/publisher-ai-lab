# Publisher AI Lab

Ambiente editorial semiautomatizado para pesquisar, criar, revisar, localizar e acompanhar livros infantis
(ilustrados, de colorir e de historias com atividades) publicados manualmente na Amazon KDP.
Hipotese inicial: conteudo cristao infantil, sujeita a validacao por pesquisa.

**Versão 0.3.** Fluxo: o operador dá uma ideia, o Claude pesquisa, cria o livro e entrega um prompt único; o Color Koala produz o livro. Piloto B0001 (A Arca de Noé). Sem integrações automáticas e sem publicação automática.

## Como funciona
- O **Claude Code** (sessao principal) coordena o fluxo seguindo o `CLAUDE.md`.
- O Claude decide e executa o que é editorial e técnico; **agentes** em `.claude/agents/` entram só quando ajudam (revisão independente, pesquisa longa, localização).
- O **operador** cola o prompt no Color Koala (Publishing Mode), revisa as páginas lá, envia os PDFs para conferência
  e publica manualmente no KDP.
- **Scripts** de reserva geram atividades exatas e PDF próprio, se a ferramenta falhar.
- Todo estado fica em arquivos Markdown, JSON e CSV, versionados com Git.

## Comecar
1. Clonar o repositorio e abrir o Claude Code na pasta.
2. Ler `docs/workflow.md` (10 minutos).
3. Escrever uma ideia ("Crie uma história bíblica de Noé.") ou `/novo-livro <ideia>`.
4. `/status` a qualquer momento.

## Documentacao
| Documento | Conteudo |
|---|---|
| `CLAUDE.md` | Regras permanentes, autonomia, proibições, convenções |
| `docs/DECISIONS.md` | Decisões e premissas |
| `books/B0001-arca-de-noe/` | Livro-piloto: pesquisa, história, bíblia visual e prompt do Color Koala |
| `docs/workflow.md` | Como iniciar, continuar e concluir pesquisas e livros |
| `docs/stage-gates.md` | Criterios de aprovacao de cada etapa |
| `docs/data-standards.md` | Fato x estimativa x hipotese, fontes, confianca |
| `docs/external-tools.md` | Ciclo de prompts e imports, registro de ferramentas |
| `docs/compliance.md` | Direitos, IA, idade, impressao, seguranca da conta |
| `docs/sales-analysis.md` | Importacao e analise de relatorios do KDP |
| `config/` | Etapas, modelo de pontuacao, mercados, politica biblica, referencias do KDP |

## Scripts
Python de reserva (rodam no ambiente do Claude): `tools/make_activities.py`, `tools/build_interior.py`.

Windows PowerShell 5.1+, sem instalação:
```
powershell -ExecutionPolicy Bypass -File tools\check-project.ps1
powershell -ExecutionPolicy Bypass -File tools\new-item.ps1 -Type research -Title "Tema"
```

## Limites desta versao
- Sem APIs, scraping, login ou publicacao automatica (por decisao de projeto).
- Sem verificação automática de plágio. Os PDFs do Color Koala são conferidos pelo Claude e pela prévia do KDP.
- Valores do KDP (royalties, especificacoes) precisam ser reconferidos periodicamente (`config/kdp-reference.json`).
