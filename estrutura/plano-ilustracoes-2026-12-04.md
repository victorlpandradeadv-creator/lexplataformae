# Plano das ilustrações e dos esquemas

Plano de 04/12/2026, escrito pelo Claude por ordem do autor, que pediu um planejamento que levasse em conta o padrão atual e as opções disponíveis, considerasse os esquemas feitos em código e as gravuras geradas por IA e preservasse o bom gosto do site. Substitui os lotes 3, 4 e 5 e a seção 8 do `estrutura/roteiro-ilustracoes-2026-11-17.md`, cujas fases 1 e 2 e cujo lote 2 já estão no ar. A sessão de trabalho lê o `CLAUDE.md` antes deste arquivo, e as regras dele valem aqui. Nada deste arquivo vai ao site. O texto alternativo, a legenda e o trecho de cada peça nascem na encomenda, em `estrutura/ilustracoes.md` e em `estrutura/esquemas.md`, e passam pelo script das citações.

## 1. Onde o site está

### 1.1 O que já está no ar

- **Gravuras.** São 47, todas na linha única decidida em 17/11/2026. A capa da Informação tem a armadura suspensa e as sete portas. O Caminho tem as onze aberturas de parte e três peças no meio do texto. O Vocabulário tem as nove ideias. Plataformas tem a peça do índice e as quatro famílias. Seus direitos tem as onze peças de `direitos/<letra>/`.
- **Linguagem geométrica da propriedade intelectual.** As 19 peças de `site/linguagem-pi/` e as três `pi-skin-*`, no capítulo da Doutrina e na página da Ciência que ensina as convenções. É a única exceção à gravura e fica onde está.
- **Esquemas.** São 19, feitos pelo gerador. Sete falam com o leigo (I1 a I7, em A compra, no problema do item alterado, em A mudança, em A resposta, no direito k, em Como reclamar e no aviso). Oito são da Doutrina (D1 a D8, nas Situações, nos Parâmetros, no aviso, nos capítulos do ilícito, da prova e dos remédios, na ficha do feixe e no vocabulário). Quatro são da Ciência (C1 a C4).

### 1.2 O que ainda não tem nada

- Os 26 problemas, salvo o do item alterado, que tem o I2.
- As sete histórias de `siga/`.
- Doze dos quinze capítulos da Doutrina. Só o ilícito, a prova e os remédios têm esquema.
- Além do consumo, Saída responsável, os casos comentados e as epígrafes.

### 1.3 O padrão, lido lado a lado

Para este plano, as peças dos três lotes de produção foram postas lado a lado. São as de 12/11/2026, que o autor gerou no ChatGPT, as de 17/11/2026, que o Claude gerou no Canva, e a de 03/12/2026, de novo no ChatGPT, com o pedido de leitura obrigatória. As três saem da mesma mão. O traço é fino a nanquim, a hachura é discreta, o papel é quente e sem textura, o azul Klein fica chapado no objeto em jogo e o tracejado cinza mostra a estrutura que ninguém vê. As do Canva saíram com a hachura um pouco mais leve, sem destoar. As duas rotas servem, desde que cada remessa saia inteira de uma só.

Uma coisa apareceu sem ter sido decidida. A mulher de cabelo cacheado preso e mochila está em porta-acesso, direito-g, familia-produtividade-gig-economy e porta-confiei, e o pedido de 03/12/2026 já a tratou como a figura que aparece em várias portas. O roteiro de 17/11/2026 dizia que o site não tem personagem fixo. A escolha fica no item 1 da seção 7.

## 2. O critério

O site tem dois tipos de imagem, e cada um faz um trabalho só.

- **A gravura mostra uma situação.** Serve à página em que o leitor chega com alguma coisa vivida, e por isso mora na Informação.
- **O esquema mostra uma estrutura.** Serve ao texto que traz requisitos, passos, camadas, saídas ou comparações que o leitor teria de guardar de cabeça, e por isso mora sobretudo na Doutrina.

Fora disso, a página fica só com o texto. As regras abaixo valem para as duas trilhas e completam o critério de aceite do 1.4 do roteiro de 17/11/2026, que continua valendo.

