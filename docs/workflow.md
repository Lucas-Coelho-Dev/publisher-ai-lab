# Fluxo editorial: iniciar, continuar e concluir

## Visao geral

```
PESQUISA (research/N0001-slug/)                  LIVRO (books/B0001-slug/)
R1 mercado -> R2 concorrentes -> R3 pontuacao     B0 abertura [H]
           -> R4 decisao [H] ───────────────────> B1 conceito [H] -> B2 manuscrito -> B3 revisao [R+H]
                                                  -> B4 visual [H] -> B5 capa [H]
                                                  -> por edicao: B6 localizacao [R+H] -> B7 metadados [H]
                                                     -> B8 pacote final [H] -> B9 publicacao manual [H]
                                                  -> B10 acompanhamento (vendas, melhorias)
[H] = aprovacao do operador   [R+H] = veredito do revisor + aprovacao do operador
```

Fonte unica das etapas: `config/stages.json`. Criterios: `docs/stage-gates.md`.

## 0. Primeira vez neste computador
1. Instalar o Git para Windows (se ainda nao houver) e clonar o repositorio.
2. Abrir o Claude Code na pasta do projeto. O `CLAUDE.md` e os agentes em `.claude/agents/` sao carregados automaticamente.
3. Rodar `/status` para ver o estado. Opcional: `powershell -ExecutionPolicy Bypass -File tools\check-project.ps1`.

## 1. Iniciar uma pesquisa
1. `/nova-pesquisa <tema>` (ex.: `/nova-pesquisa livros de colorir biblicos 4-8 anos`).
2. O coordenador cria `research/N000X-slug/` a partir de `templates/research/`, define perguntas e marketplaces
   com o operador e chama o `market-intelligence` (R1).
3. Coletas que dependem de ferramentas viram prompts em `prompts/outbox/` e pendencias no `status.json`.
4. R2 (`competitor-intelligence`) e R3 (`market-intelligence`) seguem quando os insumos estiverem completos.
5. Em R4 o operador decide: `/aprovar N000X R4 aprovado para livro piloto em en-US` (ou aprofundar/arquivar).

## 2. Iniciar um livro
1. `/novo-livro N000X <titulo provisorio>` so funciona com R4 aprovado.
2. O coordenador cria `books/B000Y-slug/` a partir de `templates/book/`, preenche `status.json` (formato, idade,
   fidelidade biblica, ferramentas, edicoes iniciais) e pede `/aprovar B000Y B0`.

## 3. Continuar (qualquer item)
`/continuar <id>`. O coordenador sempre:
1. Le `status.json`, `decisions.md` e as pendencias.
2. Se ha pendencia do operador sem import correspondente: lembra o que falta e para.
3. Se ha bloqueio: explica e pede a decisao.
4. Confere insumos da etapa atual (`config/stages.json`). Faltou insumo: registra bloqueio.
5. Chama o agente da etapa e confere os entregaveis contra `docs/stage-gates.md`.
6. Etapa com portao `none`: marca `approved` (com `approved_by: "auto-checklist"`) e avanca.
   Portao humano: marca `in_review` e pede aprovacao, mostrando o resumo e os riscos.
7. Atualiza `status.json` (`updated_at`, `history`), `decisions.md` e propoe commit.

## 4. Trazer resultados de ferramentas externas
1. Executar o prompt de `prompts/outbox/` na ferramenta.
2. Salvar o resultado em `imports/` com o nome indicado no prompt.
3. `/importar <id> <arquivo>`. O coordenador valida, move o prompt para `prompts/done/`, fecha a pendencia e continua.

## 5. Aprovar, pedir mudancas ou rejeitar
- Aprovar: `/aprovar <id> <etapa> [nota]`.
- Pedir mudancas: escrever em linguagem natural; a etapa volta para `changes_requested` e o agente refaz com nova versao (`-v2`).
- Arquivar: "arquivar <id> porque ...". O status fica `blocked` com o motivo; nada e apagado.

## 6. Concluir um livro
Um livro e considerado **concluido para uma edicao** quando B9 tem `publication-record.md` preenchido pelo
operador e aprovado. O livro entra em B10 e passa a ser acompanhado pelos relatorios de vendas.
Mudancas posteriores (nova capa, descricao, preco) abrem nova versao da etapa correspondente e exigem
nova aprovacao e nova publicacao manual.

## 7. Vendas e melhoria continua
Ver `docs/sales-analysis.md`. Resumo: importar relatorio em `sales/imports/`, `/importar sales <arquivo>`,
analise mensal em `sales/reports/`, recomendacoes viram decisoes do operador.

## 8. Estados possiveis de uma etapa
| Status | Significado |
|---|---|
| not_started | Ainda nao iniciada |
| in_progress | Agente trabalhando |
| waiting_operator | Aguardando acao manual do operador (ver `pending_operator_actions`) |
| in_review | Entregavel pronto, aguardando revisor ou operador |
| changes_requested | Devolvida para ajustes |
| blocked | Falta insumo ou decisao (ver `blockers`) |
| approved | Concluida e aprovada |
| skipped | Nao se aplica (ex.: fidelidade biblica em livro nao religioso), com motivo |

## 9. Git
- Commit apos cada mudanca de etapa: `[<id>] <etapa>: <resumo>`.
- `git push` so com autorizacao do operador (pode ser dada uma vez como regra permanente).
- Arquivos grandes (imagens finais, PDFs) podem ficar fora do Git se o repositorio crescer demais; ver `.gitignore`.

## 10. Migrar para outro computador Windows
Clonar o repositorio, instalar Claude Code e Git. Nao ha banco de dados, servidor ou dependencias.
Imagens e PDFs ignorados pelo Git precisam ser copiados a parte (ex.: pasta sincronizada).
