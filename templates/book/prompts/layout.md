# Diagramação do interior — B0001

> Modelo copiado do B0001 como exemplo. Adapte ferramentas, ordem e medidas ao livro novo.

## Especificações (conferidas em 2026-12-11)
| Item | Valor | Fonte |
|---|---|---|
| Tamanho | 8,5 x 11 pol, **sem sangria** (fundo branco até a borda) | decisão do projeto |
| Páginas | 24 (mínimo do paperback, número par) | KDP |
| Margem interna mínima (24 a 150 páginas) | 0,375 pol | [guia KDP de margens](https://kdpbuilder.com/guides/kdp-bleed-and-margins), a reconferir no painel |
| Margem externa mínima sem sangria | 0,25 pol | idem |
| **Margem usada** | **0,5 pol (1,27 cm) em todos os lados** | acima do mínimo; cobre a margem de segurança de 1,3 cm |
| Resolução das imagens | mínimo 300 DPI no tamanho impresso | [KDP](https://kdp.amazon.com/en_US/help/topic/G201834260) |
| Fonte | Andika (SIL, licença OFL, feita para leitores iniciantes), incorporada no PDF | `tools/fonts/` |
| Tamanhos | título 40 pt; texto das cenas 20 pt; enunciados 22 pt; perguntas 17 pt | |

## Como o PDF é montado (automático)
O layout das 24 páginas está em `production/layout.json`. O script `tools/build_interior.py` monta o PDF:
- Cenas: texto centralizado no topo e ilustração ajustada ao espaço restante, sem distorção.
- Atividades: enunciado no topo e a atividade gerada por script.
- Páginas 2, 19, 21 e 24: recortes automáticos da folha de poses de Lia (CS-05, quadrantes 2x2).
- Imagem ausente vira caixa tracejada com o ID; imagem abaixo de 300 DPI é listada como erro.

Comando (eu rodo; não precisa de nada no seu computador):
```
python tools/build_interior.py books/B0001-arca-de-noe/production/layout.json
```
Saída: `production/final/B0001_interior_pt.pdf`.

## Alternativa manual no Canva (só se você preferir montar à mão)
1. Design personalizado 8,5 x 11 pol, 24 páginas. Ative réguas e guias com margem de 0,5 pol.
2. Siga a tabela de `pages.md`: texto no topo (até 2,2 pol de altura), imagem embaixo, sem ultrapassar as guias.
3. Exporte como PDF para impressão, **sem** marcas de corte e **sem** sangria.

## Antes de enviar ao KDP
Rodar a revisão técnica (`quality/technical-review.md`) e conferir a prévia do KDP página por página.