1. Cada página tem no máximo uma gravura de abertura. O Caminho guarda as peças que já tem no meio do texto.
2. Cada página da Informação tem no máximo um esquema, e cada capítulo da Doutrina, dois.
3. Uma cena aparece uma vez no site. Peça nova não repete composição de porta, direito, família, ideia ou parte do Caminho.
4. Nenhuma cena depende de luz e sombra para ser lida. A versão escura inverte os tons, e o que era noite, lâmpada acesa ou luz se apagando vira outra coisa. O pedido de 03/12/2026 já precisou guardar o tom do cabelo pelo mesmo motivo.
5. Gravura não entra na Doutrina nem na Ciência. O jurista lê esquemas e a linguagem geométrica da propriedade intelectual.
6. Gravura não entra em caso comentado. O caso trata de empresa e produto reais, e um desenho sugeriria fatos e aparências que o texto não afirma. A imagem de um caso é a fonte.
7. O esquema só diz o que o texto da página diz. Cada caixa tem página da tese ou, no acréscimo posterior, fonte datada, e o título é uma frase que o leitor leva.
8. Reusar antes de criar. A mesma estrutura em duas páginas é o mesmo esquema.
9. Tema delicado pede sobriedade. A página fica sem gravura quando qualquer cena arrisca expor alguém ou pôr a culpa em quem lê.
10. Toda gravura passa, além do critério de 17/11/2026, por três conferências. Se lê a 350 px de largura, que é o tamanho dela no celular. Se lê na versão escura. Não repete composição que já está no ar.

## 3. Esquemas feitos em código

Os moldes que o gerador já tem bastam, e nenhum molde novo entra neste plano. Cada esquema novo entra em `estrutura/esquemas.md` no formato de sempre, e as âncoras passam pelo script.

### 3.1 Novos

| Esquema | Página e lugar | Molde | Modo | O que mostra | Base |
|---|---|---|---|---|---|
| d9-cinco-requisitos | `doutrina/ilicito/`, depois de Em que consiste o teste de cinco requisitos? | fluxo | doutrina | Os cinco requisitos cumulativos, da teleologia inscrita e da reprodução como padrão em diante, no mesmo portão do D1. A saída do sim leva às três portas do D4, e a do não ao negócio agressivo, que a seção separa da finalidade exploratória | p. 448-449, 452, 454-456, 734 |
| d10-quatro-passos-da-equivalencia | `doutrina/equivalencia/`, depois de Como o teste se aplica? | etapas | doutrina | O gatilho e os quatro passos, núcleo funcional, alteração e impacto, relevância da perda, justificativa e recomposição | p. 471, 478, 638, 649-655, 729 |
| d11-tres-camadas-da-lei | `doutrina/lei-da-plataforma/`, depois de Onde está a regra que efetivamente vale? | camadas | doutrina | O texto normativo interno, a arquitetura e o enforcement, as três camadas que se pressupõem | p. 364-365, 370-372 |
| d13-minimo-auditavel | `doutrina/auditabilidade/`, depois de O que precisa ser auditável? | etapas | doutrina | Quando nasce o dever, que é a afetação relevante da fruição, o que o registro mínimo traz e para quem ele precisa bastar | p. 473, 475-476, 642-643, 727-728 |
| i8-fora-do-cdc | `alem-do-consumo/`, depois de A lei do consumidor pode valer mesmo assim? | portas | todos | Três entradas e para onde cada uma leva. Quem compra para uso próprio, quem fica exposto às práticas da empresa e depende dela de verdade, e quem não é nenhum dos dois. A lei protege nos três casos | p. 434 e 780 e os artigos do Código Civil da página, acréscimo de 15/11/2026 |
| i9-duas-reguas | `saida-responsavel/`, depois de E se não havia plano com prazo? | comparacao | todos | O prazo do plano vendido mede o aviso e a devolução, e o tempo de vida do serviço mede a transição. As duas réguas valem juntas, e na Doutrina ganham o nome e os dispositivos | p. 51, 350, 560-561, 709, 796 e os dispositivos da página, acréscimo de 24/11/2026 |
| i10-quem-age-por-todos | `problemas/muita-gente/`, depois de Quem pode levar adiante o problema de todos? | constelacao | todos | Quem a lei deixa agir em nome de todos, o Ministério Público, a Defensoria, os entes públicos e os órgãos de defesa do consumidor, e as associações | art. 82 do CDC, art. 5º da Lei nº 7.347/1985 e p. 776, acréscimo de 29/11/2026 |

O d9 mostra só os cinco requisitos, na ordem e com as palavras da seção. Não relaciona ilícito de arquitetura e teleologia abusiva, porque essa leitura ainda espera o autor. O i8 não usa o nome OIFG na Informação, e o i9 não usa o nome autometria, pelas decisões de 15/11 e de 24/11/2026.

### 3.2 Reusos

