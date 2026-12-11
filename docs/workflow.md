# Fluxo editorial: iniciar, continuar e concluir

## Visao geral

```
IDEIA DO OPERADOR ("Crie uma historia biblica de Noe.")
  -> P1 pesquisa curta -> P2 historia, paginas e biblia visual -> P3 prompt unico do Color Koala   (uma resposta so)
  -> P4 operador gera o livro no Color Koala [H] -> P5 Claude confere os PDFs e pede correcoes
  -> P6 publicacao manual [H] -> P7 localizacao -> P8 vendas
[H] = o operador executa/aprova.  Pesquisa longa de nicho (R1-R4 em research/) e opcional.
```

Fonte unica das etapas: `config/stages.json`. Criterios: `docs/stage-gates.md`.
O Claude avanca sozinho em tudo que e editorial, tecnico e reversivel; registra premissas em `docs/DECISIONS.md`.

## 0. Primeira vez neste computador
1. Instalar o Git para Windows (se ainda nao houver) e clonar o repositorio.
2. Abrir o Claude Code na pasta do projeto. O `CLAUDE.md` e os agentes em `.claude/agents/` sao carregados automaticamente.
3. Rodar `/status` para ver o estado. Opcional: `powershell -ExecutionPolicy Bypass -File tools\check-project.ps1`.

## 1. Iniciar uma pesquisa
1. `/nova-pesquisa <tema>` (ex.: `/nova-pesquisa livros de colorir biblicos 4-8 anos`).
2. O coordenador cria `research/N000X-slug/` a partir de `templates/research/`, define perguntas e marketplaces
   (decisao propria, registrada) e chama o `market-intelligence` (R1).
3. Coletas que dependem de ferramentas viram prompts em `prompts/outbox/` e pendencias no `status.json`.
4. R2 (`competitor-intelligence`) e R3 (`market-intelligence`) seguem quando os insumos estiverem completos.
5. Em R4 o operador decide: `/aprovar N000X R4 aprovado para livro piloto em en-US` (ou aprofundar/arquivar).

## 2. Iniciar um livro (fluxo principal)
O operador escreve uma ideia em texto livre (ou `/novo-livro <ideia>`). O Claude cria `books/B000Y-slug/` a partir de
`templates/book/`, faz P1-P3 sem perguntas e responde em 3 partes: pesquisa e decisao editorial, configuracoes do
Color Koala e o prompt final num bloco unico (tambem salvo em `prompts/color-koala.md`).
Nenhuma imagem e gerada antes do prompt; nao ha folhas-modelo nem prompts por ilustracao.

## 3. Ciclo com o Color Koala
1. O operador abre o Color Koala em Publishing Mode, cola o prompt e confirma as configuracoes que a ferramenta pedir
   (o Color Koala trabalha em conversa: em geral 3 a 7 mensagens).
2. Revisa paginas e capa na propria conversa e baixa os PDFs de interior e capa e o arquivo de listing.
3. Envia os arquivos ao Claude, que confere (P5, `quality/technical-review.md`) e devolve pedidos de correcao prontos
   (`prompts/review-fix.md`) para colar na mesma conversa do Color Koala.
4. Sem bloqueantes, o operador avalia e publica manualmente (P6).

## 4. Continuar
`/continuar <id>`: o Claude le `status.json`, o controle de producao e `docs/DECISIONS.md`, faz o que estiver ao alcance
dele e diz qual acao manual falta.

## 5. Concluir
Uma edicao esta concluida quando o operador publica manualmente e preenche `production/publication-record.md`.
Depois disso o livro entra em P8 (vendas). Mudancas em livro publicado viram nova versao e nova publicacao manual.

## 6. Localizacao
So depois de validar a edicao-mestre, uma lingua por vez (en, es, de, fr, it): novo prompt do Color Koala com o texto
adaptado (nao literal), titulo, capa e metadados no idioma.

## 7. Vendas
Ver `docs/sales-analysis.md`.

## 8. Git
Commit a cada entrega (`[<id>] <etapa>: <resumo>`) e push para `Lucas-Coelho-Dev/publisher-ai-lab`.
PDFs em `production/final/` ficam fora do Git e sao entregues na conversa.
