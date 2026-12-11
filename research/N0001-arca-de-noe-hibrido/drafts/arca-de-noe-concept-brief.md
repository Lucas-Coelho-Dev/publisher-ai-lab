# Conceito — B0001-arca-de-noe — A Arca de Noé

> Etapa B1 · Agente: story-architect · Pesquisa: N0001-arca-de-noe-piloto (piloto, sem pesquisa de mercado) · Status: RASCUNHO PARA AVALIAÇÃO
> Texto gerado por IA (Claude). Registrar no `ai-content-log.csv` quando o livro for aberto.

## 1. Promessa do livro
Uma aventura para colorir, ler e brincar em que a criança acompanha Noé, sua família e a pombinha Lia, e descobre que quem confia em Deus e cuida do que Ele criou nunca fica sozinho, nem na maior tempestade.

## 2. Público e formato
- Faixa etária: 6 a 8 anos (leitura com ajuda até leitura independente).
- Formato: híbrido, história ilustrada para colorir com atividades (`story-activity`).
- Páginas previstas: 40 (KDP exige número par; mínimo de 24 para paperback).
- Tamanho sugerido: 8,5 x 11 pol (21,6 x 27,9 cm), padrão de livros de colorir. A confirmar na pesquisa de concorrentes.
- Interior: preto e branco (custo de impressão menor, coerente com colorir). Capa colorida.
- Material recomendado para pintar: lápis de cor e giz de cera. Canetinhas podem atravessar o papel; ver decisão D5.

## 3. Valores e mensagem
| Valor | Onde aparece |
|---|---|
| Fé e confiança em Deus | Cenas 2, 4, 7, 9, 10 e atividade final |
| Obediência | Cenas 2, 3 e 4 |
| Esperança | Cenas 9, 10 e 11 |
| Cuidado com os animais | Cenas 5, 6 e 8 |
| Gratidão e promessa | Cena 12 e atividade final |

## 4. Base bíblica
- Nível de fidelidade: **adaptada** (`config/bible-policy.json`): simplifica e acrescenta diálogos e detalhes que não contradizem o texto.
- Passagens: Gênesis 6:5 a 9:17. Apoio: Hebreus 11:7 (Noé agiu por fé).
- Citações: paráfrase própria, sem citação literal de tradução com direitos.
- Representação: **Deus nunca aparece como pessoa**. A presença de Deus é mostrada por luz entre nuvens e pelo texto ("Deus falou com Noé").
- Temas delicados, tratados com cuidado para 6 a 8 anos:
  - O motivo do dilúvio é dito com honestidade e sem medo: "as pessoas tinham se afastado de Deus e escolhiam fazer o mal".
  - Nenhuma imagem de pessoas ou animais na água, nem destruição. O foco é a arca segura.
  - O altar de Gênesis 8:20 vira um momento de agradecimento, sem mostrar sacrifício de animais.

### Acréscimos ficcionais (a validar na revisão B3)
| Acréscimo | Por quê |
|---|---|
| A pomba tem nome (Lia), personalidade e acompanha a história desde a construção | Dá à criança um ponto de vista e um fio condutor. A pomba existe no texto (Gn 8:8-12) |
| Cenas da família alimentando e cuidando dos animais | O texto manda levar alimento (Gn 6:21). O cotidiano na arca é ficcional |
| Diálogos curtos da família | Linguagem infantil. Nenhum diálogo é atribuído a Deus além da paráfrase do texto |

## 5. Personagens
| Personagem | Papel | Ficha |
|---|---|---|
| Lia, a pombinha | Fio condutor e "amiga do leitor". Na cena 11 traz a folha de oliveira | `characters/lia.md` |
| Noé | Protagonista, homem justo que confia e obedece | `characters/noe.md` |
| Família de Noé (esposa, Sem, Cam, Jafé e as três noras) | Trabalho em equipe, cuidado com os animais | `characters/familia.md` |
| Animais (pares) | Expressivos, mostram que cada criatura importa | regras em `characters/familia.md`, seção Animais |

## 6. Plano de páginas (40 páginas)
Estrutura de cada cena: **página da esquerda** com o texto (60 a 110 palavras), uma pergunta e uma mini-atividade; **página da direita** com a ilustração grande para colorir.