| Esquema | Onde já está | Onde entra | Por quê |
|---|---|---|---|
| D1, o portão | Situações e aviso | `doutrina/objeto/`, depois de Como se demonstra que há um OIC? | A seção expõe os mesmos quatro elementos cumulativos e os limites |
| C2, as três camadas | `metodo/`, só na Ciência | `doutrina/como-ler/`, depois de Que peso tem cada tipo de informação?, no modo doutrina | A seção gradua o peso da informação pelas mesmas três camadas do 2.4 |
| I4, quem guarda a prova | `caminho/a-resposta/` | `problemas/prova/` | A página do problema faz a mesma pergunta |

O reuso já tem precedente no aviso, que chama o D1 e o I7 pelo gerador. Para as páginas que vêm dos arquivos de conteúdo, o caminho limpo é o campo pagina de `estrutura/esquemas.md` aceitar mais de uma página, cada uma com a sua posição, o seu modo e, se preciso, título próprio. O título do D1 fala das onze situações, e na página do objeto talvez peça outro.

### 3.3 Opcionais, depois dos novos

- **d12-tres-formas-de-punir.** Em `doutrina/lei-da-plataforma/`, depois de De que modos a plataforma pune?, em colunas, com o enforcement ex ante, o ex post e o por visibilidade e reputação (p. 372-373). Seria o segundo esquema do capítulo, e fica para depois do d11, que é o mais forte.
- **d14-exame-das-familias.** Em `plataformas/`, depois de Em que sequência se examina cada família?, em etapas, com os quatro passos que cada família percorre (p. 756). O parágrafo já é curto, e o ganho está só em mostrar que as quatro páginas das famílias seguem o mesmo molde.
- **d15-frequencia-da-conferencia.** Em `casos/grindr-idade/`, depois de A conferência única basta?, em comparação, com a conferência uma vez por conta, a reconferência periódica, o cruzamento com as fotos do perfil e a conferência a cada acesso onde a Lei nº 15.211/2025 a exige, tudo pelas fontes do caso, lidas em 02/12/2026. Depende do autor, porque põe uma empresa real ao lado das alternativas.

### 3.4 Considerados e deixados de fora

- A relação entre o marco setorial e o CDC, na ordem constitucional. O texto é argumento, e caixas com setas diriam mais do que ele diz.
- Os três modelos de negócio, no objeto. São três nomes numa frase, e o esquema não acrescentaria nada.
- Os bens protegidos. A seção mostra que os nomes variam, e um desenho fixaria o que o texto deixa aberto.
- A vulnerabilidade, a informação e a técnica. São capítulos de argumento, sem lista a desenhar.
- O arco do medo à fermata, nas epígrafes. Repetiria a lista das canções que a página já traz.
- A linha do tempo dos casos comentados. Envelhece, multiplica as datas a conferir e repete as fontes.
- Os quatro passos de Como a perda acontece, na capa, que continuam em texto, e miniaturas no índice dos problemas, que desmanchariam a hierarquia de tipos de 03/12/2026.

## 4. Gravuras geradas por IA

### 4.1 As rotas de produção

- **ChatGPT, pelo autor.** O Claude escreve o pedido completo no molde de `estrutura/pedidos-ilustracoes/porta-confiei.md`, e o autor gera e manda os arquivos na conversa. Foi a rota de 12/11 e de 03/12/2026, e a peça de 03/12 saiu tão perto do acervo quanto as de 12/11.
- **Canva, pelo Claude.** O Claude gera no Canva a partir do campo producao e das referências, como em 17/11/2026, e o autor baixa os arquivos e os manda na conversa. Poupa o tempo do autor na geração.
- **Versão escura.** Sai do `ferramentas/negativo.py`, com o filtro do negativo parcial do fim de `site/extra.css`, como nas 47 peças no ar. A versão escura desenhada fica como exceção, para quando a leitura depender de tom, como o cabelo em porta-confiei. Com a regra 4, a exceção deve ser rara.
- **Formato.** As aberturas de problema e de história em 16 x 9, 1600 por 900, na largura da coluna de texto, como as partes do Caminho, em WebP abaixo de 250 KB.

### 4.2 O pedido padrão

Todo pedido segue a estrutura do de 03/12/2026, em sete blocos.

