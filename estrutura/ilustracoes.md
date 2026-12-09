# Ilustrações conceituais

Plano das peças ilustrativas que o site vai receber quando a estrutura estiver pronta. Orientação do autor de 27/10/2026. As peças serão produzidas com IA e entram nos lugares previstos aqui. Plano do Claude, à espera da revisão do autor. Em 27/10/2026, a direção de arte passou para a paleta aprovada, e duas peças foram refeitas. A da compra deixou de dizer que nada sai da loja, e a da teleologia abusiva deixou de sugerir intenção.

Em 12/11/2026, por ordem do autor de consolidar a estrutura antes da produção, cada peça passou a separar três informações. A ideia descreve o que a figura representa e é o único texto que aparece no lugar previsto, no modo Ciência. A legenda e o texto alternativo acompanham a figura pronta. O campo producao guarda as instruções para quem gera a imagem e nunca vai ao site. Na mesma data entraram as revisões de composição discutidas com o autor, todas conferidas contra o trecho que cada peça ilustra.

Em 17/11/2026, por decisão do autor, a linha de 16/11/2026 saiu do ar. Os pictogramas planos, as vinhetas das portas e dos direitos e as 32 composições SVG não comunicavam a situação da página. As 28 gravuras de 12/11/2026 voltaram, com as versões escuras de 15/11/2026 e o filtro do negativo parcial. A armadura suspensa da capa, de 16/11/2026, ficou. A linha única do site passa a ser a gravura editorial de 12/11/2026, salvo a linguagem geométrica da propriedade intelectual, que é código ensinado e fica só na Doutrina e na Ciência. O roteiro está em `estrutura/roteiro-ilustracoes-2026-11-17.md`.

Em 07/12/2026 entraram as 25 gravuras dos problemas e as sete das histórias, e parte-a-lei e ideia-lex-plataformae foram refeitas, pelo plano de 04/12/2026 (`estrutura/plano-ilustracoes-2026-12-04.md`). As peças novas ficam no fim desta lista, na ordem das portas da capa e depois as histórias. O problema servico-adulto fica sem gravura, pela regra 9 do plano.

Cada peça tem um endereço fixo no site. Enquanto o arquivo não existe, o lugar aparece só no degrau Despir, como contorno tracejado com a etiqueta "ilustração prevista". Quando o arquivo chega em `site/ilustracoes/`, o gerador põe a figura no lugar, com o texto alternativo e a legenda daqui, sem mexer em mais nada.

Como toda frase explicativa do site, cada peça se ancora num trecho da tese, conferido por script junto com os demais (`python3 ferramentas/conferir_citacoes.py estrutura/ilustracoes.md`). A ilustração mostra a ideia do trecho. Não acrescenta afirmação nova.

# Direção de arte

Direção editorial revista em 10/11/2026. A família de imagens revela a estrutura que sustenta o objeto e acompanha o papel claro, os títulos serifados e a rubrica já adotados no site.

