# Prompt para o operador — Book Bolt: Arca de Noe

- Item: N0001-arca-de-noe-hibrido · Etapa: R1-market · Pendencia: P002
- Ferramenta: Book Bolt (conta do operador; o Claude nao acessa) · Criado em: 2026-12-11
- Salvar resultado em: `imports/2026-12-11_bookbolt_arca-de-noe.csv` (ou capturas em `imports/2026-12-11_bookbolt_capturas/`)

## Antes de tudo: o que a ferramenta oferece?
Ainda nao confirmamos os recursos do Book Bolt no seu plano. Responda em poucas linhas:
1. Quais telas de pesquisa voce tem (ex.: pesquisa de produtos, de palavras-chave, de categorias)?
2. Quais campos cada tela mostra (BSR, vendas estimadas, receita estimada, volume de busca, concorrencia)?
3. Da para exportar CSV?
4. Qual o plano e custo mensal?
Isso sera registrado em `docs/external-tools.md`.

## Se houver pesquisa de palavras-chave
Pesquisar e exportar: `noah's ark coloring book`, `noah's ark activity book`, `bible coloring book for kids`, `arche noah malbuch`.

## Se houver pesquisa de produtos
Filtrar por "noah's ark" em Books, amazon.com, e exportar os resultados com todos os campos disponiveis.

## O que trazer de volta
- CSV ou capturas, com a data da coleta.
- Qualquer estimativa de vendas da ferramenta sera tratada como ESTIMATIVA do metodo do Book Bolt, nunca como venda real.

## Atencao
Nao enviar login, senha ou capturas que mostrem dados da sua conta.
