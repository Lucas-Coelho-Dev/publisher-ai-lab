# Decisões e premissas do projeto

Decisões globais e de cada livro, com motivo. Nunca apagar entradas; corrigir com nova linha.

| Data | Assunto | Decisao | Motivo | Quem decidiu |
|---|---|---|---|---|
| 2026-12-11 | Arquitetura | Estrutura inicial: coordenador + 6 agentes, arquivos Markdown/JSON/CSV, Git, sem integracoes externas | Pedido inicial do operador | Lucas |
| 2026-12-11 | Pontuacao | Modelo v1.0: demanda 20, estabilidade 15, concorrencia 20, avaliacoes 20, margem 15, diferenciacao 10 | Pedido inicial do operador | Lucas |
| 2026-12-11 | Traducoes biblicas | Padrao: parafrase propria; citacao literal so com licenca/dominio publico verificado por mercado | Risco de direitos autorais | proposta do Claude (ver linhas abaixo) |
| 2026-12-11 | Conteudo de IA | Tudo que agentes e ferramentas de imagem criam e tratado como "gerado por IA" na declaracao do KDP | Postura conservadora frente a politica do KDP | proposta do Claude (ver linhas abaixo) |
| 2026-12-11 | Hospedagem | Repositorio privado no GitHub | Pedido do operador | Lucas |
| 2026-12-11 | Operação | Claude trabalha com autonomia: decide o que é editorial, técnico e reversível; operador só executa ferramentas externas, avalia folhas-modelo e PDF final, e aprova publicação, gastos e ações financeiras | Prompt mestre do operador | Lucas |
| 2026-12-11 | Estrutura | Livro concentrado em `books/<id>/` com `prompts/`, `assets/`, `production/`, `quality/`; etapas do livro simplificadas para P1 a P9; decisões globais em `docs/DECISIONS.md` | Prompt mestre pede estrutura simples; manter tudo do livro numa pasta facilita multi-livro | Claude |
| 2026-12-11 | Ferramentas | Picsart Flow para folhas-modelo, ilustrações e arte de capa; Canva para texto da capa; scripts próprios para atividades e diagramação; Book Bolt opcional para pesquisa | Picsart documenta fluxo com referências de personagem; scripts garantem precisão de grades e margens | Claude |
| 2026-12-11 | Ferramentas | Color Koala fora do fluxo: nenhuma ferramenta verificável com esse nome foi encontrada | Não presumir funcionalidades | Claude |
| 2026-12-11 | Mercado | Paperback KDP não é vendido na Amazon.com.br [N0001/E0001]. Edição pt é a mestre/validação (amazon.com, amazon.es); primeira edição comercial recomendada: en-US | Documentação KDP | Claude |
| 2026-12-11 | B0001 | 24 páginas, 14 ilustrações, 8,5 x 11 pol, P&B, sem sangria, margem 0,5 pol, fonte Andika (OFL) | Prompt mestre + KDP | Claude |
| 2026-12-11 | B0001 | Deus só como luz; ninguém na água; altar sem sacrifício; noras só em I-07; sem jogo de 7 erros; impressão frente e verso com recomendação de lápis/giz | Adequação a 6-8 anos e viabilidade com IA | Claude |
| 2026-12-11 | B0001 | Título "A Arca de Noé e a Pombinha Lia" (busca de títulos iguais pendente) | Destaca o diferencial (personagem-guia) | Claude |
| 2026-12-11 | Traduções bíblicas | Paráfrase própria por padrão (decisão confirmada pela autonomia dada pelo operador) | Risco de direitos | Claude |
| 2026-12-11 | Conteúdo de IA | Texto e ilustrações declarados como "gerados por IA"; atividades por algoritmo declaradas como sem IA | Política KDP G200672390 | Claude |
| 2026-12-11 | B0001 | Ferramenta principal de imagens: ChatGPT Images (2.5), numa conversa só guiada pelo prompt mestre `books/B0001-arca-de-noe/prompts/master-prompt-chatgpt.md`. Picsart Flow fica como alternativa | Pedido do operador por um prompt mestre único. Nenhum gerador de livros pesquisado (Inkfluence, KDP Builder, ColorBliss) junta história, colorir, vários personagens fixos e atividades; o ChatGPT aceita referências na conversa e edita só o que foi pedido. Atividades e diagramação continuam por script, porque são mais exatos | Claude |
| 2026-12-11 | Ferramentas | Correção: o Color Koala existe (colorkoala.ai). A entrada anterior "não encontrada" estava errada | Indicação do operador e verificação no site/FAQ | Claude |
| 2026-12-11 | B0001 | Color Koala vira a ferramenta das 14 ilustrações (Publishing Mode, 14 páginas, US Letter retrato, folhas-modelo CS-01..CS-04 como referência). ChatGPT Images fica com folhas-modelo, correções e arte da capa. Substitui a decisão do prompt mestre do ChatGPT | Interface real do Color Koala é por campos; ele gera livro de colorir inteiro, mas não garante personagens fixos sem referência | Claude |
| 2026-12-11 | B0001 | 14 ilustrações ≠ 24 páginas: as outras 10 páginas são texto, atividades por script, créditos e certificado, montadas no PDF por `build_interior.py` | Evitar que a ferramenta gere 24 desenhos | Claude |
| 2026-12-11 | B0001 | Toda ilustração em retrato 3:4 (mín. 2250×3000 px), faixa superior vazia (20% nas cenas, 15% nas demais) para o texto sobreposto; preto sólido só em pupilas e detalhes pequenos | Evitar imagem quadrada em página vertical, garantir área de texto e economia de tinta/área colorível | Claude |
