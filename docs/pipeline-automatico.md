# Pipeline automatico (ideia -> livro pronto em varios idiomas)

Comando: `/livro-auto <ideia>`. O operador da a ideia; o Claude pesquisa, escreve, gera as ilustracoes na Picsart,
monta miolo e capas e entrega um pacote por idioma e por plataforma. O operador revisa e publica.

```
ideia -> brief.md (pesquisa) -> book.json (texto en/pt/es + pedidos de ilustracao)
      -> Picsart (API com chave, ou CLI gen-ai no PC do operador)
      -> tools/pipeline.py build -> production/final/<idioma>/ + RELATORIO.md + pacote .zip
```

## Uma fonte so: `books/<id>/book.json`
- Todo texto visivel e um dicionario `{"en": ..., "pt": ..., "es": ...}`; o `check` acusa idioma faltando.
- As ilustracoes nao tem texto, entao a mesma arte serve para todos os idiomas. O texto entra pelo script
  (fonte Andika, OFL, com acentos).
- Tipos de pagina: os do `tools/build_interior.py` (`title`, `owner`, `cast`, `story`, `scene`, `questions`,
  `certificate_art`, `text`, `end`, `draw`...). `images` define recortes de uma ilustracao (`from` + `crop`).
- `cover.title_in_art`: idiomas cuja arte ja traz o titulo (so o B0001 em ingles). Nos outros, o script escreve
  o titulo; `cover.title_band` cobre o titulo antigo com o degrade do ceu.
- Exemplo completo: `books/B0001-arca-de-noe/book.json`. Esqueleto: `templates/book/book.json`.

## Ilustracoes (Picsart)
Fases: 1) arte da frente da capa, que vira a referencia dos personagens; 2) paginas e verso, cada uma com a frente
como `imageUrls`; 3) ampliacao da capa com `topaz-upscale-image` (a capa precisa de 300 DPI; o miolo e line art
ampliada 3x e binarizada localmente, sem custo).

| Caminho | Como | Quando |
|---|---|---|
| API REST | `pipeline.py generate` com `PICSART_API_KEY`; `POST https://api.picsart.com/workflows/v1/models/execute`, `Authorization: Bearer` | Chave guardada como segredo do ambiente e `api.picsart.com` liberado na rede do ambiente |
| CLI no PC do operador | `pipeline.py manifest` -> operador roda `picsart/gerar.ps1` -> devolve `saida/resultados.json` -> `pipeline.py import` | Sem chave ou sem acesso de rede |

As duas usam os creditos da mesma conta Picsart. As URLs de resultado ficam em `gcdn.picsart.com` (liberado aqui).
Fonte: picsart.com/api-platform/docs (autenticacao, gpt-image-2, topaz-upscale-image), lida em 2026-12-13.

## Plataformas (`config/platforms.json`)
| | KDP | IngramSpark | Lulu |
|---|---|---|---|
| Miolo | 8,5x11, sem sangria, min. 24 p | igual (min. a conferir) | min. 32 p: o pipeline completa com paginas "Desenhe" |
| Lombada | p x 0,002252 pol | ESTIMATIVA igual ao KDP; conferir no template da conta | p/444 + 0,06 pol |
| Texto na lombada | a partir de 79 p | a partir de 48 p | acima de 80 p |
| Capa | RGB, sangria 0,125 | CMYK, sangria 0,125, codigo de barras 1,75x1 | RGB, sangria 0,125 |
| ISBN | gratis do KDP | proprio | gratis da Lulu |

O paperback do KDP nao e vendido na Amazon.com.br: a edicao pt vai para amazon.com/.es; no Brasil, ebook ou Lulu.

## Saida
`production/final/<lang>/`: `B000X_interior_<lang>.pdf` (e `_32p` para Lulu), `B000X_cover_<lang>_<plataforma>.pdf`,
previas `.preview.png` (linhas vermelhas = corte e lombada), `cadastro.md` (titulo, descricao, 7 palavras-chave,
categorias, marketplaces). `RELATORIO.md` lista pendencias; pendencia em negrito impede chamar de pronto.

Teste sem rede: `python3 tools/test_pipeline.py`.