1. O site e a página, em duas frases, com o título da página.
2. A leitura obrigatória de dez imagens no ar, pelo endereço direto `https://lexplataformae.com.br/assets/ilustracoes/<id>.webp`. Seis são fixas, porta-acesso, porta-mudou, porta-confiei, familia-administracao-de-confianca, parte-o-desenho e direito-g. Quatro são da família da peça. Quando a armadura aparece, o autor anexa a folha canônica de `estrutura/referencias-visuais/armadura.webp`, que não está no site.
3. A prova de leitura antes de gerar, com uma linha por imagem e um parágrafo sobre o padrão comum.
4. A cena, com quem está onde, o gesto, o objeto azul e a estrutura em tracejado.
5. O bloco de estilo, igual em todos os pedidos. Papel #faf6ef, tinta #211c17, azul #002fa7 só no objeto em jogo, tracejado #615953 só na estrutura escondida, rostos sem olhos, nariz ou boca, telas só com ícones e linhas e nenhuma letra, número, logotipo, marca ou interface real.
6. O que evitar, peça a peça.
7. O formato e o tamanho.

Cada pedido fica em `estrutura/pedidos-ilustracoes/<id>.md`, como registro da procedência. Uma remessa inteira usa as mesmas dez referências, para a mão não variar dentro dela.

### 4.3 Problemas, vinte e cinco peças

Na ordem das portas da capa. Cada peça diz se a cena vem do roteiro de 17/11/2026 sem mudança, se foi ajustada ou se é nova. As páginas entre parênteses são as que a página do problema já ancora, e a encomenda escolhe o trecho entre elas.

**Perdi o acesso**

1. **problema-conta-bloqueada.** *Ajustada.* Uma pessoa sentada na beira da cama, com o celular nas mãos. Na tela, um cadeado grande sobre a grade do inventário. Na estante acima da cama, as armaduras que ela comprou viraram contornos tracejados, lugares vazios na mesma ordem em que estavam. Azul na pequena armadura que ainda aparece na tela, atrás do cadeado. Saem a madrugada e as sombras que se apagam, pela regra 4. (p. 373, 375, 746, 749)
2. **problema-presente-retirado.** *De 17/11.* Uma pessoa entrega um presente embrulhado a outra, e uma mão grande de fora do quadro puxa a fita de volta, já desfazendo o laço. Azul na armadura que aparece pela abertura do embrulho. (p. 610-611, 615-616)
3. **problema-jogo-encerrado.** *Ajustada.* Um funcionário passa a corrente no portão de um parque de diversões, com os brinquedos cobertos por lonas amarradas. Do lado de fora, uma pessoa segura nos braços a armadura que só servia lá dentro. Azul na armadura. Sai o entardecer com as luzes se apagando, pela regra 4. (p. 409, 709, 796)

**O que comprei mudou**

4. **problema-item-alterado.** *Nova.* Uma sala comum, com a armadura num pedestal junto à parede. Por uma portinhola embutida na parede, desenhada em tracejado, entra uma mão de fora que lixa os detalhes da armadura, e o pó azul cai no chão. A dona olha o celular, que mostra só o ícone de atualização. Azul na armadura e no pó. A tela dividida de 17/11 repetia a armadura cheia e oca de parte-a-mudanca, de direito-f e da ideia da equivalência, e a página já tem o I2. A gravura mostra o que o esquema não mostra, a mão da empresa dentro da coisa comprada. (p. 637, 650, 729-730)
5. **problema-servico-piorou.** *De 17/11.* Um restaurante em dois quadros, com a mesma pessoa, a mesma mesa e a mesma conta dobrada sobre a mesa. Antes o prato vinha cheio, e agora é quase só a louça. Azul na comida que restou. (p. 479-480, 655, 756)
6. **problema-so-licenca.** *De 17/11.* Uma pessoa de armadura vestida, de pé numa vitrine, e uma mão de fora prende nela uma etiqueta de papel por um barbante. Azul na armadura. A etiqueta fica sem texto. (p. 401, 565, 574, 743)
7. **problema-exclusivo-voltou.** *De 17/11.* Uma única armadura sob uma redoma, levada com cuidado por quem a comprou. Ao lado, a mesma vitrine depois, com cópias da armadura empilhadas numa cesta de promoção. Azul nas armaduras. (p. 209, 213-214, 452-453)
8. **problema-moeda.** *De 17/11.* Uma pessoa com uma pilha de moedas diante de um balcão que sobe devagar por um macaco hidráulico em tracejado, e a armadura no alto fica cada vez mais longe. Azul nas moedas e na armadura. (p. 176, 179, 397-398)
9. **problema-promessa.** *De 17/11.* Uma caixa de entrega aberta sobre a mesa de casa. Na tampa, o desenho da armadura grandiosa, e dentro, uma armadura menor e mais simples, com a pessoa segurando a tampa numa mão e a peça na outra. Azul nas duas. Não repete a rua e o outdoor de direito-d. (p. 724-725, 744-745)
10. **problema-programa-no-aparelho.** *De 17/11.* Um computador de mesa aberto, com um pequeno vigia de capacete instalado no fundo, entre as peças. A pessoa olha pela tampa, surpresa. Azul no vigia, que é vigia e não invasor, sem nada que sugira vírus ou ataque. (p. 521-522, 526)

