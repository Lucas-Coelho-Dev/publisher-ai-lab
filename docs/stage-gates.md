# Criterios de aprovacao por etapa

Cada etapa so termina quando **todos** os itens obrigatorios estao cumpridos. Etapas com portao humano exigem,
alem disso, que o operador escreva a aprovacao (ex.: `/aprovar B0001-noe B1`). O coordenador registra
`approved_by`, `approved_at` e a nota em `status.json` e em `decisions.md`.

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

### B0 Abertura (humano)
- [ ] `research_id` aponta para pesquisa com R4 aprovado.
- [ ] Formato, faixa etaria, nivel de fidelidade biblica (se aplicavel) e serie definidos em `status.json`.
- [ ] `target_editions` iniciais com justificativa da pesquisa.
- [ ] Ferramentas externas previstas listadas em `status.json -> tools`.

### B1 Conceito (humano)
- [ ] Promessa do livro em uma frase e diferencial ligado a lacunas de R2.
- [ ] Plano de paginas completo (numero, tipo, resumo), coerente com o formato.
- [ ] Fichas de personagem completas para todos os personagens recorrentes.
- [ ] Referencias biblicas por episodio (se aplicavel).
- [ ] Riscos de originalidade checados (nomes e titulo pesquisados).

### B2 Manuscrito (auto, segue para B3)
- [ ] Todas as paginas do plano preenchidas (texto, cena, atividade).
- [ ] Atividades com instrucoes e gabarito.
- [ ] Notas de localizacao para trechos dificeis.
- [ ] Nenhuma citacao biblica literal sem licenca registrada.

### B3 Revisao editorial e biblica (revisor + humano)
- [ ] `review-report.md` com checklist completo.
- [ ] Zero achados BLOQUEANTES e zero IMPORTANTES em aberto.
- [ ] Veredito APROVADO ou APROVADO COM RESSALVAS.
- [ ] Se REPROVADO: etapa volta para B2 com `changes_requested`; nova revisao gera `review-report-v2.md`.

### B4 Producao visual (humano)
- [ ] `visual-bible.md` com fichas visuais e imagem de referencia aprovada por personagem.
- [ ] `image-plan.csv` cobre todas as paginas do manuscrito.
- [ ] Todas as imagens importadas avaliadas em `image-qa.csv` com resultado APROVADA.
- [ ] Paginas de colorir: linhas fechadas, sem cinza, sem repeticao de composicao.
- [ ] Resolucao suficiente para o tamanho de impressao (meta 300 DPI).
- [ ] Ferramenta e data de cada imagem no `ai-content-log.csv`.

### B5 Capa (humano)
- [ ] `cover-brief.md` lista padroes de mercado usados e elementos de concorrentes evitados.
- [ ] Titulo e subtitulo legiveis em miniatura.
- [ ] Personagens consistentes com a biblia visual.
- [ ] Nenhum logotipo, selo ou alegacao enganosa (ex.: "best-seller" sem base).
- [ ] Dimensoes da capa completa (frente, lombada, verso, sangria) calculadas para a contagem final de paginas.
- [ ] `cover-qa.md` preenchido sem falhas.

### B6 Localizacao (revisor + humano, por edicao)
- [ ] Edicao justificada por pesquisa em `localization-plan.md`.
- [ ] Variante linguistica definida.
- [ ] Texto localizado completo e revisado (`06-localization/<lang>/review-report.md` APROVADO).
- [ ] Traducao biblica usada e situacao de licenca registradas.
- [ ] Texto cabe nas areas previstas da diagramacao.

### B7 Metadados (humano, por edicao)
- [ ] Titulo, subtitulo, descricao, palavras-chave, categorias e faixa etaria preenchidos.
- [ ] Limites de caracteres conferidos na documentacao vigente (data registrada).
- [ ] Sem marcas de terceiros, nomes de autores concorrentes ou promessas enganosas.
- [ ] Preco proposto com royalty por unidade calculado e fonte do custo de impressao.

### B8 Pacote final (humano, por edicao)
- [ ] `print-specs.md` conferido com `config/kdp-reference.json` atualizado (verified_at recente).
- [ ] `preflight.md` sem falhas: dimensoes, sangria, margens, fontes, resolucao, paginas, PDF integro.
- [ ] Interior e capa revisados visualmente pelo operador (prova digital do KDP quando disponivel).
- [ ] Respostas da declaracao de IA preparadas a partir do `ai-content-log.csv`.
- [ ] Recomendado: pedir copia de prova impressa antes da primeira edicao de cada formato.

### B9 Publicacao (humano)
- [ ] Operador publicou manualmente e preencheu `publication-record.md` (data, ASIN, preco, respostas de IA).
- [ ] Nenhuma credencial registrada em arquivo.

### B10 Acompanhamento (continuo)
- [ ] Relatorios importados com periodo e fonte.
- [ ] Recomendacoes separadas por tipo (produto, capa, descricao, palavras-chave, preco, estrategia).
- [ ] Cada recomendacao com evidencia e nivel de confianca.
- [ ] Nenhuma alteracao feita: toda mudanca vira nova decisao do operador.
