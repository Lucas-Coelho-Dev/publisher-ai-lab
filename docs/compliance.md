# Qualidade, direitos e conformidade

Este documento resume os controles. Os criterios formais ficam em `docs/stage-gates.md`.

| Controle | Onde e verificado | Responsavel |
|---|---|---|
| Originalidade de texto, titulo e personagens | P1, P6 | story-architect, editorial-biblical-reviewer |
| Direitos autorais e marcas (capas, metadados) | R2, P4, P7 | competitor-intelligence, visual-production-director, localization-kdp-specialist |
| Licenca de traducoes biblicas | P1, P6, P8 | editorial-biblical-reviewer (`config/bible-policy.json`) |
| Adequacao a idade | P1, P6, P3/P4 | editorial-biblical-reviewer, visual-production-director |
| Fidelidade biblica configuravel | P6, P8 | editorial-biblical-reviewer |
| Coerencia narrativa | P6 | editorial-biblical-reviewer |
| Repeticao de paginas | P6 (texto/cenas), P3/P4 (imagens) | editorial-biblical-reviewer, visual-production-director |
| Qualidade de imagens | P3/P4, P4 (`image-qa.csv`, `cover-qa.md`) | visual-production-director |
| Dimensoes, sangria e margens | P5/P6 (`print-specs.md`) | localization-kdp-specialist |
| Integridade de PDFs | P5/P6 (`preflight.md`) | localization-kdp-specialist + operador |
| Requisitos de publicacao KDP | P7, P5/P6 | localization-kdp-specialist |
| Declaracao de conteudo de IA | Todas as etapas (`ai-content-log.csv`), P5/P6, P7 | todos os agentes; coordenador consolida |

## Conteudo gerado por IA
Fonte: https://kdp.amazon.com/en_US/help/topic/G200672390 (conferida em 2026-12-11).
- Texto, imagens ou traducoes **criados** por ferramenta de IA = gerados por IA, mesmo se editados depois: declarar.
- Conteudo criado pelo autor e apenas revisado, corrigido ou refinado com IA = assistido: nao precisa declarar.
- Regra do projeto: tudo o que um agente escreve e todo resultado de ferramenta de imagem e **gerado por IA**.
- O `ai-content-log.csv` registra: data, etapa, tipo (texto/imagem/traducao), ferramenta, arquivo, se houve edicao humana.

## Direitos de imagens geradas
Os termos de cada ferramenta definem se o uso comercial e permitido. Registrar em `docs/external-tools.md`
antes do primeiro uso. Sem confirmacao, a imagem nao entra no pacote final.

## Seguranca da conta
- Nenhum login automatizado, nenhum armazenamento de senha, cookie, token ou codigo 2FA.
- Arquivos `.env`, `credentials*`, `cookies*` estao no `.gitignore` e nao devem ser criados.
- Publicacao, mudancas de preco e de metadados sao feitas pelo operador no painel do KDP.

## Limitacoes conhecidas
- Nao temos verificacao automatica de plagio. A checagem de originalidade e por busca e revisao; para titulos
  e nomes de personagens, o operador deve pesquisar na Amazon e em registros de marca quando houver duvida.
- O sistema nao valida PDFs automaticamente nesta versao: o preflight e um checklist com conferencia do operador
  e da previa do KDP.
- Este projeto nao fornece aconselhamento juridico.
