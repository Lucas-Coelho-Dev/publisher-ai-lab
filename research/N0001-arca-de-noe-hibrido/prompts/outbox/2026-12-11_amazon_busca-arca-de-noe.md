# Prompt para o operador — Busca manual na Amazon: Arca de Noe

- Item: N0001-arca-de-noe-hibrido · Etapa: R1-market · Pendencia: P001
- Ferramenta: navegador comum, **sem fazer login** (ou janela anonima) · Criado em: 2026-12-11
- Salvar resultado em: `imports/2026-12-11_amazon_busca-arca-de-noe.csv` e capturas em `imports/2026-12-11_amazon_capturas/`

## O que fazer
1. Para cada marketplace abaixo, buscar as palavras-chave na categoria **Livros** e anotar os **20 primeiros resultados organicos** (pular os marcados como "Patrocinado", mas anotar quantos patrocinados apareceram).
2. Abrir a pagina de cada produto e copiar os campos da tabela.
3. Tirar uma captura da primeira pagina de resultados de cada busca (para analise de capas).
4. Se der tempo, comecar so por amazon.com e amazon.de e trazer o resto depois. Parcial e melhor que nada.

## Palavras-chave
| Marketplace | Buscas |
|---|---|
| amazon.com | `noah's ark coloring book for kids`, `noah's ark activity book`, `bible story coloring book ages 6-8` |
| amazon.co.uk | `noah's ark colouring book`, `noah's ark activity book` |
| amazon.de | `arche noah malbuch`, `arche noah kinderbuch` |
| amazon.fr | `arche de noé coloriage`, `arche de noé livre enfant` |
| amazon.es | `arca de noé libro para colorear`, `arca de noé libro infantil` |
| amazon.it | `arca di noè libro da colorare`, `arca di noè libro bambini` |

## Colunas do CSV (uma linha por livro)
`marketplace,busca,posicao,asin,titulo,autor_ou_editora,formato,paginas,dimensoes,preco,moeda,bsr,categoria_bsr,nota_media,num_avaliacoes,data_publicacao,data_coleta,observacoes`

- BSR esta em "Detalhes do produto" ("Ranking dos mais vendidos"). Copiar o numero e a categoria principal.
- Pode ser planilha (Excel/Google Sheets) exportada como CSV.

## O que trazer de volta
- O CSV, as capturas e a data/hora aproximada da coleta.
- Para os 5 livros mais bem colocados em amazon.com: copiar 3 avaliacoes negativas (1-3 estrelas) e 3 positivas, so um resumo de 1 linha cada, em `imports/2026-12-11_amazon_avaliacoes.csv` com colunas `asin,estrelas,resumo`.

## Atencao
- Nao incluir dados de conta, e-mail ou historico pessoal nas capturas.
- BSR muda varias vezes por dia: anotar a data. Ele sera tratado como indicador relativo, nao como vendas.