**Fui empurrado a pagar**

11. **problema-sorteio.** *De 17/11.* Uma parede de caixas fechadas e iguais diante de uma pessoa com uma moeda na mão. Uma caixa aberta no chão mostra pouco, e por trás da parede, em tracejado, engrenagens decidem qual caixa guarda a armadura. Azul só na armadura escondida, vista pelo tracejado. Não repete a máquina de garra de direito-h. (p. 449, 494-495)
12. **problema-pressa.** *De 17/11.* Uma pessoa corre para uma porta de enrolar que desce, sob um grande relógio de parede, com a armadura na vitrine atrás da porta. Azul na armadura. Não repete a esteira de porta-empurrado. (p. 209, 318, 670-671)
13. **problema-regras-escondidas.** *De 17/11.* Um corte de terreno em camadas de papel, como num livro de geologia. Na superfície, uma pessoa caminha tranquila, e lá embaixo fica uma única folha azul, a cláusula que pesou, com uma pá encostada lá em cima. Azul na folha enterrada. (p. 601, 722-723)
14. **problema-crianca.** *Ajustada.* Uma sala de casa, com uma criança sentada no tapete diante do tablet. Da bolsa de um adulto, pendurada na cadeira, sai uma fila de moedas que desce até o tablet, e o adulto está por perto, na rotina da casa. Azul nas moedas. Nenhuma marca no tablet. Em 17/11 as moedas subiam do tablet à bolsa, o que se lê como ganho, e a cena não pode sugerir descuido de quem cuida. (p. 494, 544-545, 671)

**Quero sair e levar o que é meu**

15. **problema-sair.** *Nova.* A porta de uma casa vista de lado, com a soleira bem marcada. Uma pessoa sai carregando uma caixa de troféus, medalhas e fotos. Do lado de dentro as peças são azuis e cheias de detalhe, e as que já passaram da soleira viraram contornos tracejados, sem desenho. Lá dentro, numa mesa, os amigos acenam. Azul nas peças que ainda estão dentro. A casa com tudo pregado no chão, de 17/11, repetia porta-sair. (p. 358-359, 466)
16. **problema-historia-perdida.** *De 17/11.* Uma pessoa folheia um álbum de fotos. As primeiras páginas estão cheias, e do meio em diante ficam em branco, com as marcas de onde as fotos estavam. Azul nas fotos que restam. (p. 534, 537, 540-541, 543)

**A plataforma decide sobre mim sem explicar**

17. **problema-rede-social.** *De 17/11.* Numa praça, uma pessoa fala de cima de um caixote, com o público em volta. Atrás do público, uma parede de vidro fosco desce devagar, e os do fundo já não a veem. Azul no megafone. (p. 729, 762-764)
18. **problema-assistente.** *De 17/11.* Uma pessoa conversa com um balão de fala grande, que responde com uma ponte. A pessoa começa a atravessar, e a ponte acaba no meio, sobre um rio. Azul no balão, como na família da funcionalidade cognitiva. (p. 487, 758-759)
19. **problema-trabalho-por-app.** *Nova.* Um entregador mais velho, com a bicicleta parada e a caixa nas costas, espera na calçada. Entre ele e o destino, uma fita métrica estendida no chão, e uma mão de fora estica a ponta, de modo que as marcas se afastam e a mesma rua passa a contar menos. Azul na caixa de entrega. O tabuleiro de 17/11 repetia a mão que desenha a rota em familia-produtividade-gig-economy. (p. 765-768)
20. **problema-vendo-na-plataforma.** *Nova.* Uma vendedora arruma a banca dentro de um pavilhão coberto. A banca está sobre um tapete que é do pavilhão, e uma mão de fora segura a ponta do tapete, sem puxar. Os fregueses passam pelo corredor. Azul nos produtos da banca. O biombo de 17/11 repetia a rua apagada de siga-loja. (p. 763, 778-780)

**Confiei no que a plataforma me mostrou**

