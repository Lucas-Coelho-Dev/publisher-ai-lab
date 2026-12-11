# Criterios de aprovacao por etapa

Cada etapa so termina quando **todos** os itens obrigatorios estao cumpridos. O Claude avanca sozinho nas etapas
**auto**. Nas etapas **humano** (P4 producao no Color Koala e P6 publicacao) o operador avalia e escreve a aprovacao;
o Claude registra `approved_by`, `approved_at` e a nota em `status.json` e em `docs/DECISIONS.md`.

Legenda do portao: **auto** = segue apos checklist completo; **humano** = operador aprova;
**revisor + humano** = veredito APROVADO (ou COM RESSALVAS) do revisor e aprovacao do operador.

Regras gerais (valem para todas as etapas):
- [ ] Insumos obrigatorios de `config/stages.json` existem e estao aprovados.
- [ ] Entregaveis criados a partir dos templates, sem campos `PREENCHER` restantes.
- [ ] Nenhuma pendencia de operador aberta para esta etapa.
- [ ] Limitacoes e incertezas declaradas no entregavel.
- [ ] Usos de IA registrados em `ai-content-log.csv` (livros).

---

## Pesquisa de nicho

### R1 Pesquisa de mercado (auto)
- [ ] Tema, publico e perguntas da pesquisa definidos no `market-research.md`.
- [ ] Pelo menos 3 subnichos analisados, sendo 2 alternativos ao tema pedido.
- [ ] Palavras-chave por marketplace candidato em `keywords.csv`, com fonte e tipo de dado.
- [ ] Toda afirmacao quantitativa tem `evidence_id`.
- [ ] Sazonalidade discutida (ou declarada como desconhecida).
- [ ] Mercados/idiomas candidatos com justificativa; nenhum "todos por padrao".

### R2 Concorrentes (auto)
- [ ] 10 a 20 titulos por marketplace principal em `competitors.csv`, com data de coleta.
- [ ] Criterio de selecao dos titulos explicado.
- [ ] Avaliacoes categorizadas em `reviews.csv` com frequencia por categoria.
- [ ] Padroes de capa, preco, paginas e formato descritos em termos genericos.
- [ ] Elementos distintivos que **nao** podem ser usados listados.
- [ ] Necessidades nao atendidas identificadas, com evidencias.

### R3 Pontuacao (auto)
- [ ] Cada criterio com nota, `evidence_ids` e justificativa, ou "nao avaliado".
- [ ] Total marcado como COMPLETO ou PARCIAL, com maximo possivel.
- [ ] Confianca geral declarada (menor confianca entre criterios).
- [ ] `royalty-estimate.csv` com pelo menos 3 precos por marketplace principal e custo de impressao com fonte/data.
- [ ] Recomendacao clara: seguir, aprofundar ou arquivar, e alternativa sugerida.

### R4 Decisao (humano)
- [ ] Operador leu `scorecard.md`.
- [ ] Decisao registrada: aprovado para livro piloto / aprofundar / arquivar, com motivo.
- [ ] Se aprovado: formato, faixa etaria e edicoes iniciais sugeridas.

---

## Livro

### P1 Pesquisa curta (auto)
- [ ] Concorrentes reais com fonte e data (titulo, editora, preco, paginas, idade); elogios e criticas quando houver.
- [ ] Oportunidade e diferencial escritos em poucas linhas no `brief.md`; nada de venda ou demanda inventada.
- [ ] Mercado e idioma escolhidos considerando que o paperback KDP nao e vendido na Amazon.com.br.

### P2 Historia, paginas e biblia visual (auto)
- [ ] Historia completa (comeco, meio e fim), texto final curto por pagina, em `pages.md`.
- [ ] 24 paginas (minimo do paperback), 10 a 14 ilustracoes principais; cada pagina com funcao clara.
- [ ] Atividades que a ferramenta consegue desenhar com seguranca (sem labirinto ou caca-palavras que exijam exatidao).
- [ ] `visual-bible.md` com estilo, marcas fixas dos personagens, objetos recorrentes e regras biblicas.
- [ ] Personagem-guia original declarado como criacao, sem contradizer a Biblia; sem citacao literal de traducao.

### P3 Prompt unico (auto)
- [ ] Um bloco so, escrito para o Color Koala, com proposta, historia, paginas, personagens, estilo, atividades,
      consistencia, impressao, capa e listing. Sem tarefas para o operador dentro do bloco.
- [ ] Configuracoes da secao 1 de `prompts/color-koala.md` usam so campos documentados pela ferramenta.
- [ ] Nenhuma imagem gerada antes; nenhum prompt por ilustracao; nenhuma folha-modelo.

### P4 Producao no Color Koala (operador)
- [ ] Operador rodou o prompt e enviou PDF do interior, PDF da capa e listing.
- [ ] Arquivos registrados em `production/production-log.csv`.

### P5 Conferencia (auto, bloqueante)
- [ ] `quality/technical-review.md` sem bloqueantes: personagens consistentes, anatomia, linhas, sem cinza nem areas pretas
      grandes, texto igual a `pages.md` e sem erros, numero de paginas, margens, capa e lombada, regras biblicas.
- [ ] Pedidos de correcao prontos em ingles para colar no Color Koala.
- [ ] Busca de titulos iguais feita; autor/selo definido; declaracao de IA preparada.

### P6 Publicacao (humano, por edicao)
- [ ] Operador conferiu a previa do KDP e publicou manualmente.
- [ ] `production/publication-record.md` preenchido (data, ASIN, preco, respostas de IA). Nenhuma credencial em arquivo.

### P7 Localizacao (auto + revisao, uma lingua por vez)
- [ ] Edicao-mestre validada antes de comecar.
- [ ] Idioma justificado por pesquisa em `localization-plan.md`.
- [ ] Novo prompt do Color Koala com texto adaptado (nao literal), titulo e metadados nativos.
- [ ] Revisao independente aprovada.

### P8 Acompanhamento (continuo)
- [ ] Relatorios importados com periodo e fonte.
- [ ] Recomendacoes com evidencia e confianca; nenhuma alteracao feita sem o operador.
