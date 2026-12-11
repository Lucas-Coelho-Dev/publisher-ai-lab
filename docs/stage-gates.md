# Criterios de aprovacao por etapa

Cada etapa so termina quando **todos** os itens obrigatorios estao cumpridos. O Claude avanca sozinho nas etapas
**auto**. Nas etapas **humano** (P3 folhas-modelo e P7 publicacao) o operador avalia e escreve a aprovacao;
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

### P1 Plano (auto)
- [ ] `brief.md` em no maximo uma pagina: publico, proposta, diferencial, estrutura, decisoes.
- [ ] `pages.md`: cada pagina com funcao clara, texto final curto, ilustracao e ferramenta.
- [ ] Numero par de paginas e minimo de 24 (paperback).
- [ ] `visual-bible.md` com blocos fixos de estilo, restricoes, personagens, animais e objetos recorrentes.
- [ ] Decisoes biblicas definidas (representacao de Deus, temas delicados, acrescimos ficcionais).

### P2 Prompts e rascunho (auto)
- [ ] Prompts gerados por `tools/build_prompts.py`, sem lacunas para o operador preencher.
- [ ] Folhas-modelo antes das cenas; cada cena lista as referencias a anexar.
- [ ] Prompt de capa com medidas calculadas e texto definido.
- [ ] Atividades exatas geradas por script, com solucoes.
- [ ] PDF-rascunho gerado por `tools/build_interior.py` com o numero certo de paginas.
- [ ] `production/production-log.csv` com uma linha por item a produzir.

### P3 Folhas-modelo (humano)
- [ ] Todas as folhas importadas e conferidas pelo Claude (marcas fixas de cada personagem visiveis).
- [ ] Operador avaliou e aprovou as folhas que servirao de referencia.

### P4 Ilustracoes e capa (auto, com correcoes)
- [ ] Cada ilustracao conferida: consistencia, anatomia, linhas fechadas, sem cinza nem texto, margem, resolucao.
- [ ] Nenhuma composicao repetida.
- [ ] Capa: legivel em miniatura, sem elementos de concorrentes, medidas pela calculadora do KDP.
- [ ] Versao aprovada registrada no controle de producao.

### P5 Diagramacao (auto)
- [ ] PDF gerado sem imagens pendentes e sem alerta de resolucao.
- [ ] Margens e tamanho conforme `prompts/layout.md`; fontes incorporadas.

### P6 Revisao tecnica (auto, bloqueante)
- [ ] `quality/technical-review.md` sem itens bloqueantes.
- [ ] Revisao editorial e biblica independente com veredito APROVADO ou APROVADO COM RESSALVAS.
- [ ] Busca de titulos iguais feita; autor/selo definido; declaracao de IA preparada.

### P7 Publicacao (humano, por edicao)
- [ ] Operador conferiu a previa do KDP e publicou manualmente.
- [ ] `production/publication-record.md` preenchido (data, ASIN, preco, respostas de IA). Nenhuma credencial em arquivo.

### P8 Localizacao (auto + revisao, uma lingua por vez)
- [ ] Edicao-mestre validada antes de comecar.
- [ ] Idioma justificado por pesquisa em `localization-plan.md`.
- [ ] Texto adaptado (nao literal), atividades refeitas no idioma, titulo e metadados nativos.
- [ ] Revisao independente aprovada.

### P9 Acompanhamento (continuo)
- [ ] Relatorios importados com periodo e fonte.
- [ ] Recomendacoes com evidencia e confianca; nenhuma alteracao feita sem o operador.