21. **problema-perfil-falso.** *Nova.* Uma porta vista em corte. Do lado de dentro, uma pessoa olha pelo olho mágico. Do lado de fora, preso ao olho mágico por um suporte em tracejado que sobe para fora do quadro, está o cartão de perfil com a foto, as estrelas e o selo, e atrás dele, no corredor, quem chegou é outra pessoa. Azul no selo, como em porta-confiei, que já mostra o encontro no café. (p. 611-612, 763-764, 781)
22. **problema-loja-virtual.** *Nova.* Uma prateleira de loja. Uma mão de fora cola estrelas e selos em alguns produtos, que ficam à frente, e fios tracejados ligam parte desses selos a moedas atrás da prateleira. Uma pessoa com a cesta escolhe pelos selos. Azul nos selos e nas estrelas. A prateleira com holofote de 17/11 repetia as lentes da vitrine de familia-infraestrutura-e-intermediacao. (p. 761-762, 764)

**Provar e reclamar**

23. **problema-prova.** *De 17/11.* Um quebra-cabeça montado pela metade sobre a mesa. A pessoa segura as peças que tem, e as que faltam estão num cofre do outro lado, visível em tracejado. Azul nas peças do cofre. Não repete direito-i. A página recebe também o I4, pelo 3.2. (p. 659, 735-736)
24. **problema-reclamacao-some.** *De 17/11.* Um balcão de atendimento acolhedor, com almofadas, flores e um atendente de postura gentil. A pessoa entrega um papel, que atrás do atendente cai num triturador ligado a uma esteira que volta para a fila. Azul no papel da reclamação. (p. 780-782)
25. **problema-muita-gente.** *Ajustada.* Uma praça com muitas pessoas, cada uma com o celular, e em todas as telas o mesmo cadeado. As pessoas começam a se aproximar umas das outras e formam um grupo só. Azul no pequeno objeto que aparece atrás do cadeado, o mesmo em todas as telas. Em 17/11 o azul ficava no cadeado, que não é o que se perdeu. (p. 774-776)

### 4.4 Histórias, sete peças

Logo depois do título de `siga/<slug>/`. Cada peça mostra a história em primeira pessoa do mapa, e a da skin continua usando as peças do Caminho.

1. **siga-comunidade.** *De 17/11.* Um salão de festas cheio, com quem organizou tudo no centro. A estrutura do salão está presa por cabos a uma mão de fora, que começa a recolhê-los, e as paredes já se inclinam. Azul nas bandeirinhas que a pessoa pendurou. (p. 22, 135, 762-763)
2. **siga-pedido.** *Ajustada.* Um balcão de retirada. O atendente aponta para um vendedor ao longe, que aponta de volta, e a pessoa fica no meio, com a caixa pequena e o item errado, segurando a foto do pedido. Azul no item esperado, na foto. A caixa fica pequena para não repetir a entrega de problema-promessa. (p. 761-764)
3. **siga-assistente.** *De 17/11.* Numa trilha de montanha, a pessoa segue um balão de fala que vai à frente como guia. O balão some numa curva, e a pessoa fica sozinha na beira. Azul no balão. Não repete a ponte de problema-assistente. (p. 757-760)
4. **siga-corrida.** *Ajustada.* Um motorista parado numa avenida, com o celular no painel mostrando um mapa sem nenhum alfinete, enquanto os celulares dos carros em volta mostram alfinetes. Azul no celular dele. Saem a noite e os pontos de luz, pela regra 4. (p. 765-768)
5. **siga-loja.** *De 17/11.* Uma rua comercial vista de cima, com a loja da pessoa aberta, e uma mão de fora apaga com uma borracha a rua de acesso, como num mapa. Azul na fachada da loja. (p. 766, 769, 771-772)
6. **siga-reclamacao.** *De 17/11.* A pessoa sai satisfeita de uma sala de atendimento confortável, com um protocolo na mão. Pela porta entreaberta, atrás dela, a caixa do pedido com o item quebrado continua sobre a mesa, intocada. Azul no item quebrado. Não repete o triturador de problema-reclamacao-some. (p. 756, 780-782)
7. **siga-selo.** *Nova.* Na entrada de um salão, a mesa da conferência está vazia, com a câmera e a lupa em tracejado, como em porta-confiei. Mais adiante, dentro do salão, o cartão de perfil com o selo passa de uma mão para outra por cima de uma mesa. Azul no selo. Mostra a conferência feita uma vez, que a história e o caso comentado descrevem e que a porta não mostra. A encomenda confere a cena contra o texto de `siga/selo/`. (p. 611-612, 763-764, 781 e o caso de 02/12/2026)

