# Padroes de dados e evidencias

## Tipos de dado
| Tipo | Definicao | Exemplo |
|---|---|---|
| **FATO** | Observado diretamente em fonte identificavel, em data conhecida | "BSR 12.345 em Livros, amazon.com, 2026-12-11, pagina do produto" |
| **ESTIMATIVA** | Calculado ou modelado (por nos ou por ferramenta) a partir de fatos | "~8 vendas/dia segundo ferramenta X, metodo proprio" |
| **HIPOTESE** | Suposicao a testar, sem evidencia suficiente | "Pais na Alemanha preferem livros com versiculo impresso" |

Regras:
- Estimativa de ferramenta de terceiros e sempre ESTIMATIVA, mesmo que a ferramenta a apresente como numero exato.
- BSR e posicao relativa e volatil, especifica de marketplace e categoria. Registrar sempre com data e hora aproximada.
- Uma unica observacao de BSR nao demonstra estabilidade.
- Hipotese nunca e usada como base unica de nota maxima (ver `config/scoring-model.json`).

## Confianca
| Nivel | Quando usar |
|---|---|
| alta | Varias fontes independentes concordam, ou fato direto e recente |
| media | Uma fonte confiavel, ou estimativa com metodo conhecido |
| baixa | Fonte unica fraca, dado antigo (> 90 dias), metodo desconhecido |

## Registro de evidencias (`evidence.csv`)
Colunas: `evidence_id,collected_at,source_type,source,marketplace,data_type,claim,value,unit,confidence,collected_by,file_ref,notes`

- `source_type`: amazon_page, tool_export, tool_screen, web_article, operator_observation, kdp_report, kdp_help.
- `source`: URL publica ou nome da ferramenta e tela. Nunca colar URLs com parametros de sessao.
- `collected_by`: operador ou agente.
- `file_ref`: arquivo em `imports/` quando houver.

## Como citar em documentos
Escrever a conclusao e entre colchetes os IDs: "Ha demanda perene por livros de colorir sobre a Arca de Noe [E0003, E0007]".
Conclusao sem ID e lida como opiniao e deve ser marcada como HIPOTESE.

## Datas e validade
- Dados de mercado com mais de 90 dias: confianca no maximo "baixa" ate nova coleta.
- Regras do KDP: conferir `verified_at` em `config/kdp-reference.json`.
