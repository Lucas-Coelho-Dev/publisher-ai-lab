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

| Ferramenta | Uso previsto | Recursos confirmados pelo operador | Exporta? | Custo/plano | Confirmado em | Licenca de uso comercial das imagens |
|---|---|---|---|---|---|---|
| Book Bolt | Pesquisa de nicho e concorrentes | (a confirmar) | (a confirmar) | (a confirmar) | | n/a |
| Color Koala | Paginas de colorir | (a confirmar) | (a confirmar) | (a confirmar) | | (a confirmar nos termos) |
| Picsart Flow | Ilustracoes e capas | (a confirmar) | (a confirmar) | (a confirmar) | | (a confirmar nos termos) |
| Amazon (pesquisa manual) | Paginas publicas de produtos e buscas | Navegacao manual, sem login | Nao | Gratis | | n/a |

Para incluir uma nova ferramenta, registrar em `decisions/project-decisions.md`: motivo, qualidade esperada,
custo, disponibilidade e termos de uso comercial.

## O que sempre perguntar ao operador antes do primeiro uso de uma ferramenta
1. Quais campos ou telas a ferramenta mostra (para nao pedir dado que ela nao oferece)?
2. Ela exporta CSV ou so tela?
3. Os termos permitem uso comercial das imagens geradas e em livros impressos?
4. Ha limite de geracoes ou custo por uso?