### 4.5 Para refazer

- **parte-a-lei.** A cena do 3.1 do roteiro de 17/11/2026, com a pessoa diante de uma atendente num balcão público, o celular com a armadura e o livro grosso aberto, ligado à armadura por linhas tracejadas.
- **ideia-lex-plataformae.** A cena do 3.2 do mesmo roteiro, com a praça cercada e a mão de fora que apaga e reescreve o quadro de regras enquanto as pessoas continuam lá dentro.
- **parte-o-desejo, candidata.** Os bustos de perfil lembram estatuária e destoam do resto. Se o autor quiser, entra refeita com pessoas comuns num saguão, com a armadura no centro dos olhares.

### 4.6 Fica sem gravura

- **problema-servico-adulto.** O tema envolve criança diante de serviço adulto, e qualquer cena arrisca expor a criança ou culpar quem cuida dela. A página fica com o texto e com os canais de Como reclamar.
- **alem-do-consumo.** A vendedora com um segundo livro, de 17/11, não se lê sem legenda, a vendedora já está em problema-vendo-na-plataforma e o i8 faz o trabalho.
- **saida-responsavel.** O fechamento já está em problema-jogo-encerrado, e o i9 mostra as duas réguas.
- **como-reclamar.** O I6 já mostra os canais, e porta-comum já mostra a mesa com o envelope. A rua de quatro portas de 17/11 repetiria os dois.
- **aviso.** Já tem o I7 e o D1, e a multidão fica em problema-muita-gente.
- **casos/ e cada caso comentado.** Pela regra 6.
- **Os índices** (`problemas/`, `siga/`, `casos/`, `direitos/`, `conceitos/`), os capítulos da Doutrina e as páginas da Ciência.

## 5. Integração

- **Plano.** As peças de cada remessa entram em `estrutura/ilustracoes.md` com os campos de sempre e o estado encomendada, e a página mostra o lugar só na Ciência, como ilustração prevista, até o arquivo chegar. Os esquemas entram em `estrutura/esquemas.md`.
- **Gerador.** `pagina()` passa a pôr `figura("problema-<slug>")` e `figura("siga-<slug>")` logo depois do título, como já faz com `figura("direito-<letra>")`. As peças de refazer trocam só o arquivo e os campos do plano, e o id continua o mesmo.
- **Texto.** As peças dos problemas e das histórias são figuras de conteúdo, com texto alternativo e legenda, ao contrário das portas, que são decorativas. A legenda segue a decisão de 12/11/2026, sem aviso de IA na Informação e na Doutrina e com o aviso em cada legenda na Ciência.
- **Inglês.** Texto alternativo, legenda e texto dos esquemas entram na memória de tradução pelo fluxo de `ferramentas/en/`, e nenhum segmento fica em português no site inglês.
- **Conferências.** A cada remessa, `gerar_site.py`, `checar_site.py`, `revisar_fontes.py` e `conferir_citacoes.py` com a lista completa do `CLAUDE.md`. Nas páginas tocadas, `medir_leitura.py` e `medir_regua.py` a 1.280, 1.000 e 390 px, nos dois temas, e `medir_linhas.py` nas que ganharem esquema. Cada peça passa pelo critério de 17/11/2026 e pela regra 10 antes de entrar.
- **Publicação.** Cada remessa vai ao `main` no mesmo passo em que é conferida.

## 6. Ordem dos lotes

1. **Lote A, esquemas.** Os sete novos do 3.1 e os três reusos do 3.2, com a extensão do campo pagina. Só código e texto, feito pelo Claude, sem esperar ninguém. Vem primeiro porque a Doutrina tem a maior falta e porque não depende da geração de imagens.
2. **Lote B, problemas.** As vinte e cinco peças em quatro remessas, pela ordem das portas. B1 com Perdi o acesso e Quero sair (cinco peças). B2 com O que comprei mudou (sete). B3 com Fui empurrado a pagar e Confiei no que a plataforma me mostrou (seis). B4 com A plataforma decide e Provar e reclamar (sete). Vem antes das histórias porque Aconteceu comigo é a entrada da Informação.
3. **Lote C, histórias.** As sete peças do 4.4.
4. **Lote D, refazer.** parte-a-lei, ideia-lex-plataformae e, se o autor quiser, parte-o-desejo.
5. **Lote E, opcional.** Os esquemas do 3.3, os cartões de compartilhamento com a gravura da página e as peças tocáveis da fase 5 de 17/11/2026, só com decisão do autor.

