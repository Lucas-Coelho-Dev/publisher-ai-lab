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
| Picsart Flow | Folhas-modelo, ilustrações, arte de capa | Fluxos com nós de imagem e folhas de personagem como referência; vários modelos (ex.: FLUX.2, Ideogram Character) | Tutoriais e blog da Picsart (2026) | Plano do operador a confirmar no teste T-01 |
| Canva | Texto e montagem da capa; alternativa manual de diagramação | Exporta PDF; gerador de página para colorir a partir de foto | canva.com (2026) | Sangria e marcas de corte a conferir na exportação |
| Book Bolt | Pesquisa de nichos e concorrentes (opcional) | Segundo análises de terceiros: pesquisa de produtos/palavras-chave e editor de interiores | Reviews (não oficial) | Opcional; não usado no B0001 |
| Color Koala | colorkoala.ai | Manual pelo operador | Verificada em 2026-12-11 (site e FAQ): modos Standard/Publishing/Storybook, upload de imagem de referência, uso comercial, verificador de capa KDP. Limite de páginas e nomes exatos das opções não documentados | Principal para as 14 ilustrações do B0001 |
| Calculadora de capa do KDP | Medidas e modelo da capa | Oficial e gratuita | kdp.amazon.com | Usar em toda capa |
| Scripts do projeto | Atividades, prompts, PDF | `tools/make_activities.py`, `tools/build_prompts.py`, `tools/build_interior.py` | Este repositório | Em uso |
| Amazon (busca manual) | Concorrentes, títulos, preços | Navegação sem login | — | A leitura automática é bloqueada pela Amazon |

Para incluir uma nova ferramenta, registrar em `decisions/project-decisions.md`: motivo, qualidade esperada,
custo, disponibilidade e termos de uso comercial.

## O que sempre perguntar ao operador antes do primeiro uso de uma ferramenta
1. Quais campos ou telas a ferramenta mostra (para nao pedir dado que ela nao oferece)?
2. Ela exporta CSV ou so tela?
3. Os termos permitem uso comercial das imagens geradas e em livros impressos?
4. Ha limite de geracoes ou custo por uso?
