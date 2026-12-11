# Importacao e analise de vendas do KDP

## Importar
1. O operador baixa o relatorio no painel do KDP (Relatorios) manualmente. Nenhum acesso automatizado.
2. Salvar sem editar em `sales/imports/AAAA-MM-DD_kdp_<tipo>_<periodo>.<ext>` (ex.: `2027-02-01_kdp_royalties_2027-01.xlsx`).
   Se o formato for XLSX, o operador pode exportar a aba relevante como CSV; manter o original.
3. Pedir `/importar sales <arquivo>`. O coordenador normaliza as linhas para `sales/sales-ledger.csv`
   (formato em `templates/sales/sales-ledger.csv`), sem apagar linhas anteriores, e registra a importacao em
   `sales/import-log.csv`.
4. As colunas do relatorio do KDP podem mudar. Na primeira importacao de cada tipo de relatorio, o coordenador
   descreve o mapeamento de colunas em `sales/import-log.csv` e pede confirmacao ao operador.

## Analisar (P8, agente `market-intelligence`)
Relatorio mensal em `sales/reports/AAAA-MM_analise.md` (template `templates/sales/sales-analysis.md`) com:
- Unidades e royalties por livro, edicao, marketplace, formato e idioma.
- Evolucao temporal (mes a mes; nao concluir tendencia com menos de 3 periodos).
- Preco praticado x royalty por unidade.
- Ranking e concorrencia: so com novas observacoes datadas em `evidence.csv`.
- Recomendacoes classificadas (produto, capa, descricao, palavras-chave, preco, estrategia), cada uma com
  evidencia, confianca e o que medir depois.

## Limites
- Royalties do relatorio sao FATO para o periodo; projecoes sao ESTIMATIVA.
- Poucas vendas nao permitem conclusoes estatisticas: declarar isso explicitamente.
- O sistema nunca altera produtos publicados. Cada recomendacao aceita vira decisao do operador e,
  se mudar o livro, nova versao no fluxo (P4, P7 ou P5/P6 conforme o caso).
