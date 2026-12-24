---
description: Ideia -> livro pronto para imprimir em varios idiomas (padrao en, pt, es), com ilustracoes da Picsart e arquivos para KDP, IngramSpark e Lulu
argument-hint: <ideia, ex.: "Crie uma historia biblica de Jonas.">
---
Ideia: $ARGUMENTS

Rota automatica (`docs/pipeline-automatico.md`). Sem perguntas ao operador, exceto bloqueio real.
1. Proximo ID livre `B000Y` em `books/`, slug curto sem acentos; copie `templates/book/` (substitua `__ID__`,
   `__TITLE__`, `__RESEARCH_ID__`, `__DATE__`).
2. P1: pesquisa curta na web com fontes reais (concorrentes, precos, criticas, palavras-chave por idioma);
   resumo e decisoes no `brief.md`. Nada de vendas inventadas.
3. P2: escreva `book.json` a partir de `templates/book/book.json`: titulo, subtitulo, todas as paginas e textos
   em **en, pt e es** (texto nativo, nao traducao literal; parafrase biblica propria), 10 a 14 ilustracoes
   principais com cena descrita, estilo, personagens com descricao visual completa, capa sem texto na arte
   (o script escreve o titulo), texto do verso, `filler_page` e `listing` (7 palavras-chave por idioma).
4. `python3 tools/pipeline.py check books/<id>/book.json` ate dar OK.
5. Ilustracoes:
   - Se `PICSART_API_KEY` existir: `python3 tools/pipeline.py generate books/<id>/book.json`
     (gasta creditos do operador: faca so a geracao inicial e refacoes pontuais com `--only`).
   - Senao: `python3 tools/pipeline.py manifest books/<id>/book.json` e peca ao operador para rodar
     `books/<id>/picsart/gerar.ps1` e devolver `saida/resultados.json`; depois
     `python3 tools/pipeline.py import books/<id>/book.json <resultados.json>`.
6. Confira as imagens (olhe cada pagina): personagem errado, texto desenhado, area de texto ocupada.
   Refaca so as ruins (`generate --only p05,p09`, ou novo manifesto so com elas).
7. `python3 tools/pipeline.py build books/<id>/book.json`; olhe as previas e o `RELATORIO.md`.
   Pendencia em negrito no relatorio = nao esta pronto; nunca chame de pronto para publicacao.
8. Copie o `.zip` do pacote para `/mnt/project-files/publisher-ai-lab/<id>/`; atualize `status.json`,
   `ai-content-log.csv`, `production/production-log.csv` e `docs/DECISIONS.md`; commit `[<id>] P2-P5: ...` e push.
9. Resposta curta: o que ficou pronto, o pacote, e a acao do operador (rodar o gerar.ps1, ou revisar e publicar).
