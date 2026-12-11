# Onde e em que ordem executar cada prompt — B0001

> **Caminho principal (atualizado em 2026-12-11):** 1) `chatgpt-references.md` gera as folhas-modelo CS-01 a CS-05; 2) `color-koala.md` gera as 14 ilustrações usando essas folhas como referência; 3) `cover.md` faz a capa. Os prompts de Picsart Flow abaixo ficam como alternativa para refazer uma página isolada.

## Ferramenta escolhida para cada tarefa
| Tarefa | Ferramenta | Por quê | Situação |
|---|---|---|---|
| Folhas-modelo e ilustrações | **Picsart Flow** (nó de imagem) | A Picsart documenta fluxos com folha de personagem e imagens de referência para manter consistência ([tutorial](https://picsart.com/tutorials/how-to-keep-ai-characters-consistent-across-images-with-picsart-flow/)). Oferece vários modelos, como FLUX.2 e Ideogram Character | Recursos do seu plano a confirmar no primeiro uso (passo 0) |
| Páginas de colorir sem personagens (alternativa) | Canva, gerador de páginas para colorir | Converte uma imagem em contorno ([página](https://www.canva.com/ai-coloring-page-generator/)). Não mantém personagens fixos | Só como plano B para CS-00 |
| Labirinto, caça-palavras, ligue os pontos | Script do projeto (`tools/make_activities.py`) | Precisão total: IA de imagem erra grades e números | **Pronto** em `assets/activities/` |
| Diagramação do interior e PDF | Script do projeto (`tools/build_interior.py`) | Margens exatas, fontes incorporadas, checagem de resolução | **Rascunho pronto**; o final sai quando as imagens chegarem |
| Capa | Picsart Flow (arte) + Canva (texto e montagem) + modelo oficial do KDP | Ver `cover.md` | Prompt pronto |
| Pesquisa de concorrentes na Amazon | Busca manual (Book Bolt é opcional) | A Amazon bloqueia leitura automática | Ver `research/N0001-arca-de-noe-hibrido/` |
| Color Koala ([colorkoala.ai](https://colorkoala.ai/)) | As 14 ilustrações para colorir | Gera livro de colorir com PDF, aceita imagens de referência e pedidos de ajuste, uso comercial liberado | **Principal** (`color-koala.md`) |
| ChatGPT Images | Folhas-modelo, correções pontuais, arte da capa | Mantém o personagem na conversa e edita só o pedido | **Complementar** (`chatgpt-references.md`) |

## Passo 0: teste rápido do Picsart Flow (10 minutos)
1. Crie um Flow novo e adicione um **nó de imagem**.
2. Verifique e anote em `production/production-log.csv` (tarefa T-01): quais modelos aparecem, se dá para **anexar imagens de referência** e quantas, quais proporções existem (1:1, 4:5, 16:9) e o tamanho em pixels do resultado.
3. Rode o prompt **CS-00** em 2 modelos diferentes e fique com o que der linhas mais limpas e fechadas. Use esse modelo no livro todo.

Se o seu plano não aceitar imagens de referência: rode as folhas-modelo assim mesmo e, nas cenas, cole as descrições fixas, que já estão em cada prompt. A consistência fica menor e a revisão vai pedir mais correções.

## Ordem de execução
| Ordem | Arquivo | Anexar | Salvar em |
|---|---|---|---|
| 1 | `character-sheets/CS-00.md` (âncora de estilo) | nada | `assets/character-sheets/CS-00.png` |
| 2 | `character-sheets/CS-01.md` Lia | CS-00 | `assets/character-sheets/CS-01.png` |
| 3 | `character-sheets/CS-02.md` Noé e esposa | CS-00 | `assets/character-sheets/CS-02.png` |
| 4 | `character-sheets/CS-03.md` filhos | CS-00, CS-02 | `assets/character-sheets/CS-03.png` |
| 5 | `character-sheets/CS-04.md` noras | CS-00, CS-02 | `assets/character-sheets/CS-04.png` |
| 6 | `character-sheets/CS-05.md` poses de Lia | CS-00, CS-01 | `assets/character-sheets/CS-05_lia-poses.png` |
| ⏸ | **Mande as folhas CS-00 a CS-05 para eu conferir** antes das cenas | | |
| 7 | `illustrations/I-01.md` a `I-14.md` | conforme cada arquivo | `assets/illustrations/I-xx.png` |
| 8 | `cover.md` | CS-01, CS-02, CS-00 | `assets/cover/` |

## Regras para todas as gerações
- Copie o bloco do prompt inteiro, sem editar.
- Gere 4 variações, escolha uma e baixe no **maior tamanho disponível**, em PNG.
- Se o arquivo tiver menos pixels que o mínimo indicado, use o prompt U-01 de `review-fix.md`.
- Nunca peça texto dentro da imagem. Títulos e nomes entram na diagramação.

## Como me entregar os arquivos
Envie as imagens aqui na conversa, com o nome do arquivo (ex.: `CS-01.png`). Eu coloco cada uma na pasta certa, confiro, registro no controle de produção e aponto correções específicas.