- Cada peça é uma metáfora visual da ideia, com poucos elementos e muito espaço vazio. As aberturas do caminho são cenas editoriais. Os conceitos mostram relações e mecanismos, sem repetir a cena narrativa.
- Traço de ilustração editorial, com linha fina e volumes chapados, sem fotorrealismo, sem brilho de videogame e sem estética de anúncio.
- Paleta do próprio site, refeita em 27/10/2026 sobre as cores aprovadas pelo autor. Fundo no papel quente do modo Informação (#faf6ef) e traço em tinta escura (#211c17). O azul Klein da tese (#002fa7), sempre chapado, marca só o que foi comprado ou prometido, como a armadura, o item ou o terreno. A estrutura escondida, como fios, engrenagens e linhas de projeto, vem em traço tracejado cinza (#615953), do jeito que a estrutura aparece no modo Ciência. Nenhuma cor de área entra nas ilustrações, porque as áreas são estrutura do modo Ciência.
- Nenhum texto dentro da imagem. Nada de palavras, números, logotipos, marcas, interfaces reais ou símbolos de empresas.
- Nenhum personagem, skin, mapa, item ou elemento visual de jogo real. A skin é sempre uma roupa ou armadura inventada, sem semelhança com personagens existentes. Nenhuma pessoa real.
- Pessoas aparecem como silhuetas ou figuras sem rosto definido, de idades e corpos variados.
- O site segue o aparelho e tem modo escuro desde 10/11/2026. Traço escuro sobre fundo transparente some no tema escuro, e por isso cada peça leva o papel quente do site como fundo próprio. A versão escura é opcional. Quando `<id>-escuro.webp` existe, o gerador a mostra no tema escuro e a clara no tema claro, inclusive quando o leitor troca o tema pelo botão.
- Perspectiva controlada, contornos precisos, hachuras discretas e poucas massas de cor. A aparência do objeto ocupa o primeiro plano e seus suportes ficam legíveis no segundo. Nenhuma textura atrás do texto da página.
- A rubrica vermelha (#b3161c) pertence à interface. O azul Klein permanece reservado ao objeto comprado ou prometido nas ilustrações. A unidade vem do desenho e da composição, sem alterar as cores científicas por área.
- A estrutura escondida das peças, inclusive as linhas de projeto da planta da loja, vem sempre em tracejado cinza. Nenhuma peça usa laranja.
- A armadura é uma só em todas as peças em que aparece (inicio, parte-a-compra, imagem-catraca, imagem-estoque-fluxo, parte-o-desejo, parte-a-mudanca, ideia-oic e ideia-equivalencia-de-valor-funcional). Antes delas sai a folha canônica, que fica em `estrutura/referencias-visuais/armadura.webp` e não vai ao site. A folha fixa silhueta, proporções, componentes e material, com frente, costas, perfil, vista parcial e luz variada, e os estados inteira, fosca, oca e peça isolada. A armadura é inventada, chapada no azul Klein, e continua reconhecível mesmo quando perde o que a torna valiosa.
- Até 07/12/2026, parte-a-lei e ideia-oic formavam um díptico, porque ilustravam o mesmo trecho da p. 24-25, no mesmo terreno. A nova parte-a-lei mostra o balcão de atendimento, e ideia-oic fica sozinha com o terreno.
- A cena do curso que corta metade das aulas e continua cobrando o mesmo preço fica como candidata à página da equivalência de valor funcional, onde o texto usa essa imagem. Ela só entra no plano quando o texto da página estiver consolidado.
- Ísis e Rá recebem composição mais solene, com maior espaço e escala, mantendo o mesmo traço. As HQs das epígrafes formam uma coleção artística separada.

# Especificação técnica

- Arquivo em `site/ilustracoes/<id>.webp`, com o id desta lista. A versão para modo escuro, se houver, fica em `site/ilustracoes/<id>-escuro.webp`.
- Peça de abertura de página na proporção 16 x 9, com 1600 por 900 pixels. Peça dentro do texto na proporção 4 x 3, com 1200 por 900 pixels. Até 250 KB por arquivo.
- O texto alternativo e a legenda saem daqui e passam pela leitura do autor.
- A procedência fica registrada no campo `procedencia` de cada peça quando ela for inserida, com a ferramenta, a data e o pedido usado. É a auditabilidade do próprio site.
- Legenda de transparência proposta para todas as peças, decisão do autor. "Ilustração conceitual feita com IA."
- Estados possíveis. prevista, encomendada, pronta e publicada.

# Peças

Prioridade A são as aberturas da página inicial, das onze partes do caminho e das nove ideias. Prioridade B são as peças dentro do texto e as de Plataformas. A primeira sequência de produção reúne inicio, parte-a-compra, parte-a-mudanca, parte-o-desenho e parte-o-nome. As peças continuam previstas até que os arquivos sejam efetivamente produzidos e conferidos.

## inicio

### pagina

Página inicial, logo depois do título e dos atalhos, antes da narrativa da compra.

### formato

16 x 9

### prioridade

A

### ideia

Uma figura com uma armadura inventada e brilhante está de pé sobre um pedaço de chão que flutua, sustentado por cabos que sobem para fora do quadro. Parece terreno dela, mas é um chão emprestado.

> A travessia realizada neste trabalho começou pela constatação de que existe um tipo de consumo em que o sujeito imagina estar em terreno próprio, mas só se move dentro de um chão concedido, revogável e reconfigurável. (p. 791)

### alt

Uma armadura azul de pé sobre uma plataforma estreita, suspensa no ar por dois cabos presos acima dela.

### legenda

Parece terreno seu, mas é chão emprestado.

### producao

Cena serena, sem ameaça nem queda. Os cabos sobem tensos e nenhuma mão os segura. Primeira aparição da armadura canônica.

### procedencia

Gerada com o ChatGPT na entrega de 16/11/2026, Família 3, com versão escura desenhada e fundo transparente. Substituiu a versão de 12/11/2026 e ficou no ar por decisão do autor de 17/11/2026, como única peça mantida dessa entrega.

### estado

publicada

## parte-a-compra

### pagina

Percurso, parte 1, A compra, na abertura.

### formato

16 x 9

### prioridade

A

### ideia

Alguém recebe uma caixa de presente com uma peça de armadura dentro. A peça chega às mãos de quem comprou, mas a fita da caixa é um cordão comprido que volta para a loja e não se solta.

> Campeões, skins, emotes e moeda do jogo integram o catálogo de bens que só se tornam fruíveis como licença de acesso associada à conta, e não como coisas transportáveis para fora dela (p. 408)

### alt

Mãos recebem uma caixa de presente cuja fita é um cordão comprido que volta para dentro de uma loja.

### legenda

Chegou até você, mas continua preso à loja.

### producao

A peça que sai da caixa é o elmo da armadura canônica. O cordão não pode parecer corrente nem algema. Nada escrito na caixa.

### procedencia

Gerada com o gerador de imagens do ChatGPT, da OpenAI, em 12/11/2026, a partir do campo producao desta peça e da folha canônica da armadura. Conferida pelo Claude contra a ideia da peça.

### estado

publicada

## imagem-catraca

### pagina

Percurso, parte 1, A compra, depois do bloco Uma imagem da catraca.

### formato

4 x 3

### prioridade

B

### ideia

Uma catraca na entrada de um jardim. Do lado de dentro, a figura de armadura brilhante. A catraca não fica na saída, fica no caminho de quem quer continuar lá dentro. A figura existe e é de quem a comprou, e a catraca só controla as condições de uso.

> como forma de mercadoria cuja fruição é subordinada a catracas contratuais e tecnológicas (p. 186)

### alt

Catraca na entrada de um jardim, com uma figura de armadura brilhante do lado de dentro.

### legenda

O que você comprou existe, mas só se usa do lado de dentro.

### producao

O jardim é aberto e continua além do quadro. A grade não pode lembrar prisão, e a figura fica à vontade.

### procedencia

Gerada com o gerador de imagens do ChatGPT, da OpenAI, em 12/11/2026, a partir do campo producao desta peça e da folha canônica da armadura. Conferida pelo Claude contra a ideia da peça.

### estado

publicada

## imagem-estoque-fluxo

### pagina

Percurso, parte 1, A compra, depois do bloco Uma imagem da gaveta e do cano.

### formato

4 x 3

### prioridade

B

### ideia

À esquerda, uma gaveta com moedas paradas. À direita, um cano transparente com água correndo e uma peça de armadura levada pela corrente. Se a torneira fecha, a peça para, inteira, e perde o brilho.

> O valor de uso do feixe, nessa condição, não é estoque, é fluxo. (p. 409)

### alt

Gaveta com moedas paradas ao lado de um cano transparente em que uma peça de armadura é levada pela água.

### legenda

O valor da skin não fica guardado, ele corre.

### producao

No trecho seco do cano, a peça fica inteira, só sem brilho. Ela não quebra nem some.

### procedencia

Gerada com o gerador de imagens do ChatGPT, da OpenAI, em 12/11/2026, a partir do campo producao desta peça e da folha canônica da armadura. Conferida pelo Claude contra a ideia da peça.

### estado

publicada

## parte-o-desejo

### pagina

Percurso, parte 2, O desejo, na abertura.

### formato

16 x 9

### prioridade

A

### ideia

Uma figura de armadura no centro de uma roda de silhuetas. O brilho da armadura não vem dela, vem dos olhares das pessoas em volta, que se cruzam e acendem a peça. Onde nenhum olhar alcança, a armadura fica fosca.

> o espetáculo não é conjunto de imagens, mas relação social entre pessoas mediada por imagens (p. 282)

### alt

Figura de armadura no centro de uma roda de silhuetas cujos olhares acendem o brilho da peça.

### legenda

O valor se acende no olhar dos outros.

### producao

As silhuetas não formam plateia hostil nem torcida de jogo real. As linhas dos olhares vão em tracejado. Em 07/12/2026 saiu uma candidata refeita, pelo pedido da remessa D, imagem 3 de 3, com gente comum num saguão e a armadura no centro dos olhares. Ela fica em `estrutura/rascunhos/gravuras-2026-12-07/parte-o-desejo.webp`, fora do site, até a decisão do autor.

### procedencia

Gerada com o gerador de imagens do ChatGPT, da OpenAI, em 12/11/2026, a partir do campo producao desta peça e da folha canônica da armadura. Conferida pelo Claude contra a ideia da peça.

### estado

publicada

## parte-o-dono

### pagina

Percurso, parte 3, O dono, na abertura.

### formato

16 x 9

### prioridade

A

### ideia

Um castelo feito de blocos de servidores sobre nuvens. Lá embaixo, pessoas jogam, e cada gesto delas sobe como um tijolo que aumenta o castelo. No alto, uma única janela acesa guarda o painel de onde se decide quanto tudo vale.

> Daí a força da imagem feudal: consumidores e usuários tornam-se “servos da nuvem” não porque deixam de consumir, mas porque sua participação passa a reproduzir o próprio capital que os governa. (p. 146)

### alt

Castelo de servidores sobre nuvens que cresce com tijolos levados pelas pessoas que jogam lá embaixo.

### legenda

Cada vez que você participa, o castelo cresce.

### producao

As pessoas jogam à vontade. Nada de correntes ou de esforço de carregar blocos, que dariam leitura de trabalho forçado.

### procedencia

Gerada com o gerador de imagens do ChatGPT, da OpenAI, em 12/11/2026, a partir do campo producao desta peça e da folha canônica da armadura. Conferida pelo Claude contra a ideia da peça.

### estado

publicada

## imagem-torneira

### pagina

Percurso, parte 3, O dono, depois do bloco Uma imagem da torneira.

### formato

4 x 3

### prioridade

B

### ideia

Uma torneira pingando. Cada gota carrega um objeto mínimo, uma moeda, um relógio pequeno, um coração pequeno, e o balde embaixo já está quase cheio.

> O motor de muitos ecossistemas digitais não é apenas a cobrança ostensiva, mas a drenagem por microeventos, microdecisões e microperdas, distribuídas em escala e diluídas a ponto de se tornarem quase invisíveis, embora cumulativamente relevantes. (p. 26)

### alt

Torneira pingando gotas que carregam moedas, relógios e corações pequenos num balde quase cheio.

### legenda

Gota a gota, a conta chega.

### procedencia

Gerada com o gerador de imagens do ChatGPT, da OpenAI, em 12/11/2026, a partir do campo producao desta peça e da folha canônica da armadura. Conferida pelo Claude contra a ideia da peça.

### estado

publicada

## parte-as-regras

### pagina

Percurso, parte 4, As regras, na abertura.

### formato

16 x 9

### prioridade

A

### ideia

Um labirinto visto de cima cujas paredes são páginas de um contrato em pé e telas acesas. Na única saída, uma mão segura um carimbo. O texto vira parede, e a parede vira punição.

> A regra interna só ganha densidade normativa quando se converte em condições de possibilidade por arquitetura e em consequências por enforcement. (p. 365)

### alt

Labirinto visto de cima com paredes feitas de páginas de contrato e de telas, e uma mão com um carimbo na saída.

### legenda

O texto vira parede, e a parede vira punição.

### producao

Nenhum texto legível nas páginas nem nas telas. O carimbo representa o enforcement do trecho da p. 365.

### procedencia

Gerada com o gerador de imagens do ChatGPT, da OpenAI, em 12/11/2026, a partir do campo producao desta peça e da folha canônica da armadura. Conferida pelo Claude contra a ideia da peça.

### estado

publicada

## parte-o-normal

### pagina

Percurso, parte 5, O normal, na abertura.

### formato

16 x 9

### prioridade

A

### ideia

Nuvens penduradas por fios num andaime, como cenário de teatro, e chuva caindo sobre pessoas de guarda-chuva que olham para baixo e não veem os fios.

> Ela fabrica fatos do consumo como quem fabrica clima em sequência previsível, com justificativa superficial e aparência de estrita normalidade. (p. 32)

### alt

Nuvens presas por fios a um andaime fazem chover sobre pessoas de guarda-chuva que não olham para cima.

### legenda

Ninguém reclama da chuva, e ela foi fabricada.

### producao

Os fios e o andaime ficam nítidos para quem olha a imagem. As pessoas da cena olham para baixo.

### procedencia

Gerada com o gerador de imagens do ChatGPT, da OpenAI, em 12/11/2026, a partir do campo producao desta peça e da folha canônica da armadura. Conferida pelo Claude contra a ideia da peça.

### estado

publicada

## parte-a-mudanca

### pagina

Percurso, parte 6, A mudança, na abertura.

### formato

16 x 9

### prioridade

A

### ideia

A mesma armadura duas vezes, lado a lado. A da esquerda está inteira. A da direita tem o mesmo contorno, mas por dentro está oca, só a linha do desenho.

> Um objeto pode continuar existindo e, ainda assim, já não ser, em sentido jurídico relevante, aquilo que foi adquirido. (p. 795)

### alt

Duas armaduras iguais lado a lado, a primeira inteira e a segunda só com o contorno, oca por dentro.

### legenda

Continua na conta, mas já não é a mesma.

### producao

A perda é por dentro. A armadura oca não fica quebrada nem enferrujada, e o contorno é idêntico ao da inteira.

### procedencia

Gerada com o gerador de imagens do ChatGPT, da OpenAI, em 12/11/2026, a partir do campo producao desta peça e da folha canônica da armadura. Conferida pelo Claude contra a ideia da peça.

### estado

publicada

## parte-o-desenho

### pagina

Percurso, parte 7, O desenho, na abertura.

### formato

16 x 9

### prioridade

A

### ideia

A planta baixa de uma loja em que todos os corredores, por caminhos diferentes, acabam no mesmo caixa. As linhas escondidas do projeto, com os pontos de atrito e a saída oculta atrás das prateleiras, aparecem em tracejado.

> Ela tende a emergir como programa de funcionamento (p. 670)

### alt

Planta baixa de uma loja em que todos os corredores levam ao mesmo caixa, com linhas de projeto em destaque.

### legenda

Cada peça parece banal, mas juntas formam um programa.

### producao

As linhas escondidas vão em tracejado cinza, pela regra geral da direção de arte. Planta genérica, sem loja real.

### procedencia

Gerada com o gerador de imagens do ChatGPT, da OpenAI, em 12/11/2026, a partir do campo producao desta peça e da folha canônica da armadura. Conferida pelo Claude contra a ideia da peça.

### estado

publicada

## parte-a-lei

### pagina

Percurso, parte 8, A lei, na abertura.

### formato

16 x 9

### prioridade

A

### ideia

Num balcão de atendimento de um órgão público, um homem mostra a uma atendente a armadura na tela do celular. Sobre o balcão, um livro grosso aberto, de onde saem linhas tracejadas que chegam à armadura, como se o livro já tivesse um lugar para ela.

> O CDC já oferece linguagem suficiente para enfrentar esse problema, desde que se aceite que, no consumo digital contínuo, governar o ambiente é governar a própria fruição. (p. 550)

### alt

Um homem mostra a armadura no celular a uma atendente, e um livro aberto no balcão se liga à armadura por linhas finas.

### legenda

A lei já tinha lugar para o que você comprou.

### producao

Pedido da remessa D, imagem 1 de 3, guardado na íntegra em `estrutura/pedidos-ilustracoes/remessa-d.md`, com a abertura de leitura obrigatória das dez gravuras, a folha da armadura e o bloco de estilo da série. O azul fica no que o pedido indica. Só a armadura na tela. O tracejado também. As linhas que saem do livro e chegam à armadura. Refeita pelo 3.1 do roteiro de 17/11/2026 e pelo 4.5 do plano de 04/12/2026, porque a peça de 12/11/2026 só se entendia junto com ideia-oic, e o leitor da parte 8 não viu ideia-oic. O díptico com ideia-oic acabou aqui.

### procedencia

Gerada pelo Claude com o gerador de imagens do ChatGPT, da OpenAI, na conta do autor e pelo Chrome dele, em 07/12/2026, a partir do pedido da remessa D. Aceita a primeira geração. Conferida pelo Claude contra o critério de aceite. O PNG de 1672 por 941 foi reduzido a 1600 por 900, em WebP de 240 KB, e a versão escura, de 223 KB, saiu do negativo calculado, com o filtro do negativo parcial na exibição. Publicada em 07/12/2026, por ordem do autor. A versão de 12/11/2026, com a construção azul sobre a fundação, fica no histórico do repositório.

### estado

publicada

## parte-a-resposta

### pagina

Percurso, parte 9, A resposta, na abertura.

### formato

16 x 9

### prioridade

A

### ideia

Uma mão devolve a peça que faltava num mosaico, enquanto uma pilha arrumada de moedas fica ao lado, ao alcance.

> Em hipóteses de lesão arquitetural, a resposta jurídica deve privilegiar recomposição funcional e correção procedimental, em vez de recorrer automaticamente à monetização. (p. 751)

### alt

Mão encaixa a peça que faltava num mosaico, com uma pilha de moedas ao lado.

### legenda

Antes do dinheiro, devolver o que foi tirado.

### producao

As moedas ficam arrumadas e disponíveis, nunca jogadas ou empoeiradas. O trecho da p. 751 afasta a monetização automática, não a indenização.

### procedencia

Gerada com o gerador de imagens do ChatGPT, da OpenAI, em 12/11/2026, a partir do campo producao desta peça e da folha canônica da armadura. Conferida pelo Claude contra a ideia da peça.

### estado

publicada

## parte-alem-do-jogo

### pagina

Percurso, parte 10, Além do jogo, na abertura.

### formato

16 x 9

### prioridade

A

### ideia

Um controle de videogame, um balão de conversa, um carrinho de compras, uma bolsa de entrega e um rosto sorridente de interface, todos presos por fios que descem para a mesma estrutura escondida no chão.

> O ponto comum não está na superfície do ambiente, mas na forma pela qual a fruição é governada, a expectativa é administrada, a inteligibilidade é modulada e a contestação é tornada mais ou menos praticável por desenho privado. (p. 787)

### alt

Controle de videogame, balão de conversa, carrinho de compras, bolsa de entrega e rosto sorridente presos por fios à mesma estrutura escondida.

### legenda

Muda o ambiente, mas o jeito de governar é o mesmo.

### producao

Nenhuma interface ou marca reconhecível nos cinco objetos.

### procedencia

Gerada com o gerador de imagens do ChatGPT, da OpenAI, em 12/11/2026, a partir do campo producao desta peça e da folha canônica da armadura. Conferida pelo Claude contra a ideia da peça.

### estado

publicada

## parte-o-nome

### pagina

Percurso, parte 11, O nome, na abertura.

### formato

16 x 9

### prioridade

A

### ideia

Ísis diante de Rá, o deus Sol, em traço que lembra a pintura egípcia sem copiar obra existente. Aos pés do Sol, uma serpente pequena feita da mesma luz dele.

> Ísis produz a serpente a partir da substância do próprio Rá e, com isso, transforma o excesso de poder em instrumento de manifestação de seu limite. (p. 792)

### alt

Ísis diante de Rá, o deus Sol, com uma serpente pequena feita da mesma luz aos pés dele.

### legenda

O poder que tem nome pode ser chamado a responder.

### producao

Composição solene, com mais espaço e escala. Sem hieróglifos legíveis e sem cópia de papiro, tumba ou obra conhecida.

### procedencia

Gerada com o gerador de imagens do ChatGPT, da OpenAI, em 12/11/2026, a partir do campo producao desta peça e da folha canônica da armadura. Conferida pelo Claude contra a ideia da peça.

### estado

publicada

## ideia-oic

### pagina

Objeto Imaterial de Consumo, depois de Isso tem nome.

### formato

16 x 9

### prioridade

A

### ideia

Um terreno vazio demarcado com estacas e barbante, coberto de mato, e no meio dele a estrutura de uma construção começando a subir. É uma armação aberta, sem paredes, e no alto dela está a figura de armadura.

> O Objeto Imaterial de Consumo (OIC) apresenta-se, nesse sentido, como o loteamento definitivo de um terreno que o legislador de 1990 já havia demarcado, embora a doutrina contemporânea o tenha mantido na condição de um terreno baldio. (p. 24-25)

### alt

Terreno vazio demarcado com estacas e barbante, com uma armação começando a subir no meio e a figura de armadura no alto dela.

### legenda

O espaço estava demarcado desde 1990, só faltava construir.

### producao

Fazia díptico com parte-a-lei, no mesmo terreno, até 07/12/2026, quando parte-a-lei foi refeita com outra cena. A armação não pode lembrar casa nem lote à venda.

### procedencia

Gerada com o gerador de imagens do ChatGPT, da OpenAI, em 12/11/2026, a partir do campo producao desta peça e da folha canônica da armadura. Conferida pelo Claude contra a ideia da peça.

### estado

publicada

## ideia-feixe-de-fruicao-governada

### pagina

Feixe de fruição governada, depois de Isso tem nome.

### formato

16 x 9

### prioridade

A

### ideia

Um feixe de fios de cores e espessuras diferentes, preso embaixo pela mão de quem usa e em cima por um mecanismo de roldanas que puxa, solta e corta cada fio.

> o objeto pode ser descrito como feixe de funcionalidades e significações administradas ao longo da relação, acoplado a permissões e limites de uso, a regimes de visibilidade e ordenação, a métricas e sinais de reconhecimento, e a mecanismos de curadoria e enforcement executados por desenho. (p. 426)

### alt

Feixe de fios seguro por uma mão embaixo e por um mecanismo de roldanas em cima, que puxa e corta os fios.

### legenda

Cada fio do que você comprou passa por cima, pela mão de outro.

### procedencia

Gerada com o gerador de imagens do ChatGPT, da OpenAI, em 12/11/2026, a partir do campo producao desta peça e da folha canônica da armadura. Conferida pelo Claude contra a ideia da peça.

### estado

publicada

## ideia-lex-plataformae

### pagina

Lex Plataformae, depois de Isso tem nome.

### formato

16 x 9

### prioridade

A

### ideia

Uma praça cercada por um muro, vista de cima, onde pessoas conversam, jogam e trocam objetos. Uma mão de fora apaga uma linha do quadro de regras preso ao muro e escreve outra no lugar, enquanto as pessoas continuam lá dentro. Fios tracejados ligam o quadro à mão.

> [...] a plataforma não apenas enuncia regras, mas condiciona materialmente o campo do possível. Ela não apenas promete sanções, mas as implementa. Ela não apenas interpreta comportamentos, mas classifica, registra, prioriza, invisibiliza, recomenda, bloqueia, expulsa, restringe, monetiza e reconfigura o próprio ambiente em que o usuário tenta exercer a fruição do objeto adquirido. (p. 27)

### alt

Numa praça cercada, uma mão de fora apaga e reescreve o quadro de regras enquanto as pessoas continuam lá dentro.

### legenda

A regra muda com você dentro.

### producao

Pedido da remessa D, imagem 2 de 3, guardado na íntegra em `estrutura/pedidos-ilustracoes/remessa-d.md`, com a abertura de leitura obrigatória das dez gravuras, a folha da armadura e o bloco de estilo da série. O azul fica no que o pedido indica. Os objetos que as pessoas carregam e trocam. O tracejado também. Os fios que passam por dentro do muro e ligam o quadro à mão de fora. Refeita pelo 3.2 do roteiro de 17/11/2026 e pelo 4.5 do plano de 04/12/2026, porque o livro com engrenagens não mostrava quem faz a regra nem sobre quem ela cai. Nenhuma letra no quadro, só riscos.

### procedencia

Gerada pelo Claude com o gerador de imagens do ChatGPT, da OpenAI, na conta do autor e pelo Chrome dele, em 07/12/2026, a partir do pedido da remessa D. A primeira escreveu a linha nova do quadro em azul e deixou um rabisco que lembrava letra. Aceita a segunda, com o quadro só de riscos retos e a linha nova a nanquim. Conferida pelo Claude contra o critério de aceite. O PNG de 1672 por 941 foi reduzido a 1600 por 900, em WebP de 236 KB, e a versão escura, de 213 KB, saiu do negativo calculado, com o filtro do negativo parcial na exibição. Publicada em 07/12/2026, por ordem do autor. A versão de 12/11/2026, com o livro de engrenagens, fica no histórico do repositório.

### estado

publicada

## ideia-vulnerabilidade-semiotica

### pagina

Vulnerabilidade semiótica, depois de Isso tem nome.

### formato

16 x 9

### prioridade

A

### ideia

Uma pessoa atenta lê com cuidado um cartão coberto de sinais nítidos. A lente que dá sentido aos sinais fica do outro lado de um balcão, na mão de quem atende, que não a empresta. Atrás do balcão, a mesma etiqueta pende de dois objetos diferentes.

> Há assimetria de sentido, ligada ao controle de códigos de leitura, categorias e classificações que definem o que conta como diferença relevante. (p. 322)

### alt

Pessoa atenta lê um cartão de sinais enquanto, do outro lado do balcão, uma mão guarda a lente que dá sentido a eles.

### legenda

O sentido das coisas está do outro lado do balcão.

### producao

A pessoa é competente e atenta, nunca confusa ou caricata. A fragilidade vem da posição dela, não dela.

### procedencia

Gerada com o gerador de imagens do ChatGPT, da OpenAI, em 12/11/2026, a partir do campo producao desta peça e da folha canônica da armadura. Conferida pelo Claude contra a ideia da peça.

### estado

publicada

## ideia-teleologia-abusiva

### pagina

Teleologia abusiva, depois de Isso tem nome.

### formato

16 x 9

### prioridade

A

### ideia

Uma escada vista de lado, com saídas laterais em cada patamar e uma vitrine iluminada no topo. O degrau mais alto está sempre logo antes de cada saída e nunca no caminho para a vitrine. Uma régua encostada mostra que a diferença se repete, sempre no mesmo lugar.

> O segundo requisito é a reprodução como padrão. O desvio não pode ser episódio isolado, erro contingente ou exceção operacional. (p. 448)
> O que se controla não é uma vontade íntima, mas um programa reconhecível (p. 732)

### alt

Escada vista de lado em que o degrau mais alto aparece sempre antes das saídas, e uma régua mede a diferença repetida.

### legenda

Não se procura uma intenção, e sim um programa reconhecível.

### producao

Nenhuma figura armando a escada. A finalidade aparece só pela direção do padrão.

### procedencia

Gerada com o gerador de imagens do ChatGPT, da OpenAI, em 12/11/2026, a partir do campo producao desta peça e da folha canônica da armadura. Conferida pelo Claude contra a ideia da peça.

### estado

publicada

## ideia-ilicito-de-arquitetura

### pagina

Ilícito de arquitetura, depois de Isso tem nome.

### formato

16 x 9

### prioridade

A

### ideia

Um prédio em corte com escadas que só descem, portas que só abrem para dentro, janelas pintadas na parede, a saída de emergência atrás de três portas trancadas e um corredor que volta ao começo. Nenhuma placa proíbe nada, e o desenho prende.

> O núcleo do parâmetro está em tratar a arquitetura como conduta. (p. 732)

### alt

Prédio em corte com escadas que só descem, portas que só abrem para dentro e janelas pintadas na parede.

### legenda

Nenhuma placa proíbe nada, mas o desenho prende.

### producao

Traço arquitetônico preciso. Nenhuma placa e nenhum tom de prisão ou de horror. As cinco peças formam um conjunto estável.

### procedencia

Gerada com o gerador de imagens do ChatGPT, da OpenAI, em 12/11/2026, a partir do campo producao desta peça e da folha canônica da armadura. Conferida pelo Claude contra a ideia da peça.

### estado

publicada

## ideia-antecipacao-hipercuratorial

### pagina

Antecipação hipercuratorial, depois de Isso tem nome.

### formato

16 x 9

### prioridade

A

### ideia

Uma sala de espera com cadeiras ocupadas e um relógio na parede. Por baixo de uma porta fechada vaza uma luz forte, e todos olham para ela. A luz é regulada por uma mão que sai pela fresta da porta, a mesma que move os ponteiros do relógio por um fio.

> O presente deixa de ser o lugar de uma entrega estabilizada e torna-se uma antecâmara governada (p. 314)

### alt

Sala de espera com pessoas olhando a luz que vaza por baixo de uma porta fechada, regulada por uma mão que também move o relógio.

### legenda

A espera também é vendida.

### producao

Ponteiros e senhas sem números legíveis. A sala lembra uma galeria arrumada.

### procedencia

Gerada com o gerador de imagens do ChatGPT, da OpenAI, em 12/11/2026, a partir do campo producao desta peça e da folha canônica da armadura. Conferida pelo Claude contra a ideia da peça.

### estado

publicada

## ideia-auditabilidade-aberta

### pagina

Auditabilidade aberta, depois de Isso tem nome.

### formato

16 x 9

### prioridade

A

### ideia

Uma caixa preta fechada com uma janela recortada num canto, por onde se veem algumas engrenagens. Não a caixa inteira aberta, só o bastante para ver o que mudou. Do lado de fora, preso à caixa, um livro de registro aberto, e mais de uma pessoa consegue olhar pela janela.

> Não transparência total, mas transparência suficiente. (p. 728)

### alt

Caixa preta com uma pequena janela por onde algumas pessoas veem as engrenagens, com um livro de registro aberto ao lado.

### legenda

Não é abrir tudo, é abrir o suficiente.

### producao

Quem olha pela janela pode incluir uma figura de toga e uma de jaleco, ao lado de uma pessoa comum. A janela não tem cortina do lado de dentro.

### procedencia

Gerada com o gerador de imagens do ChatGPT, da OpenAI, em 12/11/2026, a partir do campo producao desta peça e da folha canônica da armadura. Conferida pelo Claude contra a ideia da peça.

### estado

publicada

## ideia-equivalencia-de-valor-funcional

### pagina

Equivalência de valor funcional, depois de Isso tem nome.

### formato

16 x 9

### prioridade

A

### ideia

Uma balança de dois pratos com a mesma peça de armadura em cada um, a de antes e a de depois, idênticas por fora. A de depois é um pouco mais fosca, e o prato dela sobe, porque ela pesa menos.

> O que importa é a preservação substancial do papel exercido pelo objeto na experiência adquirida (p. 729)

### alt

Balança com duas peças de armadura iguais, em que o prato da peça de depois sobe por ela pesar menos.

### legenda

Igual por fora, mais leve por dentro.

### producao

Sem etiquetas de antes e depois. A diferença de brilho e a posição dos pratos bastam. Dialoga com parte-a-mudanca.

### procedencia

Gerada com o gerador de imagens do ChatGPT, da OpenAI, em 12/11/2026, a partir do campo producao desta peça e da folha canônica da armadura. Conferida pelo Claude contra a ideia da peça.

### estado

publicada

## laboratorio

### pagina

Laboratório, depois da abertura.

### formato

16 x 9

### prioridade

B

### ideia

Uma lupa sobre quatro telas diferentes, a de um assistente, a de uma loja, a de um aplicativo de entrega e a de um atendimento, e sob a lente as quatro mostram a mesma engrenagem. Fora da lente, cada tela mantém a sua aparência.

> A unidade do exame não está no ramo econômico nem na etiqueta mercadológica do serviço, mas no mecanismo predominante pelo qual a experiência do usuário é organizada, modulada, reconfigurada ou tornada contestável. (p. 755)

### alt

Lupa sobre quatro telas diferentes que, vistas pela lente, mostram a mesma engrenagem.

### legenda

Setores diferentes, o mesmo mecanismo.

### producao

Telas sem interface de produto real.

### procedencia

Gerada com o gerador de imagens do ChatGPT, da OpenAI, em 12/11/2026, a partir do campo producao desta peça e da folha canônica da armadura. Conferida pelo Claude contra a ideia da peça.

### estado

publicada

## familia-funcionalidade-cognitiva

### pagina

Laboratório, funcionalidade cognitiva, depois do resumo.

### formato

4 x 3

### prioridade

B

### ideia

Um balão de conversa seguro pela mão de quem usa, com um botão de regular intensidade, como os de luz, girado por outra mão, que vem de fora do quadro.

> O que se oferece é ambiente de orientação cognitiva. (p. 757)

### alt

Balão de conversa com um botão de intensidade girado por uma mão fora da imagem.

### legenda

Quem regula a resposta que você recebe?

### producao

Fica claro que quem gira o botão não é quem usa. Nada de rosto de robô ou símbolo de empresa de IA.

### procedencia

Gerada com o gerador de imagens do ChatGPT, da OpenAI, em 12/11/2026, a partir do campo producao desta peça e da folha canônica da armadura. Conferida pelo Claude contra a ideia da peça.

### estado

publicada

## familia-infraestrutura-e-intermediacao

### pagina

Laboratório, infraestrutura e intermediação, depois do resumo.

### formato

4 x 3

### prioridade

B

### ideia

Uma vitrine vista através de várias lentes empilhadas, cada uma escondendo ou aumentando uma parte do que está à venda.

> Plataformas dessa natureza não apenas conectam. Elas selecionam, hierarquizam, destacam, ocultam, aproximam, retardam, priorizam e reorganizam a forma pela qual a realidade do ambiente se torna perceptível ao usuário. (p. 761)

### alt

Vitrine vista por lentes empilhadas que escondem ou aumentam partes do que está à venda.

### legenda

Você vê o mercado pelos filtros de outro.

### procedencia

Gerada com o gerador de imagens do ChatGPT, da OpenAI, em 12/11/2026, a partir do campo producao desta peça e da folha canônica da armadura. Conferida pelo Claude contra a ideia da peça.

### estado

publicada

## familia-produtividade-gig-economy

### pagina

Laboratório, produtividade sob a gig economy, depois do resumo.

### formato

4 x 3

### prioridade

B

### ideia

Um mapa de cidade em que a rota de uma bicicleta de entrega é desenhada por uma mão enorme, com estrelas de avaliação flutuando sobre o caminho.

> A plataforma organiza acesso à demanda, distribuição de chamadas, previsibilidade mínima de remuneração, permanência no fluxo produtivo, critérios reputacionais, padrões de priorização, regras de aceitação e mecanismos de sanção. (p. 765)

### alt

Mão enorme desenha no mapa a rota de uma bicicleta de entrega, com estrelas de avaliação sobre o caminho.

### legenda

Quem desenha a rota é o aplicativo.

### producao

Quem pedala está em movimento e ativo, nunca preso por fios. Nenhum logotipo de aplicativo real.

### procedencia

Gerada com o gerador de imagens do ChatGPT, da OpenAI, em 12/11/2026, a partir do campo producao desta peça e da folha canônica da armadura. Conferida pelo Claude contra a ideia da peça.

### estado

publicada

## familia-administracao-de-confianca

### pagina

Laboratório, administração de confiança, depois do resumo.

### formato

4 x 3

### prioridade

B

### ideia

Uma capa macia e arredondada, com um rosto sorridente de interface, cobrindo a quina de uma mesa. A capa amortece de verdade, mas marcas no chão mostram que a mesa avança um pouco a cada dia sobre o caminho de quem passa.

> Funcionam como técnica de governo da percepção, organizando o limiar a partir do qual a perda será percebida como aceitável, o abuso será lido como falha menor e a contestação será percebida como desnecessária, prematura ou desproporcional. (p. 781)

### alt

Capa macia com rosto sorridente na quina de uma mesa que avança aos poucos sobre o caminho.

### legenda

O tom gentil também faz parte do desenho.

### producao

A proteção é real. A imagem mostra a perda que ela torna imperceptível, sem lâmina escondida e sem tom de armadilha.

### procedencia

Gerada com o gerador de imagens do ChatGPT, da OpenAI, em 12/11/2026, a partir do campo producao desta peça e da folha canônica da armadura. Conferida pelo Claude contra a ideia da peça.

### estado

publicada

# Lote 2 do roteiro de 17/11/2026

Encomendas das seis portas da capa e das onze páginas de Seus direitos, escritas pelo Claude em 17/11/2026 a partir de `estrutura/roteiro-ilustracoes-2026-11-17.md`, por ordem do autor. Em 17/11/2026, por ordem do autor, o Claude gerou as dezessete peças no Canva a partir do campo producao e conferiu cada arquivo pelo critério de aceite antes de pôr no site. A versão escura sai pelo negativo calculado e pelo filtro do negativo parcial, salvo decisão diferente do autor.

## direito-a

### pagina

Seus direitos, página O que você comprou é produto, mesmo sem nada nas mãos, em direitos/a/, logo depois do título.

### formato

4 x 3

### prioridade

A

### ideia

Uma pessoa no sofá vê a armadura cair no inventário do celular. Ao lado, numa mesinha, a caixa aberta de um par de sapatos comprado numa loja comum. As duas compras têm o mesmo peso na cena.

> A qualificação jurídica daí resultante é a de produto imaterial submetido ao regime do art. 3º, § 1º, do CDC, sem que a dimensão prestacional do vínculo afaste o controle da fruição como núcleo do fornecimento. (p. 743)

### alt

Uma pessoa vê no celular o item que acabou de comprar, ao lado de uma caixa de sapatos aberta.

### legenda

As duas são compras.

### producao

Ilustração editorial em gravura a nanquim, traço fino e hachura discreta, sobre papel creme (#faf6ef), com fundo opaco. Uma só cor além do preto, o azul Klein chapado (#002fa7). O azul marca só a armadura na tela do celular, e nada mais. Estruturas escondidas em linhas tracejadas cinza (#615953). Nenhuma letra, número, logotipo, marca, interface real ou personagem conhecido. Telas mostram só ícones e linhas. Pessoas comuns, de idades e corpos variados, sem rosto detalhado. Formato 4:3, 1200 por 900 pixels, muito espaço livre, nada colado às bordas. Arquivo WebP de até 250 KB. Siga o traço das imagens de referência anexas, familia-produtividade-gig-economy.webp e parte-o-desenho.webp. A armadura é a da folha canônica anexa, armadura.webp, pequena e reconhecível. Cena. Uma pessoa sentada no sofá olha o celular. Na tela, a armadura acaba de cair no inventário, com um sinal de confirmação. Ao lado, numa mesinha, uma caixa de sapatos aberta, com o par dentro e o papel de seda. As duas compras ficam em pé de igualdade, com a mesma luz e o mesmo peso na composição. Evitar. Texto ou números na tela ou na caixa, marca de loja, nota fiscal legível.

### procedencia

Gerada com o gerador de imagens do Canva pelo Claude, em 17/11/2026, a partir do campo producao desta peça, das gravuras familia-produtividade-gig-economy e parte-o-desenho e da folha canônica da armadura. Conferida pelo Claude contra a ideia da peça e publicada por ordem do autor.

### estado

publicada

## direito-b

### pagina

Seus direitos, página A plataforma não pode montar a experiência para você não entender, em direitos/b/, logo depois do título.

### formato

4 x 3

### prioridade

A

### ideia

Duas mãos seguram um celular com uma loja de jogo na tela. O botão de compra é enorme, a armadura brilha e uma ampulheta corre no canto. O caminho para as condições é uma linha cinza quase invisível embaixo.

> Sempre que expectativa, percepção de valor, avaliação de risco ou capacidade de contestação dependerem de signos, interfaces, fluxos e trilhas informacionais controlados pelo fornecedor, haverá vulnerabilidade semiótica juridicamente relevante. (p. 744)

### alt

Num celular, uma loja de jogo com um botão de compra enorme e um relógio correndo, enquanto o acesso às condições é uma linha quase invisível.

### legenda

Tudo grande para comprar, tudo pequeno para entender.

### producao

Ilustração editorial em gravura a nanquim, traço fino e hachura discreta, sobre papel creme (#faf6ef), com fundo opaco. Uma só cor além do preto, o azul Klein chapado (#002fa7). O azul marca só a armadura na vitrine da tela, e nada mais. Estruturas escondidas em linhas tracejadas cinza (#615953). Nenhuma letra, número, logotipo, marca, interface real ou personagem conhecido. Telas mostram só ícones e linhas. Pessoas comuns, de idades e corpos variados, sem rosto detalhado. Formato 4:3, 1200 por 900 pixels, muito espaço livre, nada colado às bordas. Arquivo WebP de até 250 KB. Siga o traço das imagens de referência anexas, familia-produtividade-gig-economy.webp e parte-o-desenho.webp. A armadura é a da folha canônica anexa, armadura.webp, pequena e reconhecível. Cena. Close de um celular seguro por duas mãos. A tela é uma loja de jogo carregada. No centro, um botão enorme com um carrinho, a armadura em destaque com brilho e uma ampulheta correndo no canto. Embaixo, quase invisível, uma linha cinza minúscula com um pequeno ícone de documento, o caminho para as condições. O polegar está a caminho do botão grande. Linhas tracejadas finas mostram que a tela tem camadas por trás. Evitar. Interface real reconhecível, qualquer letra ou número na tela, ar de ameaça.

### procedencia

Gerada com o gerador de imagens do Canva pelo Claude, em 17/11/2026, a partir do campo producao desta peça, das gravuras familia-produtividade-gig-economy e parte-o-desenho e da folha canônica da armadura. Conferida pelo Claude contra a ideia da peça e publicada por ordem do autor.

### estado

publicada

## direito-c

### pagina

Seus direitos, página A informação precisa servir para alguma coisa, em direitos/c/, logo depois do título.

### formato

4 x 3

### prioridade

A

### ideia

A mesma pessoa aparece duas vezes. À esquerda, diante de um rolo de papel que desce do celular e se amontoa no chão. À direita, com um cartão pequeno de três sinais claros, um relógio, uma seta de mudança e um item riscado.

> A informação, no CDC, não cumpre sua função só porque existe em algum lugar, nem porque foi depositada em documentos extensos, remissões, FAQs ou históricos de atualização que o consumidor dificilmente localizará, compreenderá e conectará ao impacto (p. 641)

### alt

Uma pessoa soterrada por um rolo de termos e, ao lado, a mesma pessoa lendo um cartão curto com três sinais claros.

### legenda

Muita informação não é informação.

### producao

Ilustração editorial em gravura a nanquim, traço fino e hachura discreta, sobre papel creme (#faf6ef), com fundo opaco. Uma só cor além do preto, o azul Klein chapado (#002fa7). O azul marca só o cartão útil da metade direita, e nada mais. Estruturas escondidas em linhas tracejadas cinza (#615953). Nenhuma letra, número, logotipo, marca, interface real ou personagem conhecido. Telas mostram só ícones e linhas. Pessoas comuns, de idades e corpos variados, sem rosto detalhado. Formato 4:3, 1200 por 900 pixels, muito espaço livre, nada colado às bordas. Arquivo WebP de até 250 KB. Siga o traço das imagens de referência anexas, familia-produtividade-gig-economy.webp e parte-o-desenho.webp. Nesta cena não há armadura nenhuma. A pessoa é comum, de camiseta e calça do dia a dia, igual nas duas metades, e ninguém veste armadura, peça de metal ou roupa de cavaleiro. Cena. Duas metades. À esquerda, uma pessoa diante de um rolo de papel que desce do celular e se acumula no chão em montes, de tão comprido, coberto de linhas cinza. À direita, a mesma pessoa segura um cartão pequeno com três ícones grandes e claros, um relógio, uma seta de mudança e um item riscado. Evitar. Letras no papel ou no cartão, tom cômico exagerado.

### procedencia

Gerada com o gerador de imagens do Canva pelo Claude, em 17/11/2026, a partir do campo producao desta peça, das gravuras familia-produtividade-gig-economy e parte-o-desenho e da folha canônica da armadura. Conferida pelo Claude contra a ideia da peça e publicada por ordem do autor.

### estado

publicada

## direito-d

### pagina

Seus direitos, página O que foi prometido precisa ser entregue, em direitos/d/, logo depois do título.

### formato

4 x 3

### prioridade

A

### ideia

Um outdoor de rua mostra a armadura cercada de raios e faíscas. Embaixo dele, uma pessoa abre o celular e vê a mesma armadura sem nenhum efeito, opaca, e olha de uma para a outra.

> Sempre que a fruição for precedida por ciclos curados de antecipação, promessa, escassez sugerida, distinção simbólica ou equivalências insinuadas, a publicidade integrará materialmente a oferta. (p. 744-745)

### alt

Uma pessoa compara a armadura cheia de efeitos de um anúncio de rua com a armadura apagada que recebeu no celular.

### legenda

O anúncio também é promessa.

### producao

Ilustração editorial em gravura a nanquim, traço fino e hachura discreta, sobre papel creme (#faf6ef), com fundo opaco. Uma só cor além do preto, o azul Klein chapado (#002fa7). O azul marca só as duas armaduras, a do anúncio cheia de efeitos e a da tela sem brilho, e nada mais. Estruturas escondidas em linhas tracejadas cinza (#615953). Nenhuma letra, número, logotipo, marca, interface real ou personagem conhecido. Telas mostram só ícones e linhas. Pessoas comuns, de idades e corpos variados, sem rosto detalhado. Formato 4:3, 1200 por 900 pixels, muito espaço livre, nada colado às bordas. Arquivo WebP de até 250 KB. Siga o traço das imagens de referência anexas, familia-produtividade-gig-economy.webp e parte-o-desenho.webp. A armadura é a da folha canônica anexa, armadura.webp, pequena e reconhecível. Cena. Um outdoor de rua mostra a armadura cercada de raios, faíscas e efeitos. Embaixo do outdoor, uma pessoa abre o celular, e na tela a mesma armadura aparece sem nenhum dos efeitos, opaca. A pessoa olha de um para o outro. Evitar. Texto no outdoor, marca, preço.

### procedencia

Gerada com o gerador de imagens do Canva pelo Claude, em 17/11/2026, a partir do campo producao desta peça, das gravuras familia-produtividade-gig-economy e parte-o-desenho e da folha canônica da armadura. Conferida pelo Claude contra a ideia da peça e publicada por ordem do autor.

### estado

publicada

## direito-e

### pagina

Seus direitos, página Mudança relevante precisa deixar rastro, em direitos/e/, logo depois do título.

### formato

4 x 3

### prioridade

A

### ideia

Pegadas na neve atravessam um pátio até uma vitrine onde a armadura mudou de forma. Uma vassoura, que sai de uma porta lateral, apaga parte delas, e uma pessoa segue as que restam com o celular na mão.

> O dever de fornecimento correspondente é o de manter verificabilidade mínima sobre o que foi alterado, quando o foi, por que motivo foi justificado e quais efeitos funcionalmente relevantes produziu. (p. 745)

### alt

Pegadas na neve levam a uma vitrine onde a armadura mudou, e uma vassoura apaga parte delas.

### legenda

Quem muda deixa rastro. Ou deveria.

### producao

Ilustração editorial em gravura a nanquim, traço fino e hachura discreta, sobre papel creme (#faf6ef), com fundo opaco. Uma só cor além do preto, o azul Klein chapado (#002fa7). O azul marca só a armadura na vitrine, e nada mais. Estruturas escondidas em linhas tracejadas cinza (#615953). Nenhuma letra, número, logotipo, marca, interface real ou personagem conhecido. Telas mostram só ícones e linhas. Pessoas comuns, de idades e corpos variados, sem rosto detalhado. Formato 4:3, 1200 por 900 pixels, muito espaço livre, nada colado às bordas. Arquivo WebP de até 250 KB. Siga o traço das imagens de referência anexas, familia-produtividade-gig-economy.webp e parte-o-desenho.webp. A armadura é a da folha canônica anexa, armadura.webp, pequena e reconhecível. Cena. Neve fresca num pátio. Pegadas atravessam o pátio até uma vitrine onde a armadura mudou de forma. Uma das pegadas está sendo apagada por uma vassoura empunhada por uma mão que sai de uma porta lateral. Uma pessoa de casaco segue as pegadas que restam, com o celular na mão. Evitar. Clima de crime ou perseguição, rosto de quem varre.

### procedencia

Gerada com o gerador de imagens do Canva pelo Claude, em 17/11/2026, a partir do campo producao desta peça, das gravuras familia-produtividade-gig-economy e parte-o-desenho e da folha canônica da armadura. Conferida pelo Claude contra a ideia da peça e publicada por ordem do autor.

### estado

publicada

## direito-f

### pagina

Seus direitos, página Mudou, tem que manter o que valia, em direitos/f/, logo depois do título.

### formato

4 x 3

### prioridade

A

### ideia

Uma balança de feira equilibra a armadura antiga e a nova, de desenhos diferentes e do mesmo peso. Uma pessoa confere o fiel de perto, e na parede fica a sombra da armadura antiga.

> O dever de fornecimento correspondente é o de preservar, em termos substanciais, o papel funcional, relacional e, quando juridicamente relevante, simbólico do objeto na experiência do consumidor. (p. 745)

### alt

Uma balança equilibra a armadura antiga e a nova, de desenhos diferentes, e uma pessoa confere o equilíbrio.

### legenda

Pode mudar a forma. O valor tem de ficar.

### producao

Ilustração editorial em gravura a nanquim, traço fino e hachura discreta, sobre papel creme (#faf6ef), com fundo opaco. Uma só cor além do preto, o azul Klein chapado (#002fa7). O azul marca só as duas armaduras, e nada mais. Estruturas escondidas em linhas tracejadas cinza (#615953). Nenhuma letra, número, logotipo, marca, interface real ou personagem conhecido. Telas mostram só ícones e linhas. Pessoas comuns, de idades e corpos variados, sem rosto detalhado. Formato 4:3, 1200 por 900 pixels, muito espaço livre, nada colado às bordas. Arquivo WebP de até 250 KB. Siga o traço das imagens de referência anexas, familia-produtividade-gig-economy.webp e parte-o-desenho.webp. A armadura é a da folha canônica anexa, armadura.webp, pequena e reconhecível. Cena. Uma balança de feira de dois pratos. Num prato, a armadura antiga, cheia. No outro, a nova, com desenho claramente diferente e silhueta que se reconhece de longe, elmo aberto com crista, ombreiras pontudas, peito com outro recorte e capa curta, enquanto a antiga tem elmo fechado, ombreiras redondas e saia de placas. As duas têm o mesmo tamanho e o mesmo peso, e a balança fica em equilíbrio perfeito. Uma pessoa confere o fiel da balança de perto. Atrás, na parede, a sombra da armadura antiga. Evitar. Armadura oca ou quebrada, balança da justiça, venda nos olhos. Não repetir a composição da peça ideia-equivalencia-de-valor-funcional, em que uma das armaduras está oca.

### procedencia

Gerada com o gerador de imagens do Canva pelo Claude, em 17/11/2026, a partir do campo producao desta peça, das gravuras familia-produtividade-gig-economy e parte-o-desenho e da folha canônica da armadura. Conferida pelo Claude contra a ideia da peça e publicada por ordem do autor.

### estado

publicada

## direito-g

### pagina

Seus direitos, página Punição precisa de motivo e de chance de defesa, em direitos/g/, logo depois do título.

### formato

4 x 3

### prioridade

A

### ideia

Uma pessoa está trancada do lado de fora de uma porta de vidro com um cadeado grande, e lá dentro a armadura dela fica pendurada num armário. Ela aperta a campainha, e o fio dá a volta e retorna ao próprio botão.

> O dever de fornecimento correspondente é o de assegurar procedimentos minimamente inteligíveis, motivação verificável, possibilidade razoável de contestação e tratamento não arbitrário do usuário na administração da fruição. (p. 746)

### alt

Uma pessoa trancada do lado de fora vê a própria armadura atrás do vidro e aperta uma campainha cujo fio volta para ela mesma.

### legenda

Trancar exige motivo. E alguém do outro lado.

### producao

Ilustração editorial em gravura a nanquim, traço fino e hachura discreta, sobre papel creme (#faf6ef), com fundo opaco. Uma só cor além do preto, o azul Klein chapado (#002fa7). O azul marca só a armadura atrás do vidro, e nada mais. Estruturas escondidas em linhas tracejadas cinza (#615953). Nenhuma letra, número, logotipo, marca, interface real ou personagem conhecido. Telas mostram só ícones e linhas. Pessoas comuns, de idades e corpos variados, sem rosto detalhado. Formato 4:3, 1200 por 900 pixels, muito espaço livre, nada colado às bordas. Arquivo WebP de até 250 KB. Siga o traço das imagens de referência anexas, familia-produtividade-gig-economy.webp e parte-o-desenho.webp. A armadura é a da folha canônica anexa, armadura.webp, pequena e reconhecível. Cena. Uma pessoa diante de uma porta de vidro fechada, com um cadeado grande. Do outro lado do vidro, o inventário dela, com a armadura pendurada num armário. Na porta, uma campainha. A pessoa aperta a campainha, e o fio da campainha, em tracejado cinza, dá a volta e volta para o próprio botão, sem chegar a lugar nenhum. Evitar. Polícia, prisão, grades de cela, sinal de crime.

### procedencia

Gerada com o gerador de imagens do Canva pelo Claude, em 17/11/2026, a partir do campo producao desta peça, das gravuras familia-produtividade-gig-economy e parte-o-desenho e da folha canônica da armadura. Conferida pelo Claude contra a ideia da peça e publicada por ordem do autor.

### estado

publicada

## direito-h

### pagina

Seus direitos, página Quando a perda é regra, o problema é o desenho, em direitos/h/, logo depois do título.

### formato

4 x 3

### prioridade

A

### ideia

Uma fila de pessoas com moedas espera diante de uma máquina de garra. A armadura fica no alto, fora do alcance, e o mecanismo aparece por dentro, regulado para soltar, enquanto o pote de moedas transborda.

> O foco está na finalidade funcional objetivamente inscrita no arranjo, tal como se revela por sua replicabilidade, por sua coerência interna e por seu impacto reiterado sobre a experiência do consumidor. (p. 732)

### alt

Uma fila espera diante de uma máquina de garra em que a armadura fica fora do alcance, e o mecanismo aparece regulado para soltar.

### legenda

Quando ninguém consegue, o problema é a máquina.

### producao

Ilustração editorial em gravura a nanquim, traço fino e hachura discreta, sobre papel creme (#faf6ef), com fundo opaco. Uma só cor além do preto, o azul Klein chapado (#002fa7). O azul marca só a armadura dentro da máquina, e nada mais. Estruturas escondidas em linhas tracejadas cinza (#615953). Nenhuma letra, número, logotipo, marca, interface real ou personagem conhecido. Telas mostram só ícones e linhas. Pessoas comuns, de idades e corpos variados, sem rosto detalhado. Formato 4:3, 1200 por 900 pixels, muito espaço livre, nada colado às bordas. Arquivo WebP de até 250 KB. Siga o traço das imagens de referência anexas, familia-produtividade-gig-economy.webp e parte-o-desenho.webp. A armadura é a da folha canônica anexa, armadura.webp, pequena e reconhecível. Cena. Uma máquina de parque de diversões, de garra de pegar bichinho. Dentro, a armadura no alto, fora do alcance. A garra é desenhada frouxa, aberta demais. Ao lado, uma fila de pessoas com moedas na mão, e no chão um pote de moedas cheio. Linhas tracejadas cinza mostram o mecanismo da garra por dentro da máquina, regulado para soltar. Evitar. Dono da máquina rindo ou qualquer sinal de intenção pessoal. O que aparece é o padrão do mecanismo, não a vontade de alguém.

### procedencia

Gerada com o gerador de imagens do Canva pelo Claude, em 17/11/2026, a partir do campo producao desta peça, das gravuras familia-produtividade-gig-economy e parte-o-desenho e da folha canônica da armadura. Conferida pelo Claude contra a ideia da peça e publicada por ordem do autor.

### estado

publicada

## direito-i

### pagina

Seus direitos, página A prova que está com a plataforma tem que aparecer, em direitos/i/, logo depois do título.

### formato

4 x 3

### prioridade

A

### ideia

À esquerda, uma pessoa na mesa da cozinha com prints e o celular. À direita, uma sala de arquivos atrás de uma grade, com caixas em prateleiras altas. Entre as duas, uma mão de juiz aponta para a grade pedindo que ela abra.

> Quanto mais dependente da governança interna for a reconstrução do conflito, menos razoável será exigir do consumidor demonstração minuciosa de fatos cujo suporte documental e técnico jamais esteve sob seu alcance. (p. 736)

### alt

Uma pessoa com prints na mesa de casa, e ao lado uma sala de arquivos trancada, para a qual uma mão aponta pedindo abertura.

### legenda

Quem guarda a prova tem de mostrá-la.

### producao

Ilustração editorial em gravura a nanquim, traço fino e hachura discreta, sobre papel creme (#faf6ef), com fundo opaco. Uma só cor além do preto, o azul Klein chapado (#002fa7). O azul marca só uma das caixas na prateleira, a que guarda o registro do caso, e nada mais. Estruturas escondidas em linhas tracejadas cinza (#615953). Nenhuma letra, número, logotipo, marca, interface real ou personagem conhecido. Telas mostram só ícones e linhas. Pessoas comuns, de idades e corpos variados, sem rosto detalhado. Formato 4:3, 1200 por 900 pixels, muito espaço livre, nada colado às bordas. Arquivo WebP de até 250 KB. Siga o traço das imagens de referência anexas, familia-produtividade-gig-economy.webp e parte-o-desenho.webp. A armadura é a da folha canônica anexa, armadura.webp, pequena e reconhecível. Cena. Duas metades. À esquerda, uma pessoa sentada à mesa da cozinha com prints espalhados e o celular. À direita, uma sala de servidores atrás de uma grade, com caixas arquivadas em prateleiras altas. Entre as metades, uma mão de juiz, só a manga e a mão, aponta para a grade pedindo que ela abra. Evitar. Martelo, toga inteira, balança da justiça, letras nas caixas.

### procedencia

Gerada com o gerador de imagens do Canva pelo Claude, em 17/11/2026, a partir do campo producao desta peça, das gravuras familia-produtividade-gig-economy e parte-o-desenho e da folha canônica da armadura. Conferida pelo Claude contra a ideia da peça e publicada por ordem do autor.

### estado

publicada

## direito-j

### pagina

Seus direitos, página Ser dona da obra não é desculpa para tudo, em direitos/j/, logo depois do título.

### formato

4 x 3

### prioridade

A

### ideia

Num ateliê, pessoas usam as armaduras que compraram dentro de uma grande tela pintada. O artista, dono da obra, ergue um pano para cobrir a tela inteira, e uma moldura tracejada em volta das pessoas mostra o que não é só dele.

> O dever correspondente é o de exercer a exclusividade sem convertê-la em escudo para opacidade absoluta, mutabilidade degradante ou supressão arbitrária da fruição. (p. 747)

### alt

Um artista vai cobrir com um pano a tela em que pessoas usam as armaduras que compraram, e uma moldura em volta delas mostra o que não é só dele.

### legenda

A obra é da empresa. A compra é sua.

### producao

Ilustração editorial em gravura a nanquim, traço fino e hachura discreta, sobre papel creme (#faf6ef), com fundo opaco. Uma só cor além do preto, o azul Klein chapado (#002fa7). O azul marca só as armaduras das pessoas dentro da pintura, e nada mais. Estruturas escondidas em linhas tracejadas cinza (#615953). Nenhuma letra, número, logotipo, marca, interface real ou personagem conhecido. Telas mostram só ícones e linhas. Pessoas comuns, de idades e corpos variados, sem rosto detalhado. Formato 4:3, 1200 por 900 pixels, muito espaço livre, nada colado às bordas. Arquivo WebP de até 250 KB. Siga o traço das imagens de referência anexas, familia-produtividade-gig-economy.webp e parte-o-desenho.webp. A armadura é a da folha canônica anexa, armadura.webp, pequena e reconhecível. Cena. Um ateliê com uma grande tela pintada que é o cenário de um jogo. O artista, dono da obra, está ao lado. Dentro da pintura, pessoas que compraram a armadura a vestem e convivem. O artista ergue um pano para cobrir a tela inteira. Uma moldura tracejada cinza em volta das pessoas mostra que a parte delas não é dele cobrir. Evitar. Assinatura do artista, pintura famosa reconhecível, símbolo de copyright.

### procedencia

Gerada com o gerador de imagens do Canva pelo Claude, em 17/11/2026, a partir do campo producao desta peça, das gravuras familia-produtividade-gig-economy e parte-o-desenho e da folha canônica da armadura. Conferida pelo Claude contra a ideia da peça e publicada por ordem do autor.

### estado

publicada

## direito-k

### pagina

Seus direitos, página A resposta deve recompor o que você perdeu, em direitos/k/, logo depois do título.

### formato

4 x 3

### prioridade

A

### ideia

Duas mãos de restaurador, com luvas finas, encaixam de volta as peças quebradas da armadura numa mesa, guiadas por uma folha com o desenho dela inteira. Uma pessoa observa da porta.

> Sempre que a lesão atingir acesso, continuidade, equivalência, histórico, posição relacional ou densidade significativa da fruição, a resposta jurídica deverá priorizar recomposição funcional, reservando indenização pecuniária para hipóteses de inviabilidade ou insuficiência da restauração. (p. 748)

### alt

Mãos de restaurador encaixam as peças da armadura de volta, guiadas pelo desenho dela inteira.

### legenda

Responder é pôr de volta o que foi tirado.

### producao

Ilustração editorial em gravura a nanquim, traço fino e hachura discreta, sobre papel creme (#faf6ef), com fundo opaco. Uma só cor além do preto, o azul Klein chapado (#002fa7). O azul marca só as peças da armadura, e nada mais. Estruturas escondidas em linhas tracejadas cinza (#615953). Nenhuma letra, número, logotipo, marca, interface real ou personagem conhecido. Telas mostram só ícones e linhas. Pessoas comuns, de idades e corpos variados, sem rosto detalhado. Formato 4:3, 1200 por 900 pixels, muito espaço livre, nada colado às bordas. Arquivo WebP de até 250 KB. Siga o traço das imagens de referência anexas, familia-produtividade-gig-economy.webp e parte-o-desenho.webp. A armadura é a da folha canônica anexa, armadura.webp, pequena e reconhecível. Cena. Uma mesa de restaurador. As peças da armadura, que estavam quebradas, são encaixadas de volta por duas mãos com luvas finas. Ao lado, uma folha com o desenho da armadura inteira, que serve de molde. Uma pessoa observa da porta. Evitar. Dinheiro, cheque ou moedas na mesa.

### procedencia

Gerada com o gerador de imagens do Canva pelo Claude, em 17/11/2026, a partir do campo producao desta peça, das gravuras familia-produtividade-gig-economy e parte-o-desenho e da folha canônica da armadura. Conferida pelo Claude contra a ideia da peça e publicada por ordem do autor.

### estado

publicada

## porta-acesso

### pagina

Página inicial, cartão Perdi o acesso, no alto, na largura do cartão. Decorativa, sem legenda e com texto alternativo vazio no site.

### formato

4 x 3

### prioridade

A

### ideia

Uma pessoa, à noite, está diante da porta de vidro de um prédio com a chave na mão, mas a fechadura virou uma tampa lisa. Atrás do vidro, na sala iluminada, as coisas dela continuam nas prateleiras.

> Encerrada a conta, o usuário não terá mais acesso à conta, nem aos dados associados, nem ao Conteúdo Virtual, incluindo moeda do jogo, e a consequência é a perda definitiva sem reembolso quando o senhorio entende que havia motivo (p. 155)

### alt

Uma pessoa com a chave na mão diante de uma porta sem fechadura, vendo as próprias coisas do outro lado do vidro.

### producao

Ilustração editorial em gravura a nanquim, traço fino e hachura discreta, sobre papel creme (#faf6ef), com fundo opaco. Uma só cor além do preto, o azul Klein chapado (#002fa7). O azul marca só as coisas dela atrás do vidro, um controle de jogo, um álbum de fotos e uma caixa de compras, e nada mais. Estruturas escondidas em linhas tracejadas cinza (#615953). Nenhuma letra, número, logotipo, marca, interface real ou personagem conhecido. Telas mostram só ícones e linhas. Pessoas comuns, de idades e corpos variados, sem rosto detalhado. Formato 4:3, 1200 por 900 pixels, muito espaço livre, nada colado às bordas. Arquivo WebP de até 250 KB. Siga o traço das imagens de referência anexas, familia-produtividade-gig-economy.webp e parte-o-desenho.webp. Cena. Uma pessoa diante da porta de vidro de um prédio, à noite, com a chave na mão. A chave não entra, porque a fechadura foi trocada por uma tampa lisa. Através do vidro, na sala iluminada, as coisas dela continuam nas prateleiras, um controle de jogo, um álbum de fotos e uma caixa de compras. Evitar. Arrombamento, polícia, alarme, qualquer sinal de crime. A armadura do site não aparece.

### procedencia

Gerada com o gerador de imagens do Canva pelo Claude, em 17/11/2026, a partir do campo producao desta peça, das gravuras familia-produtividade-gig-economy e parte-o-desenho. Conferida pelo Claude contra a ideia da peça e publicada por ordem do autor.

### estado

publicada

## porta-mudou

### pagina

Página inicial, cartão O que comprei mudou, no alto, na largura do cartão. Decorativa, sem legenda e com texto alternativo vazio no site.

### formato

4 x 3

### prioridade

A

### ideia

Uma pessoa segura uma luminária de mesa que continua igual por fora, mas mal acende. Na parede, a sombra da luz antiga é grande e a de agora é pequena, ao lado da caixa aberta em que ela veio.

> A promessa de distinção permanece nominalmente na conta, mas deixa de encontrar, no mundo do jogo, o encaixe que conferia valor ao investimento de tempo, dinheiro e atenção. (p. 104)

### alt

Uma pessoa segura uma luminária que continua igual por fora, mas acende muito menos do que acendia quando foi comprada.

### producao

Ilustração editorial em gravura a nanquim, traço fino e hachura discreta, sobre papel creme (#faf6ef), com fundo opaco. Uma só cor além do preto, o azul Klein chapado (#002fa7). O azul marca só a luz, a antiga no halo grande da parede e a fraca na lâmpada, e nada mais. Estruturas escondidas em linhas tracejadas cinza (#615953). Nenhuma letra, número, logotipo, marca, interface real ou personagem conhecido. Telas mostram só ícones e linhas. Pessoas comuns, de idades e corpos variados, sem rosto detalhado. Formato 4:3, 1200 por 900 pixels, muito espaço livre, nada colado às bordas. Arquivo WebP de até 250 KB. Siga o traço das imagens de referência anexas, familia-produtividade-gig-economy.webp e parte-o-desenho.webp. Cena. Uma pessoa segura um objeto que comprou, uma luminária de mesa. A luminária continua igual por fora, mas a lâmpada, que acendia forte, agora mal acende. Ao lado, a caixa aberta em que ela veio. Na parede, o halo da luz antiga, grande, e o da luz de agora, pequeno. Evitar. Quebra visível. O objeto continua inteiro, e o que mudou foi o que ele faz. A armadura do site não aparece.

### procedencia

Gerada com o gerador de imagens do Canva pelo Claude, em 17/11/2026, a partir do campo producao desta peça, das gravuras familia-produtividade-gig-economy e parte-o-desenho. Conferida pelo Claude contra a ideia da peça e publicada por ordem do autor.

### estado

publicada

## porta-empurrado

### pagina

Página inicial, cartão Fui empurrado a pagar, no alto, na largura do cartão. Decorativa, sem legenda e com texto alternativo vazio no site.

### formato

4 x 3

### prioridade

A

### ideia

Uma pessoa está numa esteira rolante que termina num caixa, cercada de relógios e setas que apontam para ele. Ela tenta andar para trás e não sai do lugar, enquanto ao lado uma escada comum e vazia leva para fora.

> Ela tende a emergir como programa de funcionamento, isto é, como articulação entre múltiplos mecanismos que comprimem tempo de reflexão, reorganizam expectativa, aumentam custo de saída, dificultam reversão e tornam a fruição progressivamente dependente do próprio ambiente que a governa. (p. 670)

### alt

Uma pessoa numa esteira rolante que só leva ao caixa, cercada de relógios e setas, enquanto a saída fica de lado.

### producao

Ilustração editorial em gravura a nanquim, traço fino e hachura discreta, sobre papel creme (#faf6ef), com fundo opaco. Uma só cor além do preto, o azul Klein chapado (#002fa7). O azul marca só o cartão de pagamento na mão da pessoa, e nada mais. Estruturas escondidas em linhas tracejadas cinza (#615953). Nenhuma letra, número, logotipo, marca, interface real ou personagem conhecido. Telas mostram só ícones e linhas. Pessoas comuns, de idades e corpos variados, sem rosto detalhado. Formato 4:3, 1200 por 900 pixels, muito espaço livre, nada colado às bordas. Arquivo WebP de até 250 KB. Siga o traço das imagens de referência anexas, familia-produtividade-gig-economy.webp e parte-o-desenho.webp. Cena. Uma pessoa sobre uma esteira rolante de aeroporto que termina num caixa. Ela está virada de costas para o caixa, com o corpo inclinado e o pé de trás fazendo força, tentando andar no sentido contrário ao da esteira, e mesmo assim a esteira a leva para o caixa. O esforço dela tem de ser visível. Nas paredes da esteira, relógios correndo e setas grandes, todas apontando para o caixa. Ao lado da esteira, fora dela, uma escada comum, vazia, que leva para fora. Evitar. Vendedor empurrando a pessoa, letras ou preços nas placas. A armadura do site não aparece.

### procedencia

Gerada com o gerador de imagens do Canva pelo Claude, em 17/11/2026, a partir do campo producao desta peça, das gravuras familia-produtividade-gig-economy e parte-o-desenho. Conferida pelo Claude contra a ideia da peça e publicada por ordem do autor.

### estado

publicada

## porta-sair

### pagina

Página inicial, cartão Quero sair e levar o que é meu, no alto, na largura do cartão. Decorativa, sem legenda e com texto alternativo vazio no site.

### formato

4 x 3

### prioridade

A

### ideia

Uma pessoa está na porta de um apartamento com uma mala pequena, pronta para se mudar. Tudo o que ela juntou ficou dentro, preso ao chão, os livros, as fotos com amigos, os troféus e a mesa onde recebia gente.

> Sair significa abandonar histórico, reputação, biblioteca, itens, progressão, investimentos afetivos, redes de sociabilidade e, em certos casos, a própria capacidade de participar de comunidades que se organizam dentro daquele ecossistema. (p. 217)

### alt

Uma pessoa sai de casa com uma mala pequena, e tudo o que construiu lá dentro fica preso ao chão.

### producao

Ilustração editorial em gravura a nanquim, traço fino e hachura discreta, sobre papel creme (#faf6ef), com fundo opaco. Uma só cor além do preto, o azul Klein chapado (#002fa7). O azul marca só as coisas que ficam presas lá dentro, e nada mais. Estruturas escondidas em linhas tracejadas cinza (#615953). Nenhuma letra, número, logotipo, marca, interface real ou personagem conhecido. Telas mostram só ícones e linhas. Pessoas comuns, de idades e corpos variados, sem rosto detalhado. Formato 4:3, 1200 por 900 pixels, muito espaço livre, nada colado às bordas. Arquivo WebP de até 250 KB. Siga o traço das imagens de referência anexas, familia-produtividade-gig-economy.webp e parte-o-desenho.webp. Cena. Uma pessoa na porta de um apartamento, de mala pequena na mão, pronta para se mudar. Tudo o que ela juntou ficou dentro, preso ao chão por parafusos visíveis, os livros, as fotos com amigos, os troféus e a mesa onde recebia gente. Pela janela, um vizinho acena. Evitar. Despejo, oficial de justiça, briga. A armadura do site não aparece.

### procedencia

Gerada com o gerador de imagens do Canva pelo Claude, em 17/11/2026, a partir do campo producao desta peça, das gravuras familia-produtividade-gig-economy e parte-o-desenho. Conferida pelo Claude contra a ideia da peça e publicada por ordem do autor.

### estado

publicada

## porta-decide

### pagina

Página inicial, cartão A plataforma decide sobre mim sem explicar, no alto, na largura do cartão. Decorativa, sem legenda e com texto alternativo vazio no site.

### formato

4 x 3

### prioridade

A

### ideia

Um guichê de vidro fosco, sem ninguém visível do outro lado, entrega folhas carimbadas pela fresta. Atrás de quem recebe a sua, a fila traz um entregador de capacete, uma vendedora com uma caixa e alguém com o celular.

> A alteração de regra, o rebaixamento de alcance ou a suspensão sequer se transformam em objeto verificável e disputável no próprio sistema. (p. 381)

### alt

Um guichê de vidro fosco entrega folhas carimbadas a uma fila de pessoas, sem ninguém visível do outro lado.

### producao

Ilustração editorial em gravura a nanquim, traço fino e hachura discreta, sobre papel creme (#faf6ef), com fundo opaco. Uma só cor além do preto, o azul Klein chapado (#002fa7). O azul marca só as folhas carimbadas, e nada mais. Estruturas escondidas em linhas tracejadas cinza (#615953). Nenhuma letra, número, logotipo, marca, interface real ou personagem conhecido. Telas mostram só ícones e linhas. Pessoas comuns, de idades e corpos variados, sem rosto detalhado. Formato 4:3, 1200 por 900 pixels, muito espaço livre, nada colado às bordas. Arquivo WebP de até 250 KB. Siga o traço das imagens de referência anexas, familia-produtividade-gig-economy.webp e parte-o-desenho.webp. Cena. Um guichê de vidro fosco, sem rosto do outro lado. Pela fresta sai uma folha carimbada que cai na mão de uma pessoa. Atrás dela, uma fila com um entregador de capacete, uma vendedora com uma caixa e alguém com o celular, cada um com a sua folha carimbada. Evitar. Letras no carimbo ou nas folhas, bandeira, brasão. A armadura do site não aparece.

### procedencia

Gerada com o gerador de imagens do Canva pelo Claude, em 17/11/2026, a partir do campo producao desta peça, das gravuras familia-produtividade-gig-economy e parte-o-desenho. Conferida pelo Claude contra a ideia da peça e publicada por ordem do autor.

### estado

publicada

## porta-confiei

### pagina

Página inicial, cartão Confiei no que a plataforma me mostrou, no alto, na largura do cartão. Decorativa, sem legenda e com texto alternativo vazio no site. Porta acrescentada em 02/12/2026, por ordem do autor.

### formato

4 x 3

### prioridade

A

### ideia

À porta de um café, uma pessoa olha do celular para quem acabou de chegar. Do celular sai o cartão do perfil, com foto e selo de verificado, e quem chegou não se parece com a foto. Acima do cartão, em tracejado, a câmera e a lupa da conferência que o selo promete.

> Em plataformas, a confiança não é subproduto espontâneo da boa execução do serviço. Frequentemente, ela é produzida, calibrada e mantida por desenho. (p. 781)

### alt

Uma pessoa olha do perfil verificado no celular para alguém que acabou de chegar e não se parece com a foto.

### producao

Pedido feito ao ChatGPT em dois prompts, um para a versão clara e outro para a escura, guardados na íntegra em `estrutura/pedidos-ilustracoes/porta-confiei.md`. Cada prompt exige a leitura de pelo menos dez gravuras do site antes do desenho, com prova de leitura. Cena. Calçada em frente a um café, de dia. À esquerda, a mulher de cabelo cacheado das outras portas, de mochila, olha do celular para quem chegou, com a mão livre recuada. Do celular sai, ampliado, o cartão do perfil, com a foto de uma pessoa adulta jovem de cabelo curto e escuro e o selo de verificado em azul. À direita, quem chegou, mais velha, de cabelo grisalho e comprido e óculos redondos, acena. Acima do cartão, em tracejado cinza, a câmera e a lupa da conferência, ligadas ao selo por uma linha tracejada. A diferença entre a foto e quem chegou está na forma, para sobreviver à inversão de tons. A versão escura guarda o tom real do cabelo nas duas cabeças, para não trocar as idades.

### procedencia

Gerada pelo autor no ChatGPT a partir dos dois prompts de `estrutura/pedidos-ilustracoes/porta-confiei.md` e entregue na conversa em 03/12/2026, nas duas versões, em 1448 por 1086 pixels. A escura foi feita pelo ChatGPT sobre a clara e guarda a mesma geometria, conferida pelo Claude borda a borda. Reduzida pelo Claude a 1200 por 900, em WebP de 138 KB a clara e 165 KB a escura. Como nas outras portas, a escura recebe na exibição o filtro do negativo parcial. Conferida pelo Claude contra o critério de aceite e publicada em 03/12/2026. A foto do cartão saiu com um rapaz e quem chegou saiu mulher, diferença de gênero que o pedido não trazia, apontada ao autor.

### estado

publicada

## porta-comum

### pagina

Página inicial, cartão Provar e reclamar, no alto, na largura do cartão. Decorativa, sem legenda e com texto alternativo vazio no site.

### formato

4 x 3

### prioridade

A

### ideia

Duas mãos fecham um envelope sobre uma mesa de cozinha cheia de prints impressos, o celular e um caderno de anotações. Pela janela, ao fundo, aparece um prédio público comum.

> Quanto mais dependente da governança interna for a reconstrução do conflito, menos razoável será exigir do consumidor demonstração minuciosa de fatos cujo suporte documental e técnico jamais esteve sob seu alcance. (p. 736)

### alt

Mãos fecham um envelope sobre uma mesa cheia de prints e anotações.

### producao

Ilustração editorial em gravura a nanquim, traço fino e hachura discreta, sobre papel creme (#faf6ef), com fundo opaco. Uma só cor além do preto, o azul Klein chapado (#002fa7). O azul marca só o envelope, e nada mais. Estruturas escondidas em linhas tracejadas cinza (#615953). Nenhuma letra, número, logotipo, marca, interface real ou personagem conhecido. Telas mostram só ícones e linhas. Pessoas comuns, de idades e corpos variados, sem rosto detalhado. Formato 4:3, 1200 por 900 pixels, muito espaço livre, nada colado às bordas. Arquivo WebP de até 250 KB. Siga o traço das imagens de referência anexas, familia-produtividade-gig-economy.webp e parte-o-desenho.webp. Cena. Uma mesa de cozinha com prints impressos, o celular, um caderno de anotações e um envelope sendo fechado por duas mãos. Ao fundo, pela janela, um prédio público comum. Evitar. Letras nos prints, no caderno ou no envelope, tribunal, martelo. A armadura do site não aparece.

### procedencia

Gerada com o gerador de imagens do Canva pelo Claude, em 17/11/2026, a partir do campo producao desta peça, das gravuras familia-produtividade-gig-economy e parte-o-desenho. Conferida pelo Claude contra a ideia da peça e publicada por ordem do autor.

### estado

publicada

## problema-conta-bloqueada

### pagina

Aconteceu comigo, em problemas/conta-bloqueada/, logo depois do título, na largura da coluna de texto.

### formato

16 x 9

### prioridade

A

### ideia

Um homem sentado na beira da cama olha o celular, onde um cadeado cobre a grade do inventário e a armadura aparece pequena atrás dele. Na estante acima da cama, no lugar das armaduras que ele comprou, sobraram só os contornos.

> Se a conta é encerrada, perde-se acesso não apenas ao “jogo”, mas ao conjunto de dados e conteúdos virtuais que estruturavam a experiência, além de se afirmar ausência de reembolso em hipóteses de justa causa (p. 375)

### alt

Um homem sentado na cama olha o celular com um cadeado sobre o inventário, abaixo de uma estante onde só restam os contornos das armaduras.

### legenda

Com a conta, vai junto tudo o que estava nela.

### producao

Pedido da remessa B1, imagem 1 de 5, guardado na íntegra em `estrutura/pedidos-ilustracoes/remessa-b1.md`, com a abertura de leitura obrigatória das dez gravuras, a folha da armadura e o bloco de estilo da série. O azul fica no que o pedido indica. Só a armadura pequena na tela, atrás do cadeado. O tracejado também. Os contornos das armaduras que sumiram da estante.

### procedencia

Gerada pelo Claude com o gerador de imagens do ChatGPT, da OpenAI, na conta do autor e pelo Chrome dele, em 07/12/2026, a partir do pedido da remessa B1. Aceita a primeira geração. Conferida pelo Claude contra o critério de aceite. O PNG de 1672 por 941 foi reduzido a 1600 por 900, em WebP de 123 KB, e a versão escura, de 103 KB, saiu do negativo calculado, com o filtro do negativo parcial na exibição. Publicada em 07/12/2026, por ordem do autor.

### estado

publicada

## problema-presente-retirado

### pagina

Aconteceu comigo, em problemas/presente-retirado/, logo depois do título, na largura da coluna de texto.

### formato

16 x 9

### prioridade

A

### ideia

Num sofá, um rapaz entrega a uma moça uma caixa de presente entreaberta, com a armadura aparecendo pela abertura. De fora do quadro, uma mão grande puxa a fita de volta e já desfaz o laço, e os dois ainda não perceberam.

> O gifting integrava a arquitetura ordinária do serviço. A confiança do consumidor na licitude da circulação de conteúdo virtual por esse canal não era capricho subjetivo. Era confiança produzida pela própria plataforma e apoiada em funcionalidade oficialmente oferecida (p. 610)

### alt

Um rapaz entrega a uma moça, no sofá, um presente com a armadura dentro, e uma mão de fora do quadro puxa a fita de volta.

### legenda

O presente veio pela função que a própria plataforma oferecia.

### producao

Pedido da remessa B1, imagem 2 de 5, guardado na íntegra em `estrutura/pedidos-ilustracoes/remessa-b1.md`, com a abertura de leitura obrigatória das dez gravuras, a folha da armadura e o bloco de estilo da série. O azul fica no que o pedido indica. Só a armadura que aparece pela abertura do embrulho. Sem tracejado.

### procedencia

Gerada pelo Claude com o gerador de imagens do ChatGPT, da OpenAI, na conta do autor e pelo Chrome dele, em 07/12/2026, a partir do pedido da remessa B1. A primeira saiu com a moça de cabelo cacheado preso, parecida com a figura que não entra na série, e a segunda fechou o quadro e pôs risquinhos de susto em volta das cabeças. Aceita a terceira, que volta ao plano aberto, com a moça de cabelo liso. Conferida pelo Claude contra o critério de aceite. O PNG de 1672 por 941 foi reduzido a 1600 por 900, em WebP de 216 KB, e a versão escura, de 185 KB, saiu do negativo calculado, com o filtro do negativo parcial na exibição. Publicada em 07/12/2026, por ordem do autor.

### estado

publicada

## problema-jogo-encerrado

### pagina

Aconteceu comigo, em problemas/jogo-encerrado/, logo depois do título, na largura da coluna de texto.

### formato

16 x 9

### prioridade

A

### ideia

No portão de um parque de diversões, um funcionário passa a corrente com cadeado, e os brinquedos atrás dele estão cobertos por lonas. Do lado de fora, uma mulher segura num cabide a armadura que só servia lá dentro.

> Quando o serviço apresenta indisponibilidade, não é apenas o acesso que falha, mas o próprio conteúdo virtual perde utilidade imediata, porque o ambiente que o torna fruível deixa de operar. (p. 409)

### alt

Um funcionário acorrenta o portão de um parque de brinquedos cobertos, e do lado de fora uma mulher segura a armadura num cabide.

### legenda

Quando o ambiente fecha, o que você comprou perde o uso.

### producao

Pedido da remessa B1, imagem 3 de 5, guardado na íntegra em `estrutura/pedidos-ilustracoes/remessa-b1.md`, com a abertura de leitura obrigatória das dez gravuras, a folha da armadura e o bloco de estilo da série. O azul fica no que o pedido indica. Só a armadura no cabide. Sem tracejado.

### procedencia

Gerada pelo Claude com o gerador de imagens do ChatGPT, da OpenAI, na conta do autor e pelo Chrome dele, em 07/12/2026, a partir do pedido da remessa B1. Aceita a primeira geração. A mulher encosta na borda esquerda. Conferida pelo Claude contra o critério de aceite. O PNG de 1672 por 941 foi reduzido a 1600 por 900, em WebP de 242 KB, e a versão escura, de 232 KB, saiu do negativo calculado, com o filtro do negativo parcial na exibição. Publicada em 07/12/2026, por ordem do autor.

### estado

publicada

## problema-item-alterado

### pagina

Aconteceu comigo, em problemas/item-alterado/, logo depois do título, na largura da coluna de texto.

### formato

16 x 9

### prioridade

A

### ideia

Numa sala, a armadura está num pedestal junto à parede. Por uma portinhola embutida na parede entra uma mão de fora que lixa os detalhes dela, e o pó azul cai no chão. A dona olha o celular, que mostra só o sinal de atualização.

> A permanência do item, da funcionalidade, da conta, do acesso ou da feature não neutraliza, por si, o esvaziamento da experiência se o papel concreto do objeto for degradado, desviado ou tornado substancialmente diverso daquele que justificou a aquisição. (p. 730)

### alt

Por uma portinhola na parede, uma mão lixa a armadura num pedestal, enquanto a dona olha no celular o sinal de atualização.

### legenda

O item continua lá, e a atualização gasta o que ele tinha.

### producao

Pedido da remessa B2, imagem 1 de 7, guardado na íntegra em `estrutura/pedidos-ilustracoes/remessa-b2.md`, com a abertura de leitura obrigatória das dez gravuras, a folha da armadura e o bloco de estilo da série. O azul fica no que o pedido indica. A armadura e o pó que cai dela. O tracejado também. A portinhola e o canal escondido dentro da parede por onde o braço entra.

### procedencia

Gerada pelo Claude com o gerador de imagens do ChatGPT, da OpenAI, na conta do autor e pelo Chrome dele, em 07/12/2026, a partir do pedido da remessa B2. Aceita a primeira geração. Conferida pelo Claude contra o critério de aceite. O PNG de 1672 por 941 foi reduzido a 1600 por 900, em WebP de 224 KB, e a versão escura, de 190 KB, saiu do negativo calculado, com o filtro do negativo parcial na exibição. Publicada em 07/12/2026, por ordem do autor.

### estado

publicada

## problema-servico-piorou

### pagina

Aconteceu comigo, em problemas/servico-piorou/, logo depois do título, na largura da coluna de texto.

### formato

16 x 9

### prioridade

A

### ideia

Um restaurante em dois quadros, com o mesmo homem e a mesma mesa. No primeiro o prato vem cheio, e no segundo vem quase só a louça, com o contorno da porção antiga em volta da porção mínima.

> A redução raramente aparece como corte explícito de “aulas”, mas pode se manifestar como perda de alcance, rebaixamento persistente de performance, restrição cumulativa de funcionalidades, compressão de limites, reordenação de visibilidade ou alterações estruturais que elevam o custo de fruir a mesma utilidade. A lógica é a mesma. Mantêm-se o rótulo e o preço, e rebaixa-se a entrega de valor. (p. 480)

### alt

Dois quadros com o mesmo homem à mesa de um restaurante, primeiro com o prato cheio e depois com quase nada no prato.

### legenda

O preço ficou o mesmo, e o prato encolheu.

### producao

Pedido da remessa B2, imagem 2 de 7, guardado na íntegra em `estrutura/pedidos-ilustracoes/remessa-b2.md`, com a abertura de leitura obrigatória das dez gravuras, a folha da armadura e o bloco de estilo da série. O azul fica no que o pedido indica. A comida nos dois pratos. O tracejado também. No prato da direita, o contorno da porção antiga em volta da porção mínima.

### procedencia

Gerada pelo Claude com o gerador de imagens do ChatGPT, da OpenAI, na conta do autor e pelo Chrome dele, em 07/12/2026, a partir do pedido da remessa B2. Aceita a primeira geração. Conferida pelo Claude contra o critério de aceite. O PNG de 1672 por 941 foi reduzido a 1600 por 900, em WebP de 210 KB, e a versão escura, de 178 KB, saiu do negativo calculado, com o filtro do negativo parcial na exibição. Publicada em 07/12/2026, por ordem do autor.

### estado

publicada

## problema-so-licenca

### pagina

Aconteceu comigo, em problemas/so-licenca/, logo depois do título, na largura da coluna de texto.

### formato

16 x 9

### prioridade

A

### ideia

Numa vitrine, uma pessoa veste a armadura e segura o elmo. Uma mão de fora prende nela, por um barbante, uma etiqueta de papel sem nada escrito.

> O resultado é uma desigualdade objetiva de decodificação e de agência, porque o consumidor decide sob a gramática do “comprar”, mas a fruição se realiza sob a gramática da “licença revogável” associada à conta (p. 401-402)

### alt

Uma pessoa de armadura numa vitrine recebe de uma mão de fora uma etiqueta de papel em branco, presa por um barbante.

### legenda

Você comprou, e a empresa prende na compra uma etiqueta de licença.

### producao

Pedido da remessa B2, imagem 3 de 7, guardado na íntegra em `estrutura/pedidos-ilustracoes/remessa-b2.md`, com a abertura de leitura obrigatória das dez gravuras, a folha da armadura e o bloco de estilo da série. O azul fica no que o pedido indica. A armadura. O tracejado também. O barbante, da etiqueta até fora do quadro.

### procedencia

Gerada pelo Claude com o gerador de imagens do ChatGPT, da OpenAI, na conta do autor e pelo Chrome dele, em 07/12/2026, a partir do pedido da remessa B2. Aceita a primeira geração. Há um elmo branco de enfeite na vitrine, a nanquim. Conferida pelo Claude contra o critério de aceite. O PNG de 1672 por 941 foi reduzido a 1600 por 900, em WebP de 189 KB, e a versão escura, de 162 KB, saiu do negativo calculado, com o filtro do negativo parcial na exibição. Publicada em 07/12/2026, por ordem do autor.

### estado

publicada

## problema-exclusivo-voltou

### pagina

Aconteceu comigo, em problemas/exclusivo-voltou/, logo depois do título, na largura da coluna de texto.

### formato

16 x 9

### prioridade

A

### ideia

Dois quadros com a mesma mulher diante da mesma loja. No primeiro ela leva nos braços, sob uma redoma, a única armadura à venda. No segundo, cópias da mesma armadura se amontoam numa cesta de promoção.

> Se, passado um período, o mesmo item reaparece em loja alternativa, em moeda especial, em promoção agressiva ou por preço significativamente inferior, e se a limitação temporal da exclusividade não foi informada de modo adequado e compreensível no momento da aquisição, ocorre reconfiguração retroativa do valor entregue, com frustração de expectativa legítima e violação de transparência. (p. 214)

### alt

Uma mulher leva uma armadura sob uma redoma e, no quadro ao lado, vê cópias da mesma armadura amontoadas numa cesta de promoção.

### legenda

O que foi vendido como raro voltou à vitrine, aos montes.

### producao

Pedido da remessa B2, imagem 4 de 7, guardado na íntegra em `estrutura/pedidos-ilustracoes/remessa-b2.md`, com a abertura de leitura obrigatória das dez gravuras, a folha da armadura e o bloco de estilo da série. O azul fica no que o pedido indica. Todas as armaduras, a da redoma e as da cesta. Sem tracejado.

### procedencia

Gerada pelo Claude com o gerador de imagens do ChatGPT, da OpenAI, na conta do autor e pelo Chrome dele, em 07/12/2026, a partir do pedido da remessa B2. A primeira saiu com a mulher de coque cacheado, brinco e bolsa, a grade da cesta em azul e risquinhos sobre a cesta. Aceita a segunda, com a mulher de cabelo liso e curto e a cesta a nanquim. Conferida pelo Claude contra o critério de aceite. O PNG de 1672 por 941 foi reduzido a 1600 por 900, em WebP de 242 KB, e a versão escura, de 207 KB, saiu do negativo calculado, com o filtro do negativo parcial na exibição. Publicada em 07/12/2026, por ordem do autor.

### estado

publicada

## problema-moeda

### pagina

Aconteceu comigo, em problemas/moeda/, logo depois do título, na largura da coluna de texto.

### formato

16 x 9

### prioridade

A

### ideia

Um rapaz de boné estende a mão com moedas para um balcão que sobe devagar sobre um macaco hidráulico desenhado em tracejado. A armadura, no alto do balcão, fica cada vez mais longe.

> Trata-se de uma apropriação da posição de formador de preços sem os contrapesos que a legitimam, pois a saída é onerosa, a comparação externa é artificialmente dificultada (potencialmente impossibilitada) e o valor do objeto depende de parâmetros controlados unilateralmente pelo próprio fornecedor. (p. 179)

### alt

Um rapaz estende moedas para um balcão que sobe sobre um macaco hidráulico, com a armadura no alto cada vez mais longe.

### legenda

A mesma moeda alcança cada vez menos.

### producao

Pedido da remessa B2, imagem 5 de 7, guardado na íntegra em `estrutura/pedidos-ilustracoes/remessa-b2.md`, com a abertura de leitura obrigatória das dez gravuras, a folha da armadura e o bloco de estilo da série. O azul fica no que o pedido indica. As moedas e a armadura. O tracejado também. O macaco hidráulico embaixo do balcão e o contorno das posições antigas dele.

### procedencia

Gerada pelo Claude com o gerador de imagens do ChatGPT, da OpenAI, na conta do autor e pelo Chrome dele, em 07/12/2026, a partir do pedido da remessa B2. Aceita a primeira geração. Conferida pelo Claude contra o critério de aceite. O PNG de 1672 por 941 foi reduzido a 1600 por 900, em WebP de 204 KB, e a versão escura, de 169 KB, saiu do negativo calculado, com o filtro do negativo parcial na exibição. Publicada em 07/12/2026, por ordem do autor.

### estado

publicada

## problema-promessa

### pagina

Aconteceu comigo, em problemas/promessa/, logo depois do título, na largura da coluna de texto.

### formato

16 x 9

### prioridade

A

### ideia

Diante de uma caixa de entrega aberta, uma moça segura numa mão a tampa, com o desenho de uma armadura grandiosa, e na outra a armadura menor e mais simples que veio dentro.

> O dever de fornecimento correspondente é o de assegurar correspondência entre promessa, valor anunciado, custos ocultados e experiência efetivamente disponibilizada sob mutabilidade administrada. (p. 745)

### alt

Uma moça compara a tampa da caixa, com o desenho de uma armadura grandiosa, com a armadura pequena e simples que veio dentro.

### legenda

O que veio na caixa é menor que o desenho da tampa.

### producao

Pedido da remessa B2, imagem 6 de 7, guardado na íntegra em `estrutura/pedidos-ilustracoes/remessa-b2.md`, com a abertura de leitura obrigatória das dez gravuras, a folha da armadura e o bloco de estilo da série. O azul fica no que o pedido indica. As duas armaduras, a da tampa e a que veio dentro. Sem tracejado.

### procedencia

Gerada pelo Claude com o gerador de imagens do ChatGPT, da OpenAI, na conta do autor e pelo Chrome dele, em 07/12/2026, a partir do pedido da remessa B2. Aceita a primeira geração. A moça tem o rabo de cavalo que o pedido indica e um brinco pequeno. Conferida pelo Claude contra o critério de aceite. O PNG de 1672 por 941 foi reduzido a 1600 por 900, em WebP de 235 KB, e a versão escura, de 217 KB, saiu do negativo calculado, com o filtro do negativo parcial na exibição. Publicada em 07/12/2026, por ordem do autor.

### estado

publicada

## problema-programa-no-aparelho

### pagina

Aconteceu comigo, em problemas/programa-no-aparelho/, logo depois do título, na largura da coluna de texto.

### formato

16 x 9

### prioridade

A

### ideia

Um rapaz abre a lateral do computador e encontra, entre as peças, um pequeno vigia de capacete instalado no fundo, com linhas finas que saem do binóculo para várias partes da máquina.

> O que está em jogo é a redefinição das fronteiras materiais de soberania do usuário sobre seu próprio equipamento. (p. 521)

### alt

Um rapaz abre o gabinete do computador e encontra lá dentro, entre as peças, um pequeno vigia de capacete com um binóculo.

### legenda

O programa do serviço se instala dentro do seu aparelho.

### producao

Pedido da remessa B2, imagem 7 de 7, guardado na íntegra em `estrutura/pedidos-ilustracoes/remessa-b2.md`, com a abertura de leitura obrigatória das dez gravuras, a folha da armadura e o bloco de estilo da série. O azul fica no que o pedido indica. O vigia. O tracejado também. Linhas finas que saem do binóculo do vigia para várias partes do computador, como o olhar dele.

### procedencia

Gerada pelo Claude com o gerador de imagens do ChatGPT, da OpenAI, na conta do autor e pelo Chrome dele, em 07/12/2026, a partir do pedido da remessa B2. Aceita a primeira geração. Conferida pelo Claude contra o critério de aceite. O PNG de 1672 por 941 foi reduzido a 1600 por 900, em WebP de 241 KB, e a versão escura, de 242 KB, saiu do negativo calculado, com o filtro do negativo parcial na exibição. Publicada em 07/12/2026, por ordem do autor.

### estado

publicada

## problema-sorteio

### pagina

Aconteceu comigo, em problemas/sorteio/, logo depois do título, na largura da coluna de texto.

### formato

16 x 9

### prioridade

A

### ideia

Uma mulher de cabelo curto, com uma moeda na mão, está diante de uma parede de caixas fechadas e iguais. Uma caixa aberta no chão mostra pouca coisa, e por trás da parede, em tracejado, engrenagens e trilhos decidem qual caixa guarda a armadura.

> Diferentemente de uma fase do jogo, cujas regras existem para que o jogador possa, em tese, vencê-las, o jogo embutido na relação de consumo é desenhado e arbitrado pelo próprio fornecedor, que define as probabilidades, fixa a unidade de conta, recalibra o câmbio interno e estabelece os prazos, reservando-se sistematicamente a posição da banca. (p. 449)

### alt

Uma mulher com uma moeda na mão olha uma parede de caixas iguais, atrás da qual engrenagens tracejadas levam a armadura a uma só caixa.

### legenda

Quem decide o que sai da caixa é quem a vende.

### producao

Pedido da remessa B3, imagem 1 de 6, guardado na íntegra em `estrutura/pedidos-ilustracoes/remessa-b3.md`, com a abertura de leitura obrigatória das dez gravuras, a folha da armadura e o bloco de estilo da série. O azul fica no que o pedido indica. Só a armadura escondida atrás da parede. O tracejado também. O mecanismo de engrenagens e trilhos atrás da parede.

### procedencia

Gerada pelo Claude com o gerador de imagens do ChatGPT, da OpenAI, na conta do autor e pelo Chrome dele, em 07/12/2026, a partir do pedido da remessa B3. A primeira saiu com a mulher de coque cacheado, brinco e bolsa. Aceita a segunda, com a mulher de cabelo liso e curto. Conferida pelo Claude contra o critério de aceite. O PNG de 1672 por 941 foi reduzido a 1600 por 900, em WebP de 210 KB, e a versão escura, de 180 KB, saiu do negativo calculado, com o filtro do negativo parcial na exibição. Publicada em 07/12/2026, por ordem do autor.

### estado

publicada

## problema-pressa

### pagina

Aconteceu comigo, em problemas/pressa/, logo depois do título, na largura da coluna de texto.

### formato

16 x 9

### prioridade

A

### ideia

Um homem de terno corre para uma porta de enrolar que desce, sob um grande relógio de parede, com a armadura na vitrine atrás da porta.

> A primeira família dessas técnicas é a da escassez artificial e da urgência fabricada. Seu mecanismo é conhecido. Janelas curtas, rotação acelerada de ofertas, contadores regressivos, “edições limitadas”, eventos efêmeros e benefícios temporários são usados para deslocar a decisão do campo da comparação racional para o da resposta reativa. (p. 670)

### alt

Um homem corre para uma porta de enrolar que está descendo sob um relógio de parede, com a armadura na vitrine.

### legenda

A porta que desce não deixa tempo para comparar.

### producao

Pedido da remessa B3, imagem 2 de 6, guardado na íntegra em `estrutura/pedidos-ilustracoes/remessa-b3.md`, com a abertura de leitura obrigatória das dez gravuras, a folha da armadura e o bloco de estilo da série. O azul fica no que o pedido indica. A armadura. O tracejado também. A corrente que puxa a porta, até fora do quadro.

### procedencia

Gerada pelo Claude com o gerador de imagens do ChatGPT, da OpenAI, na conta do autor e pelo Chrome dele, em 07/12/2026, a partir do pedido da remessa B3. Aceita a primeira geração. Conferida pelo Claude contra o critério de aceite. O PNG de 1672 por 941 foi reduzido a 1600 por 900, em WebP de 235 KB, e a versão escura, de 214 KB, saiu do negativo calculado, com o filtro do negativo parcial na exibição. Publicada em 07/12/2026, por ordem do autor.

### estado

publicada

## problema-regras-escondidas

### pagina

Aconteceu comigo, em problemas/regras-escondidas/, logo depois do título, na largura da coluna de texto.

### formato

16 x 9

### prioridade

A

### ideia

Um corte de terreno em camadas de papel, como num livro de geologia. Na superfície uma mulher caminha tranquila, e lá no fundo fica uma única folha azul, a cláusula que pesou, ligada ao pé dela por um fio tracejado. Uma pá está encostada na árvore, lá em cima.

> O ponto decisivo, portanto, não está em provar que “o texto estava lá”, mas em aferir se o sentido juridicamente relevante era cognoscível em termos reais. (p. 601)

### alt

Uma mulher caminha sobre um terreno feito de camadas de papel, e bem no fundo delas está enterrada uma única folha azul.

### legenda

A cláusula que pesou ficou enterrada sob camadas de texto.

### producao

Pedido da remessa B3, imagem 3 de 6, guardado na íntegra em `estrutura/pedidos-ilustracoes/remessa-b3.md`, com a abertura de leitura obrigatória das dez gravuras, a folha da armadura e o bloco de estilo da série. O azul fica no que o pedido indica. A folha enterrada. O tracejado também. O fio que liga a folha ao pé da senhora.

### procedencia

Gerada pelo Claude com o gerador de imagens do ChatGPT, da OpenAI, na conta do autor e pelo Chrome dele, em 07/12/2026, a partir do pedido da remessa B3. Aceita a primeira geração. Conferida pelo Claude contra o critério de aceite. O PNG de 1672 por 941 foi reduzido a 1600 por 900, em WebP de 244 KB, e a versão escura, de 242 KB, saiu do negativo calculado, com o filtro do negativo parcial na exibição. Publicada em 07/12/2026, por ordem do autor.

### estado

publicada

## problema-crianca

### pagina

Aconteceu comigo, em problemas/crianca/, logo depois do título, na largura da coluna de texto.

### formato

16 x 9

### prioridade

A

### ideia

Numa sala, uma menina usa o tablet no sofá, ao lado de uma mulher adulta. Da bolsa apoiada no braço do sofá sai uma fila de moedas que segue até o tablet.

> Em jogos operados como serviço, decisões de consumo tendem a ser fragmentadas ao longo do tempo, mediadas por ciclos de retorno, sinais de urgência, promessas de progressão, comparação social e incentivos embutidos no próprio desenho de fruição. (p. 494)

### alt

Uma menina usa o tablet no sofá ao lado de uma mulher, e uma fila de moedas sai da bolsa no braço do sofá até o tablet.

### legenda

O gasto sai aos poucos, puxado pelo desenho do próprio jogo.

### producao

Pedido da remessa B3, imagem 4 de 6, guardado na íntegra em `estrutura/pedidos-ilustracoes/remessa-b3.md`, com a abertura de leitura obrigatória das dez gravuras, a folha da armadura e o bloco de estilo da série. O azul fica no que o pedido indica. As moedas. O tracejado também. O caminho das moedas, da bolsa até o tablet.

### procedencia

Gerada pelo Claude com o gerador de imagens do ChatGPT, da OpenAI, na conta do autor e pelo Chrome dele, em 07/12/2026, a partir do pedido da remessa B3. Aceita a primeira geração. O pedido levou a frase do cabelo da mãe, liso e solto na altura dos ombros, sem coque e sem brinco. Conferida pelo Claude contra o critério de aceite. O PNG de 1672 por 941 foi reduzido a 1600 por 900, em WebP de 126 KB, e a versão escura, de 107 KB, saiu do negativo calculado, com o filtro do negativo parcial na exibição. Publicada em 07/12/2026, por ordem do autor.

### estado

publicada

## problema-sair

### pagina

Aconteceu comigo, em problemas/sair/, logo depois do título, na largura da coluna de texto.

### formato

16 x 9

### prioridade

A

### ideia

Uma mulher de cabelo grisalho atravessa a soleira de casa para fora, com uma caixa de troféus, medalhas e porta-retratos. Do lado de dentro as peças são azuis e cheias de detalhe, e as que passam da soleira viram contornos. Lá dentro, os amigos acenam da mesa.

> A permanência passa a depender de alinhamento contínuo a padrões operacionais mutáveis, e a saída deixa de ser simples substituição de serviço, porque envolve descontinuidade de prestígio, comparabilidade e pertencimento. Essa dependência de reconhecimento administrado é juridicamente relevante porque torna integridade e identidade variáveis governadas da fruição e exige, no plano dogmático, deveres reforçados de transparência qualificada, contestabilidade, auditabilidade e recomposição proporcionais ao tipo de poder exercido pela Lex Plataformae. (p. 358-359)

### alt

Uma mulher sai de casa com uma caixa de troféus, que são azuis do lado de dentro da porta e viram só contornos do lado de fora.

### legenda

O que você construiu lá dentro perde a forma quando você sai.

### producao

Pedido da remessa B1, imagem 4 de 5, guardado na íntegra em `estrutura/pedidos-ilustracoes/remessa-b1.md`, com a abertura de leitura obrigatória das dez gravuras, a folha da armadura e o bloco de estilo da série. O azul fica no que o pedido indica. Os troféus, as medalhas e os porta-retratos que ainda estão do lado de dentro. O tracejado também. Os contornos das mesmas peças do lado de fora da soleira.

### procedencia

Gerada pelo Claude com o gerador de imagens do ChatGPT, da OpenAI, na conta do autor e pelo Chrome dele, em 07/12/2026, a partir do pedido da remessa B1. Aceita a primeira geração. Conferida pelo Claude contra o critério de aceite. O PNG de 1672 por 941 foi reduzido a 1600 por 900, em WebP de 244 KB, e a versão escura, de 206 KB, saiu do negativo calculado, com o filtro do negativo parcial na exibição. Publicada em 07/12/2026, por ordem do autor.

### estado

publicada

## problema-historia-perdida

### pagina

Aconteceu comigo, em problemas/historia-perdida/, logo depois do título, na largura da coluna de texto.

### formato

16 x 9

### prioridade

A

### ideia

Um rapaz, à mesa da cozinha, folheia um álbum de fotos grande. As primeiras páginas estão cheias, e do meio em diante só restam as cantoneiras e o contorno de onde cada foto ficava.

> O que se perde, nesses casos, não é apenas acesso, mas continuidade biográfica objetivada dentro do próprio regime governado. (p. 543)

### alt

Um rapaz folheia um álbum em que as primeiras páginas estão cheias de fotos e as seguintes guardam só o contorno das que sumiram.

### legenda

Do meio em diante, sobra só o lugar onde cada lembrança ficava.

### producao

Pedido da remessa B1, imagem 5 de 5, guardado na íntegra em `estrutura/pedidos-ilustracoes/remessa-b1.md`, com a abertura de leitura obrigatória das dez gravuras, a folha da armadura e o bloco de estilo da série. O azul fica no que o pedido indica. As fotos que ainda estão no álbum. O tracejado também. O contorno de onde ficavam as fotos que sumiram.

### procedencia

Gerada pelo Claude com o gerador de imagens do ChatGPT, da OpenAI, na conta do autor e pelo Chrome dele, em 07/12/2026, a partir do pedido da remessa B1. Aceita a primeira geração. Conferida pelo Claude contra o critério de aceite. O PNG de 1672 por 941 foi reduzido a 1600 por 900, em WebP de 240 KB, e a versão escura, de 204 KB, saiu do negativo calculado, com o filtro do negativo parcial na exibição. Publicada em 07/12/2026, por ordem do autor.

### estado

publicada

## problema-rede-social

### pagina

Aconteceu comigo, em problemas/rede-social/, logo depois do título, na largura da coluna de texto.

### formato

16 x 9

### prioridade

A

### ideia

Numa praça, um rapaz fala de cima de um caixote com um megafone, e o público se junta em volta. Atrás do público, uma parede de vidro fosco desce presa por cabos, e quem está atrás dela aparece só em contorno.

> Em redes sociais, essa reconstrução pode envolver ainda o exame da forma como o feed, a recomendação, o alcance e a gestão reputacional condicionam a própria percepção do que está em circulação. (p. 763)

### alt

Um rapaz fala ao megafone de cima de um caixote, e uma parede de vidro fosco desce entre ele e parte do público.

### legenda

Você continua falando, e menos gente consegue ver.

### producao

Pedido da remessa B4, imagem 1 de 7, guardado na íntegra em `estrutura/pedidos-ilustracoes/remessa-b4.md`, com a abertura de leitura obrigatória das dez gravuras e o bloco de estilo da série. O azul fica no que o pedido indica. O megafone. O tracejado também. Os cabos que baixam a parede de vidro.

### procedencia

Gerada pelo Claude com o gerador de imagens do ChatGPT, da OpenAI, na conta do autor e pelo Chrome dele, em 07/12/2026, a partir do pedido da remessa B4. A primeira desenhou o vidro fosco como área grande de cinza médio com desfoque. Aceita a segunda, com o vidro em hachura fina e as pessoas de trás só em contorno. Conferida pelo Claude contra o critério de aceite. O PNG de 1672 por 941 foi reduzido a 1600 por 900, em WebP de 241 KB, e a versão escura, de 216 KB, saiu do negativo calculado, com o filtro do negativo parcial na exibição. Publicada em 07/12/2026, por ordem do autor.

### estado

publicada

## problema-assistente

### pagina

Aconteceu comigo, em problemas/assistente/, logo depois do título, na largura da coluna de texto.

### formato

16 x 9

### prioridade

A

### ideia

Uma mulher caminha sobre uma ponte de madeira na direção de um grande balão de fala azul. A ponte acaba no meio do rio, e o resto dela é só contorno.

> O serviço vale não apenas porque responde, mas porque induz o usuário a tratar a resposta como ponto relevante de orientação. (p. 758)

### alt

Uma mulher atravessa uma ponte de madeira seguindo um balão de fala azul, e a ponte acaba no meio do rio.

### legenda

A resposta parecia uma ponte inteira.

### producao

Pedido da remessa B4, imagem 2 de 7, guardado na íntegra em `estrutura/pedidos-ilustracoes/remessa-b4.md`, com a abertura de leitura obrigatória das dez gravuras e o bloco de estilo da série. O azul fica no que o pedido indica. O balão de fala. O tracejado também. O contorno da parte da ponte que falta.

### procedencia

Gerada pelo Claude com o gerador de imagens do ChatGPT, da OpenAI, na conta do autor e pelo Chrome dele, em 07/12/2026, a partir do pedido da remessa B4. Aceita a primeira geração. O pedido levou a frase do cabelo da mulher, curto e liso, sem coque e sem brinco. A ponte não sai do balão, como o pedido queria, e a ligação entre os dois fica mais fraca. Conferida pelo Claude contra o critério de aceite. O PNG de 1672 por 941 foi reduzido a 1600 por 900, em WebP de 200 KB, e a versão escura, de 171 KB, saiu do negativo calculado, com o filtro do negativo parcial na exibição. Publicada em 07/12/2026, por ordem do autor.

### estado

publicada

## problema-trabalho-por-app

### pagina

Aconteceu comigo, em problemas/trabalho-por-app/, logo depois do título, na largura da coluna de texto.

### formato

16 x 9

### prioridade

A

### ideia

Um entregador mais velho, de capacete e com a caixa de entrega nas costas, segura a bicicleta e olha o celular. Na rua até o destino, uma fita métrica estendida no chão é esticada por uma mão de fora, e as marcas se afastam.

> Mudanças em critérios de distribuição de chamadas, em parâmetros de precificação, em regras de elegibilidade, em modelos de incentivo ou em pesos reputacionais podem manter o nome do programa, a aparência da parceria e até a existência formal da conta, mas esvaziar de modo relevante a utilidade econômica que justificava a adesão e sustentava a continuidade da fruição produtiva. (p. 767)

### alt

Um entregador de bicicleta olha o celular, e uma mão de fora estica a fita métrica estendida na rua até o destino.

### legenda

A rua é a mesma, e a régua que mede o seu trabalho mudou.

### producao

Pedido da remessa B4, imagem 3 de 7, guardado na íntegra em `estrutura/pedidos-ilustracoes/remessa-b4.md`, com a abertura de leitura obrigatória das dez gravuras e o bloco de estilo da série. O azul fica no que o pedido indica. A caixa de entrega. O tracejado também. As marcas antigas da fita, no lugar de antes.

### procedencia

Gerada pelo Claude com o gerador de imagens do ChatGPT, da OpenAI, na conta do autor e pelo Chrome dele, em 07/12/2026, a partir do pedido da remessa B4. Aceita a primeira geração. As marcas antigas da fita ficam sutis em miniatura. Conferida pelo Claude contra o critério de aceite. O PNG de 1672 por 941 foi reduzido a 1600 por 900, em WebP de 240 KB, e a versão escura, de 243 KB, saiu do negativo calculado, com o filtro do negativo parcial na exibição. Publicada em 07/12/2026, por ordem do autor.

### estado

publicada

## problema-vendo-na-plataforma

### pagina

Aconteceu comigo, em problemas/vendo-na-plataforma/, logo depois do título, na largura da coluna de texto.

### formato

16 x 9

### prioridade

A

### ideia

Num pavilhão coberto, uma vendedora arruma a banca, que está sobre um tapete do próprio pavilhão. Uma mão de fora segura a ponta do tapete, sem puxar, enquanto os fregueses passam.

> O seller que depende de ranking, reputação, visibilidade e regras opacas de priorização não se torna imune à tutela consumerista apenas porque vende. (p. 778)

### alt

Uma vendedora arruma a banca num pavilhão, e uma mão de fora segura a ponta do tapete sobre o qual a banca está.

### legenda

A banca é sua, e o chão é da plataforma.

### producao

Pedido da remessa B4, imagem 4 de 7, guardado na íntegra em `estrutura/pedidos-ilustracoes/remessa-b4.md`, com a abertura de leitura obrigatória das dez gravuras e o bloco de estilo da série. O azul fica no que o pedido indica. Os produtos da banca dela. O tracejado também. O pedaço do tapete que passa escondido por baixo da banca.

### procedencia

Gerada pelo Claude com o gerador de imagens do ChatGPT, da OpenAI, na conta do autor e pelo Chrome dele, em 07/12/2026, a partir do pedido da remessa B4. Aceita a primeira geração. O pedido levou a frase do cabelo da vendedora, liso na altura dos ombros, solto, sem coque e sem brinco. Conferida pelo Claude contra o critério de aceite. O PNG de 1672 por 941 foi reduzido a 1600 por 900, em WebP de 239 KB, e a versão escura, de 249 KB, saiu do negativo calculado, com o filtro do negativo parcial na exibição. Publicada em 07/12/2026, por ordem do autor.

### estado

publicada

## problema-perfil-falso

### pagina

Aconteceu comigo, em problemas/perfil-falso/, logo depois do título, na largura da coluna de texto.

### formato

16 x 9

### prioridade

A

### ideia

Uma porta vista em corte. Do lado de dentro, um homem olha pelo olho mágico. Do lado de fora, preso ao olho mágico por um suporte tracejado que sobe para fora do quadro, está o cartão do perfil com a foto, as estrelas e o selo, e no corredor quem chegou é outra pessoa.

> O usuário não consome apenas acesso, utilidade, conteúdo ou desempenho. Consome um ambiente que se apresenta como inteligível, assistivo, responsivo e, em alguma medida, digno de crédito prático. Essa confiança não precisa assumir a forma solene de garantia expressa para produzir efeitos jurídicos relevantes. (p. 781)

### alt

Um homem olha pelo olho mágico o cartão de um perfil com selo de verificado, enquanto no corredor espera uma pessoa diferente da foto.

### legenda

Você vê o perfil que a plataforma mostra, e quem está na porta é outra pessoa.

### producao

Pedido da remessa B3, imagem 5 de 6, guardado na íntegra em `estrutura/pedidos-ilustracoes/remessa-b3.md`, com a abertura de leitura obrigatória das dez gravuras, a folha da armadura e o bloco de estilo da série. O azul fica no que o pedido indica. Só o selo de verificado, chapado, com o visto na cor do papel, sem recorte ondulado. O tracejado também. O suporte que prende o cartão ao olho mágico e sobe até fora do quadro.

### procedencia

Gerada pelo Claude com o gerador de imagens do ChatGPT, da OpenAI, na conta do autor e pelo Chrome dele, em 07/12/2026, a partir do pedido da remessa B3. Aceita a primeira geração. A foto do cartão foi conferida no visor do ChatGPT e não tem traços no rosto. Conferida pelo Claude contra o critério de aceite. O PNG de 1672 por 941 foi reduzido a 1600 por 900, em WebP de 113 KB, e a versão escura, de 97 KB, saiu do negativo calculado, com o filtro do negativo parcial na exibição. Publicada em 07/12/2026, por ordem do autor.

### estado

publicada

## problema-loja-virtual

### pagina

Aconteceu comigo, em problemas/loja-virtual/, logo depois do título, na largura da coluna de texto.

### formato

16 x 9

### prioridade

A

### ideia

Uma mulher com a cesta escolhe produtos numa prateleira. Uma mão de fora cola selos e estrelas em alguns deles, que ficam à frente, e fios tracejados ligam esses selos a moedas atrás da prateleira.

> A posição de destaque de um item, a aparência de confiabilidade de um seller, a forma como avaliações são exibidas, a distinção entre produto patrocinado e organicamente priorizado, a integração com meios de pagamento e logística, a organização das categorias e a forma de exposição das alternativas são todos elementos que interferem materialmente na experiência de consumo. (p. 762)

### alt

Uma mulher escolhe produtos numa prateleira enquanto uma mão de fora cola selos azuis, ligados por fios tracejados a moedas escondidas.

### legenda

Alguns selos foram pagos, e a prateleira não diz quais.

### producao

Pedido da remessa B3, imagem 6 de 6, guardado na íntegra em `estrutura/pedidos-ilustracoes/remessa-b3.md`, com a abertura de leitura obrigatória das dez gravuras, a folha da armadura e o bloco de estilo da série. O azul fica no que o pedido indica. As estrelas e os selos colados nos produtos. O tracejado também. Os fios que ligam os selos às moedas atrás da prateleira.

### procedencia

Gerada pelo Claude com o gerador de imagens do ChatGPT, da OpenAI, na conta do autor e pelo Chrome dele, em 07/12/2026, a partir do pedido da remessa B3. Aceita a primeira geração. O pedido levou a frase do cabelo da mulher, liso e preso num rabo de cavalo baixo, sem cachos e sem brinco. Conferida pelo Claude contra o critério de aceite. O PNG de 1672 por 941 foi reduzido a 1600 por 900, em WebP de 235 KB, e a versão escura, de 246 KB, saiu do negativo calculado, com o filtro do negativo parcial na exibição. Publicada em 07/12/2026, por ordem do autor.

### estado

publicada

## problema-prova

### pagina

Aconteceu comigo, em problemas/prova/, logo depois do título, na largura da coluna de texto.

### formato

16 x 9

### prioridade

A

### ideia

Um homem à mesa monta um quebra-cabeça pela metade, com uma peça na mão. As peças que faltam estão do outro lado, num cofre desenhado em tracejado.

> A fórmula “você não provou” torna-se institucionalmente vazia quando não se examina quem controlava as condições de produção, preservação e exibição daquilo que deveria ser provado. (p. 735-736)

### alt

Um homem tenta montar um quebra-cabeça incompleto, e as peças que faltam estão guardadas num cofre do outro lado da mesa.

### legenda

As peças que faltam estão no cofre da empresa.

### producao

Pedido da remessa B4, imagem 5 de 7, guardado na íntegra em `estrutura/pedidos-ilustracoes/remessa-b4.md`, com a abertura de leitura obrigatória das dez gravuras e o bloco de estilo da série. O azul fica no que o pedido indica. As peças dentro do cofre. O tracejado também. O cofre.

### procedencia

Gerada pelo Claude com o gerador de imagens do ChatGPT, da OpenAI, na conta do autor e pelo Chrome dele, em 07/12/2026, a partir do pedido da remessa B4. Aceita a primeira geração. Conferida pelo Claude contra o critério de aceite. O PNG de 1672 por 941 foi reduzido a 1600 por 900, em WebP de 243 KB, e a versão escura, de 229 KB, saiu do negativo calculado, com o filtro do negativo parcial na exibição. Publicada em 07/12/2026, por ordem do autor.

### estado

publicada

## problema-reclamacao-some

### pagina

Aconteceu comigo, em problemas/reclamacao-some/, logo depois do título, na largura da coluna de texto.

### formato

16 x 9

### prioridade

A

### ideia

Num balcão de atendimento acolhedor, com flores e um atendente gentil, uma mulher entrega uma folha azul. Atrás do atendente, as folhas seguem por uma esteira tracejada até um triturador, e a fila continua.

> O conflito não desaparece. Ele é governado em sua fase pré-jurídica, por meio de mecanismos que transformam perda em ruído tolerável, opacidade em normalidade e assimetria em experiência absorvível. (p. 782)

### alt

Uma mulher entrega a reclamação a um atendente gentil, e as folhas seguem por uma esteira até um triturador.

### legenda

O atendimento é gentil, e a reclamação some no caminho.

### producao

Pedido da remessa B4, imagem 6 de 7, guardado na íntegra em `estrutura/pedidos-ilustracoes/remessa-b4.md`, com a abertura de leitura obrigatória das dez gravuras e o bloco de estilo da série. O azul fica no que o pedido indica. A folha da reclamação, nas mãos dela e na esteira. O tracejado também. O triturador e a esteira em círculo.

### procedencia

Gerada pelo Claude com o gerador de imagens do ChatGPT, da OpenAI, na conta do autor e pelo Chrome dele, em 07/12/2026, a partir do pedido da remessa B4. Aceita a primeira geração. O pedido levou a frase do cabelo da mulher, liso e comprido, solto, sem coque e sem brinco. Conferida pelo Claude contra o critério de aceite. O PNG de 1672 por 941 foi reduzido a 1600 por 900, em WebP de 237 KB, e a versão escura, de 203 KB, saiu do negativo calculado, com o filtro do negativo parcial na exibição. Publicada em 07/12/2026, por ordem do autor.

### estado

publicada

## problema-muita-gente

### pagina

Aconteceu comigo, em problemas/muita-gente/, logo depois do título, na largura da coluna de texto.

### formato

16 x 9

### prioridade

A

### ideia

Numa praça, muitas pessoas olham o celular, e em todas as telas aparece o mesmo cadeado, com o mesmo pequeno objeto azul atrás. As pessoas começam a se aproximar e formam um grupo só.

> A tutela coletiva se justifica quando a fonte lesiva permanece unitária, reiterável e incorporada ao funcionamento ordinário da plataforma. (p. 774)

### alt

Muitas pessoas numa praça têm o mesmo cadeado na tela do celular e se juntam num grupo.

### legenda

O cadeado é o mesmo em todas as telas.

### producao

Pedido da remessa B4, imagem 7 de 7, guardado na íntegra em `estrutura/pedidos-ilustracoes/remessa-b4.md`, com a abertura de leitura obrigatória das dez gravuras e o bloco de estilo da série. O azul fica no que o pedido indica. O pequeno objeto atrás do cadeado, igual em todas as telas. O tracejado também. Linhas finas que ligam as telas das pessoas do grupo do centro, como uma rede que se forma.

### procedencia

Gerada pelo Claude com o gerador de imagens do ChatGPT, da OpenAI, na conta do autor e pelo Chrome dele, em 07/12/2026, a partir do pedido da remessa B4. Aceita a primeira geração. Conferida pelo Claude contra o critério de aceite. O PNG de 1672 por 941 foi reduzido a 1600 por 900, em WebP de 243 KB, e a versão escura, de 241 KB, saiu do negativo calculado, com o filtro do negativo parcial na exibição. Publicada em 07/12/2026, por ordem do autor.

### estado

publicada

## siga-comunidade

### pagina

Histórias, em siga/comunidade/, logo depois do título, na largura da coluna de texto.

### formato

16 x 9

### prioridade

A

### ideia

Num salão de festas cheio, quem organizou tudo pendura bandeirinhas do alto de uma escada. A estrutura do salão está presa por cabos tracejados a uma mão de fora, que os segura lá em cima.

> Em outras palavras, a comunidade não aparece apenas como “efeito social” do produto, mas como parte de seu valor econômico e de sua arquitetura de monetização. (p. 135)

### alt

Num salão cheio, uma pessoa pendura bandeirinhas azuis, e os cabos que seguram o salão vão até uma mão de fora.

### legenda

Você enfeitou o salão, e os cabos que o seguram estão em outra mão.

### producao

Pedido da remessa C, imagem 1 de 7, guardado na íntegra em `estrutura/pedidos-ilustracoes/remessa-c.md`, com a abertura de leitura obrigatória das dez gravuras e o bloco de estilo da série. O azul fica no que o pedido indica. As bandeirinhas que ele pendurou. O tracejado também. Os cabos que prendem o salão à mão de fora.

### procedencia

Gerada pelo Claude com o gerador de imagens do ChatGPT, da OpenAI, na conta do autor e pelo Chrome dele, em 07/12/2026, a partir do pedido da remessa C. Aceita a primeira geração. As paredes não se inclinam, e a ameaça fica na mão que segura os cabos do salão. Conferida pelo Claude contra o critério de aceite. O PNG de 1672 por 941 foi reduzido a 1600 por 900, em WebP de 230 KB, e a versão escura, de 202 KB, saiu do negativo calculado, com o filtro do negativo parcial na exibição. Publicada em 07/12/2026, por ordem do autor.

### estado

publicada

## siga-pedido

### pagina

Histórias, em siga/pedido/, logo depois do título, na largura da coluna de texto.

### formato

16 x 9

### prioridade

A

### ideia

Num balcão de retirada, uma mulher segura numa mão a foto do fone que pediu e na outra a caixa pequena com um fone de fio embolado. O atendente aponta para um vendedor ao longe, que aponta de volta.

> Plataformas dessa natureza não apenas conectam. (p. 761)

### alt

Uma mulher segura a foto do fone que pediu e a caixa com o fone errado, enquanto o atendente e o vendedor apontam um para o outro.

### legenda

Um aponta para o outro, e você fica no meio com o item errado.

### producao

Pedido da remessa C, imagem 2 de 7, guardado na íntegra em `estrutura/pedidos-ilustracoes/remessa-c.md`, com a abertura de leitura obrigatória das dez gravuras e o bloco de estilo da série. O azul fica no que o pedido indica. O objeto da foto, o que ela esperava receber. O tracejado também. A linha que liga a ponta de um dedo à do outro e fecha o círculo em volta dela.

### procedencia

Gerada pelo Claude com o gerador de imagens do ChatGPT, da OpenAI, na conta do autor e pelo Chrome dele, em 07/12/2026, a partir do pedido da remessa C. A primeira pôs na caixa um fone parecido com o da foto, e o erro não se via. Aceita a segunda, com um fone simples de fio, embolado. A mulher tem coque cacheado e brinco, como a figura das portas, mas de óculos, mais velha e de outro corpo. Conferida pelo Claude contra o critério de aceite. O PNG de 1672 por 941 foi reduzido a 1600 por 900, em WebP de 185 KB, e a versão escura, de 160 KB, saiu do negativo calculado, com o filtro do negativo parcial na exibição. Publicada em 07/12/2026, por ordem do autor.

### estado

publicada

## siga-assistente

### pagina

Histórias, em siga/assistente/, logo depois do título, na largura da coluna de texto.

### formato

16 x 9

### prioridade

A

### ideia

Numa trilha de montanha, um rapaz de mochila segue um balão de fala azul que ia à frente como guia. O balão some numa curva, e ele fica sozinho na beira.

> O que se oferece é ambiente de orientação cognitiva. (p. 757)

### alt

Um rapaz de mochila, numa trilha de montanha, vê o balão de fala que o guiava sumir numa curva.

### legenda

O guia some na curva, e você fica sozinho na trilha.

### producao

Pedido da remessa C, imagem 3 de 7, guardado na íntegra em `estrutura/pedidos-ilustracoes/remessa-c.md`, com a abertura de leitura obrigatória das dez gravuras e o bloco de estilo da série. O azul fica no que o pedido indica. O balão de fala. O tracejado também. O rastro do balão, que vai até a curva e some.

### procedencia

Gerada pelo Claude com o gerador de imagens do ChatGPT, da OpenAI, na conta do autor e pelo Chrome dele, em 07/12/2026, a partir do pedido da remessa C. Aceita a primeira geração. Conferida pelo Claude contra o critério de aceite. O PNG de 1672 por 941 foi reduzido a 1600 por 900, em WebP de 233 KB, e a versão escura, de 212 KB, saiu do negativo calculado, com o filtro do negativo parcial na exibição. Publicada em 07/12/2026, por ordem do autor.

### estado

publicada

## siga-corrida

### pagina

Histórias, em siga/corrida/, logo depois do título, na largura da coluna de texto.

### formato

16 x 9

### prioridade

A

### ideia

Um motorista parado numa avenida olha o celular no painel, com o mapa vazio. Nos carros em volta, linhas tracejadas que descem do alto deixam alfinetes nos celulares dos outros motoristas.

> O que se fornece, em termos funcionais, é uma infraestrutura privada de possibilidade econômica. (p. 765)

### alt

Um motorista olha o celular vazio no painel, enquanto linhas tracejadas levam as corridas para os celulares dos carros em volta.

### legenda

As corridas caem nos outros carros, e o seu mapa fica vazio.

### producao

Pedido da remessa C, imagem 4 de 7, guardado na íntegra em `estrutura/pedidos-ilustracoes/remessa-c.md`, com a abertura de leitura obrigatória das dez gravuras e o bloco de estilo da série. O azul fica no que o pedido indica. O celular dele. O tracejado também. As linhas que descem do alto até os celulares dos outros carros.

### procedencia

Gerada pelo Claude com o gerador de imagens do ChatGPT, da OpenAI, na conta do autor e pelo Chrome dele, em 07/12/2026, a partir do pedido da remessa C. A primeira saiu com os alfinetes dos outros celulares em azul. Na segunda o ChatGPT ofereceu duas versões para escolher, e foi escolhida a segunda, com os alfinetes a nanquim e mais visíveis. Conferida pelo Claude contra o critério de aceite. O PNG de 1672 por 941 foi reduzido a 1600 por 900, em WebP de 241 KB, e a versão escura, de 221 KB, saiu do negativo calculado, com o filtro do negativo parcial na exibição. Publicada em 07/12/2026, por ordem do autor.

### estado

publicada

## siga-loja

### pagina

Histórias, em siga/loja/, logo depois do título, na largura da coluna de texto.

### formato

16 x 9

### prioridade

A

### ideia

Uma rua comercial vista de cima, com a loja aberta e a dona na porta. Uma mão de fora apaga com uma borracha a rua que leva até a loja, como num mapa.

> A plataforma que governa a experiência do usuário governa, ao mesmo tempo, o campo perceptível em que a competição se torna possível, legível e economicamente eficaz. (p. 769)

### alt

Vista de cima de uma rua comercial, em que uma mão com uma borracha apaga o caminho que leva a uma loja de toldo azul.

### legenda

A loja continua aberta, e a rua que levava até ela vai sendo apagada.

### producao

Pedido da remessa C, imagem 5 de 7, guardado na íntegra em `estrutura/pedidos-ilustracoes/remessa-c.md`, com a abertura de leitura obrigatória das dez gravuras e o bloco de estilo da série. O azul fica no que o pedido indica. A fachada da loja dela. O tracejado também. O trecho da rua que foi apagado.

### procedencia

Gerada pelo Claude com o gerador de imagens do ChatGPT, da OpenAI, na conta do autor e pelo Chrome dele, em 07/12/2026, a partir do pedido da remessa C. Aceita a primeira geração. O pedido levou a frase do cabelo da dona, liso e curto, sem coque e sem brinco. Conferida pelo Claude contra o critério de aceite. O PNG de 1672 por 941 foi reduzido a 1600 por 900, em WebP de 239 KB, e a versão escura, de 230 KB, saiu do negativo calculado, com o filtro do negativo parcial na exibição. Publicada em 07/12/2026, por ordem do autor.

### estado

publicada

## siga-reclamacao

### pagina

Histórias, em siga/reclamacao/, logo depois do título, na largura da coluna de texto.

### formato

16 x 9

### prioridade

A

### ideia

Um senhor de chapéu sai satisfeito de uma sala de atendimento confortável, com um protocolo na mão. Pela porta aberta atrás dele, a caixa do pedido com o item quebrado continua sobre a mesa.

> O que importa não é saber se o usuário “sentiu-se” mais ou menos acolhido, mas se a plataforma estruturou signos, rotinas e protocolos capazes de deslocar a leitura da perda, reduzir a força crítica da experiência e enfraquecer a probabilidade de contestação inteligível. (p. 782)

### alt

Um senhor sai de uma sala de atendimento com um protocolo na mão, e atrás dele o item quebrado continua sobre a mesa.

### legenda

Você sai com o protocolo, e o item quebrado fica onde estava.

### producao

Pedido da remessa C, imagem 6 de 7, guardado na íntegra em `estrutura/pedidos-ilustracoes/remessa-c.md`, com a abertura de leitura obrigatória das dez gravuras e o bloco de estilo da série. O azul fica no que o pedido indica. O objeto quebrado sobre a mesa. O tracejado também. A linha que liga o protocolo ao objeto sobre a mesa.

### procedencia

Gerada pelo Claude com o gerador de imagens do ChatGPT, da OpenAI, na conta do autor e pelo Chrome dele, em 07/12/2026, a partir do pedido da remessa C. Aceita a primeira geração. Conferida pelo Claude contra o critério de aceite. O PNG de 1672 por 941 foi reduzido a 1600 por 900, em WebP de 238 KB, e a versão escura, de 199 KB, saiu do negativo calculado, com o filtro do negativo parcial na exibição. Publicada em 07/12/2026, por ordem do autor.

### estado

publicada

## siga-selo

### pagina

Histórias, em siga/selo/, logo depois do título, na largura da coluna de texto.

### formato

16 x 9

### prioridade

A

### ideia

Na entrada de um salão, a mesa da conferência está vazia, com a câmera e a lupa em tracejado. Mais adiante, o cartão de perfil com o selo passa de uma mão para outra por cima de uma mesa.

> Em plataformas, a confiança não é subproduto espontâneo da boa execução do serviço. Frequentemente, ela é produzida, calibrada e mantida por desenho. (p. 781)

### alt

A mesa de conferência na entrada de um salão está vazia, e mais adiante um cartão de perfil com selo passa de uma mão para outra.

### legenda

A conferência ficou na entrada, e o selo segue passando de mão em mão.

### producao

Pedido da remessa C, imagem 7 de 7, guardado na íntegra em `estrutura/pedidos-ilustracoes/remessa-c.md`, com a abertura de leitura obrigatória das dez gravuras e o bloco de estilo da série. O azul fica no que o pedido indica. Só o selo de verificado no cartão, chapado, com o visto na cor do papel, sem recorte ondulado. O tracejado também. A câmera, a lupa e a mesa vazia da conferência.

### procedencia

Gerada pelo Claude com o gerador de imagens do ChatGPT, da OpenAI, na conta do autor e pelo Chrome dele, em 07/12/2026, a partir do pedido da remessa C. A primeira saiu com a mulher de coque cacheado, brinco e bolsa e com o fundo em silhuetas cinza. Aceita a segunda, com a mulher de cabelo liso e curto e o fundo só em contorno. Conferida pelo Claude contra o critério de aceite. O PNG de 1672 por 941 foi reduzido a 1600 por 900, em WebP de 170 KB, e a versão escura, de 137 KB, saiu do negativo calculado, com o filtro do negativo parcial na exibição. Publicada em 07/12/2026, por ordem do autor.

### estado

publicada

## caso-wild-rift-abertura

### pagina

Casos comentados, em casos/wild-rift-partidas/, logo depois do título, na largura da coluna de texto. Exceção ao plano de 04/12/2026, por ordem do autor de 09/12/2026.

### formato

16 x 9

### prioridade

A

### ideia

Um rapaz comemora no celular a vitória, sentado na cama, cercado por nove jogadores desenhados só em contorno tracejado, ocos, que ele não olha.

> A autonomia técnica, aqui, reside no deslocamento do procedimento decisório relevante para uma camada não transparente, responsável por definir o que conta como equilíbrio e por ajustar continuamente critérios de pareamento para preservar a estabilidade do ecossistema. (p. 94)

### alt

Um rapaz sentado na cama comemora uma estrela de vitória no celular, cercado por nove jogadores desenhados só em contorno tracejado, como moldes vazios de gente.

### legenda

Nove adversários na tela. Quantos eram gente?

### producao

Pedido do caso comentado do Wild Rift, imagem 1 de 2, guardado na íntegra em `estrutura/pedidos-ilustracoes/caso-wild-rift-partidas.md`. O azul fica na estrela de vitória da tela. O tracejado fica nas nove figuras ocas.

### procedencia

Gerada pelo autor com o gerador de imagens do ChatGPT, da OpenAI, a partir do pedido do caso comentado do Wild Rift, e mandada na conversa em 09/12/2026, em PNG de 1672 por 941. Conferida pelo Claude contra o critério de aceite. Reduzida a 1600 por 900, em WebP de 177 KB, e a versão escura, de 157 KB, saiu do negativo calculado. Publicada em 09/12/2026, por ordem do autor.

### estado

publicada

## caso-wild-rift-oferta

### pagina

Casos comentados, em casos/wild-rift-partidas/, antes da seção Por que isso importa para quem joga?, só na Informação. Exceção ao plano de 04/12/2026, por ordem do autor de 09/12/2026.

### formato

16 x 9

### prioridade

A

### ideia

O mesmo rapaz comemora de pé, de braços erguidos, enquanto um medidor tracejado no alto dispara a vitrine com um presente azul no carrinho, e uma mão de fora segura o fio do medidor.

> A plataforma não administra apenas a experiência presente de fruição. Ela administra, antes dela, o próprio horizonte de expectativa com base no qual o consumidor decide. (p. 630)

### alt

Um rapaz comemora de braços erguidos com o celular na mão. Um medidor tracejado no alto liga o celular a um carrinho de compras com um presente azul, e uma mão de fora segura o fio do medidor.

### legenda

A empolgação medida e a vitrine que chega na hora certa.

### producao

Pedido do caso comentado do Wild Rift, imagem 2 de 2, guardado na íntegra em `estrutura/pedidos-ilustracoes/caso-wild-rift-partidas.md`. O azul fica no item oferecido. O tracejado fica no medidor, nas linhas até a vitrine e no fio até a mão de fora. O item saiu como embrulho com laço, e não como capa dobrada, o que não muda a leitura.

### procedencia

Gerada pelo autor com o gerador de imagens do ChatGPT, da OpenAI, a partir do pedido do caso comentado do Wild Rift, e mandada na conversa em 09/12/2026, em PNG de 1672 por 941. Conferida pelo Claude contra o critério de aceite. Reduzida a 1600 por 900, em WebP de 114 KB, e a versão escura, de 99 KB, saiu do negativo calculado. Publicada em 09/12/2026, por ordem do autor.

### estado

publicada