| Pág. | Tipo | Resumo | Personagens | Referência |
|---|---|---|---|---|
| 1 | Abertura | Página de título (para colorir, só a arca e Lia) | Lia | |
| 2 | Abertura | "Este livro pertence a..." + créditos | | |
| 3 | Colorir | Conheça os personagens: todos lado a lado, de corpo inteiro (referência de consistência) | Todos | |
| 4 | Apoio | Nota aos pais + como usar o livro | | |
| 5-6 | Cena 1 | **Noé andava com Deus.** O mundo se afastou de Deus; Noé ora ao amanhecer diante de sua casa. Ilustração: Noé de joelhos num campo, casa simples ao fundo, Lia no telhado | Noé, Lia | Gn 6:5-9 |
| 7-8 | Cena 2 | **Deus fala com Noé.** Instruções da arca. Ilustração: Noé olhando para o alto, luz entre nuvens, um pergaminho com o desenho da arca | Noé | Gn 6:13-21 |
| 9-10 | Cena 3 | **Mãos à obra!** A família constrói a estrutura. Ilustração: esqueleto de madeira da arca, filhos com ferramentas, Lia numa viga | Família, Lia | Gn 6:22 |
| 11-12 | Cena 4 | **Confiar sem ver a chuva.** A arca pronta sob céu limpo. Ilustração em ângulo baixo: arca enorme, Noé pequeno ao lado, mostrando a escala | Noé, esposa | Gn 6:22; Hb 11:7 |
| 13-14 | Cena 5 | **Dois a dois!** Os animais grandes chegam. Ilustração: fila diagonal com elefantes, girafas, leões e camelos subindo a rampa | Sem, animais | Gn 7:8-9 |
| 15-16 | Cena 6 | **Pequenos e voadores.** Coelhos, tartarugas, ovelhas e aves; Lia chega com seu par. Ilustração em close na rampa, vista lateral | Jafé, Lia, animais | Gn 7:14-16 |
| 17-18 | Cena 7 | **A porta se fecha.** Deus fecha a porta e a chuva começa. Ilustração do interior: família reunida em volta de uma lamparina, porta fechada, gotas grandes vistas pela janela | Família | Gn 7:10-16 |
| 19-20 | Cena 8 | **Cuidando de todos.** Rotina na arca. Ilustração em corte, como casa de bonecas: três andares com família dando feno, água e carinho aos animais | Família, animais | Gn 6:21 (acréscimo) |
| 21-22 | Cena 9 | **A arca flutua.** Quarenta dias de chuva, a arca segura. Ilustração panorâmica: arca sobre ondas grandes e estilizadas, sem pessoas na água | (só a arca) | Gn 7:17-24 |
| 23-24 | Cena 10 | **Deus se lembrou de Noé.** O vento sopra e a arca para num monte. Ilustração: arca no topo das montanhas, nuvens se abrindo, sol | Lia na janela | Gn 8:1-5 |
| 25-26 | Cena 11 | **A folha de oliveira.** O corvo, depois Lia, que volta com a folha. Ilustração em close: Lia voando até as mãos de Noé na janela, folha no bico | Noé, Lia | Gn 8:6-12 |
| 27-28 | Cena 12 | **A promessa do arco-íris.** Todos saem, agradecem e Deus promete. Ilustração: animais descendo, família de mãos dadas, arco-íris com faixas largas | Todos | Gn 8:15-9:17 |
| 29 | Atividade | Labirinto: ajude Lia a levar a folha até a arca | Lia | |
| 30 | Atividade | Ligue os pares de animais (8 animais embaralhados) | Animais | |
| 31 | Atividade | Coloque a história em ordem: 6 quadrinhos para numerar | Todos | |
| 32 | Atividade | Caça-palavras: ARCA, NOÉ, POMBA, CHUVA, PROMESSA, ARCO-ÍRIS, OLIVEIRA, FÉ (refeito por idioma) | | |
| 33 | Atividade | Quantos animais? Contar e escrever o número | Animais | |
| 34 | Atividade | Encontre 6 diferenças entre duas cenas da arca (ver decisão D4) | Noé, Lia | |
| 35 | Atividade | Desenhe seu animal favorito dentro da arca (moldura vazia) | | |
| 36 | Reflexão | Vamos conversar? 6 perguntas de compreensão e reflexão | | |
| 37 | Atividade final | **Meu arco-íris de promessas**: em cada faixa, a criança escreve ou desenha algo pelo qual agradece ou em que confia em Deus, e depois colore | Lia | Gn 9:13 |
| 38 | Encerramento | Certificado "Amigo da Arca" para colorir e assinar | Lia | |
| 39 | Apoio | Respostas das atividades | | |
| 40 | Encerramento | Página final (Lia acenando) | Lia | |

