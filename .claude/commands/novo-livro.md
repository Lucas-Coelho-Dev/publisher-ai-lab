---
description: Transforma uma ideia simples em livro completo e entrega o prompt unico para o Color Koala (P1 a P3)
argument-hint: <ideia, ex.: "Crie uma historia biblica de Noe.">
---
Ideia: $ARGUMENTS

Siga a secao 1 do `CLAUDE.md`, sem perguntas e sem gerar imagens:
1. Descubra o proximo ID livre `B000Y` em `books/`, crie um slug curto sem acentos e copie `templates/book/`
   (substitua `__ID__`, `__TITLE__`, `__RESEARCH_ID__` e `__DATE__`). Livro ja existente sobre o tema: reaproveite a pasta.
2. P1: pesquisa curta na web com fontes reais; resumo e decisoes no `brief.md`.
3. P2: historia completa e paginas (`pages.md`), personagens e regras visuais (`visual-bible.md`).
4. P3: confira as funcoes atuais do Color Koala e escreva `prompts/color-koala.md` (configuracoes + prompt unico).
5. Atualize `status.json` (current_stage P4-tool-production, pendencia do operador), `ai-content-log.csv`,
   `docs/DECISIONS.md` (uma linha por decisao importante); commit e push.
6. Responda em 3 partes: pesquisa e decisao editorial; configuracoes da ferramenta; prompt final num bloco unico.