No fim, o site passa de 47 para 79 gravuras, além das duas refeitas e da candidata, e de 19 para 26 esquemas, com três reusos e três opcionais.

## 7. Pontos que dependem do autor

1. **A figura recorrente.** Recomendação. Ela fica nas portas e nos direitos, onde é o leitor comum que bate em cada porta, e as peças dos problemas e das histórias variam idade, corpo e trabalho, porque cada cena tem dono próprio, como o entregador, a vendedora, quem cuida da criança e o motorista.
2. **A rota de geração de cada remessa.** ChatGPT pelo autor ou Canva pelo Claude, uma rota por remessa.
3. **A versão escura.** Recomendação. O negativo calculado com o filtro do negativo parcial vale como padrão, e a versão desenhada fica para a exceção. Isso fecha o item 3 da seção 8 de 17/11/2026.
4. **parte-o-desejo.** Entra no lote D ou fica como está.
5. **problema-servico-adulto sem gravura.** Pela regra 9.
6. **d15 e os cartões com gravura.** Os dois do lote E que mexem com empresa real e com a cara do site nas redes.

## 8. Andamento

- **04/12/2026, decisões do autor.** O autor mandou seguir as recomendações deste plano. A figura recorrente fica nas portas e nos direitos, e as peças dos problemas e das histórias têm gente própria. A versão escura das peças novas sai do negativo calculado com o filtro do negativo parcial, e a desenhada fica para a exceção. O problema servico-adulto fica sem gravura. A geração fica com o autor, no ChatGPT, e ele devolve as imagens na conversa. Continuam com ele a candidata parte-o-desejo, que tem pedido próprio marcado como opcional, o d15 e os cartões com gravura.
- **04/12/2026, pedidos.** Os pedidos das remessas B1, B2, B3, B4, C e D estão em `estrutura/pedidos-ilustracoes/remessa-*.md`, uma conversa por remessa, com a abertura de leitura obrigatória, o bloco de estilo e uma mensagem por imagem. As cenas seguem o 4.3, o 4.4 e o 4.5, com a regra 4 e a figura recorrente fora da série.
- **04/12/2026, lote A no ar.** Entraram os sete esquemas novos e os três reusos. O i8 e o i9 aparecem só na Informação (modo informacao, classe `em-modo modo-0`), porque a Doutrina e a Ciência têm seções próprias nas duas páginas. O d9 usa o portão do D1, com a unidade requisitos para o leitor de tela, e o último campo ocupa a linha inteira quando o número de campos é ímpar. O i9 usa a comparação sem realce, porque as duas réguas não são antes e depois. O campo `reusos` de `estrutura/esquemas.md` põe o mesmo esquema em outra página, com posição e modo próprios. As notas dos esquemas que não vêm da tese levam a marca de acréscimo só com a data (campo `acrescimo`).
- **07/12/2026, remessas geradas.** As remessas B1 a B4, C e D foram geradas pelo Claude no ChatGPT do autor, pelo Chrome dele, com 35 peças aceitas, contando parte-o-desejo como candidata. O registro de cada uma, com a conversa, os ajustes e a geração aceita, está no fim do arquivo da remessa. O download, a conversão e a integração vieram no mesmo dia, no item seguinte.
- **07/12/2026, lotes B, C e D no ar.** Por ordem do autor, as 25 gravuras dos problemas e as sete das histórias entraram logo depois do título de cada página, na largura da coluna de texto, e parte-a-lei e ideia-lex-plataformae foram trocadas pelas novas. O site passou de 47 para 79 gravuras. As imagens vieram do ChatGPT do autor num ZIP só, baixado na pasta Downloads dele, e viraram WebP de 1600 por 900 abaixo de 245 KB, com a versão escura do negativo calculado. Cada peça tem a entrada completa em `estrutura/ilustracoes.md`, com o trecho tirado da própria página. A candidata parte-o-desejo ficou fora do site, em `estrutura/rascunhos/gravuras-2026-12-07/`, à espera do autor, e o problema servico-adulto segue sem gravura, pela regra 9. Os pontos fracos apontados na geração continuam valendo. A ponte de problema-assistente não sai do balão, as marcas antigas da fita de problema-trabalho-por-app ficam sutis em miniatura, a mulher de problema-jogo-encerrado encosta na borda esquerda e as paredes de siga-comunidade não se inclinam. A mulher de siga-pedido tem coque cacheado e brinco como a figura das portas, mas de óculos, mais velha e de outro corpo.
