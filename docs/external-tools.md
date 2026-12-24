# Ferramentas externas e ciclo de prompts

Nesta versao nao ha integracao automatica. O ciclo e sempre:

```
Claude grava prompt  ->  operador executa na ferramenta  ->  operador salva resultado em imports/  ->  Claude analisa
prompts/outbox/            (manual)                           imports/                                   status.json
```

## Convencoes
- Prompt: `prompts/outbox/AAAA-MM-DD_<ferramenta>_<assunto>.md` (template `templates/shared/operator-prompt.md`).
- Resultado: `imports/AAAA-MM-DD_<ferramenta>_<assunto>.<ext>` (csv, png, pdf, txt, ou captura de tela).
- Apos processar: mover o prompt para `prompts/done/` e remover a pendencia do `status.json`.
- Se o resultado nao atender ao pedido, registrar o problema e gerar novo prompt com sufixo `-v2`.
- Capturas de tela nunca devem mostrar dados de conta, e-mail, valores de royalties de terceiros ou credenciais.

## Registro de ferramentas
Preencher **somente com o que o operador confirmou** usando a ferramenta. Nada aqui e presumido.

| Ferramenta | Uso | Recursos confirmados | Fonte | Situação |
|---|---|---|---|---|
| Picsart (Flow e CLI `gen-ai`) | Páginas do livro em lote | Flow com um prompt gera uma imagem só (testado pelo operador: saiu uma prancha com 24 miniaturas). CLI `@picsart/gen-ai` (Node 22+): `gen-ai login` no navegador, `gen-ai batch run manifest.json` com `jobs` (`id`, `model`, `prompt`, `aspectRatio`, `imageUrls`), `--dry-run`, `batch resume`, `pricing`; usa créditos da conta; modelos incluem `gpt-image-2` e `topaz-upscale-image` | picsart.com/gen-ai-cli, picsart.github.io/picsart-mcp-cli-docs, pacote npm 2026-12-11 | Assinatura de 1 mês do operador; em uso no B0001 |
| FLUX.2 klein 4B (`tools/gerar_local.py`) | Ilustrações do miolo e da capa sem créditos | Modelo aberto, Apache 2.0, roda no ambiente do Claude sem GPU: 2 a 3 min por página com um personagem, cerca de 5 min com três (896×1184). Aceita imagens de referência para manter o personagem. Falha com contagem exata (pares de animais) e copia a cena quando a referência é uma cena inteira | huggingface.co/black-forest-labs/FLUX.2-klein-4B; teste próprio em 2026-12-23 | Testado; proposto como padrão para os próximos livros |
| Picsart API REST (pipeline automático) | Ilustrações e ampliação sem o operador rodar nada | `POST https://api.picsart.com/workflows/v1/models/execute`, `Authorization: Bearer <PICSART_API_KEY>`; corpo `{"params":{"model":"gpt-image-2","params":{prompt, aspectRatio, quality, count, imageUrls}}}`, resposta síncrona com `response.result.url`; `topaz-upscale-image` com `imageUrls`. Chave criada no painel da Picsart (mostrada uma vez); usa o mesmo saldo de créditos da conta. Preço por modelo não publicado na página da API: conferir com `gen-ai pricing` | picsart.com/api-platform/docs (authentication, models/gpt-image-2/api, models/topaz-upscale-image/api), picsart.github.io/picsart-mcp-cli-docs/guide/authentication, lidos em 2026-12-13 | Pronto no `tools/pipeline.py`; depende da chave como segredo e de liberar `api.picsart.com` na rede do ambiente |
| Canva | Reserva para ajustar texto da capa | Exporta PDF; gerador de página para colorir a partir de foto | canva.com (2026) | Sangria e marcas de corte a conferir na exportação |
| Book Bolt | Pesquisa de nichos e concorrentes (opcional) | Segundo análises de terceiros: pesquisa de produtos/palavras-chave e editor de interiores | Reviews (não oficial) | Opcional; não usado no B0001 |
| Color Koala | **Ferramenta principal: produz o livro inteiro** | Agente em conversa (Capafy). Modos Standard, Publishing (3–7 mensagens) e Storybook (6+). Publishing: descrever tema, público, estilo e plataforma (KDP padrão); definir trim size, número de páginas, tipo de papel, verso em branco e tinta; revisar interior e capa; baixar PDF do interior, PDF da capa (wrap, 300 DPI CMYK) e listing (título, subtítulo, autor, descrição, 7 palavras-chave); confere páginas, dimensões, resolução e regra de texto na lombada. Storybook põe legendas curtas, mas os tamanhos não são garantidos para KDP. Aceita imagens de referência; consistência de personagem depende de descrição detalhada. Limite de páginas, lista de tamanhos e texto em páginas no Publishing não documentados | colorkoala.ai, /faq, /modes/publishing, /modes/storybook (lidos em 2026-12-11) | Em uso (B0001) |
| Calculadora de capa do KDP | Medidas e modelo da capa | Oficial e gratuita | kdp.amazon.com | Usar em toda capa |
| Scripts do projeto | Reserva: atividades exatas e PDF próprio | `tools/make_activities.py`, `tools/build_interior.py` | Este repositório | Só se o Color Koala falhar |
| Amazon (busca manual) | Concorrentes, títulos, preços | Navegação sem login | — | A leitura automática é bloqueada pela Amazon |

Para incluir uma nova ferramenta, registrar em `docs/DECISIONS.md`: motivo, qualidade esperada,
custo, disponibilidade e termos de uso comercial.

## O que sempre perguntar ao operador antes do primeiro uso de uma ferramenta
1. Quais campos ou telas a ferramenta mostra (para nao pedir dado que ela nao oferece)?
2. Ela exporta CSV ou so tela?
3. Os termos permitem uso comercial das imagens geradas e em livros impressos?
4. Ha limite de geracoes ou custo por uso?
