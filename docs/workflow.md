# Fluxo editorial: iniciar, continuar e concluir

## Visao geral

```
PESQUISA (research/N0001-slug/)              LIVRO (books/B0001-slug/)
R1 mercado -> R2 concorrentes                P1 plano -> P2 prompts + atividades + PDF-rascunho
-> R3 pontuacao -> R4 decisao [H]            -> P3 folhas-modelo [H] -> P4 ilustracoes e capa
(pode correr em paralelo ao livro)           -> P5 diagramacao -> P6 revisao tecnica
                                             -> P7 publicacao manual [H] -> P8 localizacao -> P9 vendas
[H] = o operador avalia/aprova
```

Fonte unica das etapas: `config/stages.json`. Criterios: `docs/stage-gates.md`.
O Claude avanca sozinho em tudo que e editorial, tecnico e reversivel; registra premissas em `docs/DECISIONS.md`.

## 0. Primeira vez neste computador
1. Instalar o Git para Windows (se ainda nao houver) e clonar o repositorio.
2. Abrir o Claude Code na pasta do projeto. O `CLAUDE.md` e os agentes em `.claude/agents/` sao carregados automaticamente.
3. Para rodar os scripts Python no proprio computador (opcional): Python 3 com `pip install pillow reportlab`.
4. Rodar `/status` para ver o estado. Opcional: `powershell -ExecutionPolicy Bypass -File tools\check-project.ps1`.

## 1. Iniciar uma pesquisa
1. `/nova-pesquisa <tema>` (ex.: `/nova-pesquisa livros de colorir biblicos 4-8 anos`).
2. O coordenador cria `research/N000X-slug/` a partir de `templates/research/`, define perguntas e marketplaces
   (decisao propria, registrada) e chama o `market-intelligence` (R1).
3. Coletas que dependem de ferramentas viram prompts em `prompts/outbox/` e pendencias no `status.json`.
4. R2 (`competitor-intelligence`) e R3 (`market-intelligence`) seguem quando os insumos estiverem completos.
5. Em R4 o operador decide: `/aprovar N000X R4 aprovado para livro piloto em en-US` (ou aprofundar/arquivar).

## 2. Iniciar um livro
`/novo-livro <titulo> [pesquisa]`. O Claude cria `books/B000Y-slug/` a partir de `templates/book/`, executa P1 e P2
(brief, paginas, biblia visual, prompts, atividades e PDF-rascunho) e entrega o pacote ao operador.

## 3. Ciclo com as ferramentas externas
1. O operador executa os prompts de `books/<id>/prompts/` na ordem de `prompts/README.md`.
2. Envia as imagens na conversa (ou salva em `assets/`).
3. O Claude confere cada imagem, registra em `production/production-log.csv` e devolve correcoes especificas
   (prompts R-01 a R-07 de `prompts/review-fix.md`) ou aprova a versao.
4. Com todas as imagens aprovadas, o Claude gera o PDF final e roda a revisao tecnica.

## 4. Continuar
`/continuar <id>`: o Claude le `status.json`, o controle de producao e `docs/DECISIONS.md`, faz o que estiver ao alcance
dele e diz qual acao manual falta.

## 5. Concluir
Uma edicao esta concluida quando o operador publica manualmente e preenche `production/publication-record.md`.
Depois disso o livro entra em P9 (vendas). Mudancas em livro publicado viram nova versao e nova publicacao manual.

## 6. Localizacao
So depois de validar a edicao-mestre, uma lingua por vez (en, es, de, fr, it). As ilustracoes nao tem texto e sao
reaproveitadas; texto, atividades, titulo, capa e metadados sao adaptados.

## 7. Vendas
Ver `docs/sales-analysis.md`.

## 8. Git
Commit a cada entrega (`[<id>] <etapa>: <resumo>`) e push para `Lucas-Coelho-Dev/publisher-ai-lab`.
PDFs em `production/final/` ficam fora do Git e sao entregues na conversa.