### Mini-atividades das cenas (páginas da esquerda)
Cena 1: circule o que Noé faz ao acordar · Cena 2: ligue os pontos que formam a arca · Cena 3: qual ferramenta é diferente? · Cena 4: conte as janelas · Cena 5: qual animal está sem par? · Cena 6: encontre Lia escondida · Cena 7: trace as gotas de chuva · Cena 8: o que cada animal come? (ligar) · Cena 9: desenhe as nuvens · Cena 10: complete o caminho até o monte · Cena 11: o que Lia trouxe? (circule) · Cena 12: escreva uma palavra de agradecimento

### Perguntas (exemplos, uma por cena e seis na página 36)
- Compreensão: "Quem pediu para Noé construir a arca?" · "Por que Lia trouxe uma folha?" · "O que o arco-íris lembra?"
- Reflexão: "Quando é difícil obedecer, o que te ajuda?" · "Como você pode cuidar de um animal ou da natureza esta semana?" · "Em que momento você precisou confiar em alguém?"

## 7. Diferencial (hipóteses, ainda sem pesquisa)
| Possível lacuna (HIPÓTESE, sem evidência) | Como este livro responde |
|---|---|
| Livros de colorir bíblicos com desenhos repetidos ou genéricos | 12 composições diferentes (panorâmica, close, interior, corte, ângulo baixo) |
| Livros de colorir sem história, ou histórias sem atividade | Formato híbrido: história, colorir e atividades no mesmo livro |
| Personagens que mudam de uma página para outra | Fichas fixas e página "Conheça os personagens" como referência |
| Ilustrações finas demais para 6 a 8 anos | Linhas grossas, áreas grandes e fechadas |

Essas lacunas precisam ser confirmadas na pesquisa de concorrentes (R2).

## 8. Título provisório e originalidade
Opções: "A Arca de Noé e a Pombinha Lia" · "A Arca da Promessa" · "Noé, Lia e a Grande Arca".
Subtítulo: "História bíblica para colorir com atividades — 6 a 8 anos".
Checagem de títulos iguais na Amazon: **não feita** (pendência do operador antes de B1 ser aprovado).

## 9. Decisões para o operador
| ID | Pergunta | Proposta |
|---|---|---|
| D1 | Deus representado como pessoa? | Não. Só luz entre nuvens e texto |
| D2 | Como tratar o motivo do dilúvio? | Com honestidade e de forma breve, sem imagens de destruição |
| D3 | Altar e sacrifício (Gn 8:20) | Momento de agradecimento, sem mostrar sacrifício |
| D4 | Jogo de diferenças | Exige editar uma imagem para criar a segunda versão; geradores de IA não fazem isso de forma confiável. Manter só se houver ferramenta de edição; senão, trocar por "encontre os objetos escondidos" |
| D5 | Ilustrações de colorir com verso impresso | O layout em pares (texto à esquerda, desenho à direita) faz o verso de cada desenho ter texto. Aceitável para lápis; para canetinha, recomendar no texto da capa ou do anúncio |
| D6 | Nome da pombinha | "Lia": curto e pronunciável em en, es, de, fr e it |
| D7 | Idioma da primeira edição | Escrever em pt; edição de lançamento a decidir pela pesquisa |

## 10. Riscos
- Hipótese comercial não validada (pesquisa dispensada).
- Consistência de oito personagens humanos é difícil em IA. Mitigação: as noras só aparecem nas cenas 3, 7, 8 e 12 e na página 3, e cada personagem tem um marcador visual único.
- Caça-palavras e mini-atividades precisam ser refeitos em cada idioma.
