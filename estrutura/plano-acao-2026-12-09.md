# Plano de ação de 09/12/2026

Plano aprovado pelo autor em 09/12/2026, a partir da leitura do Claude e da leitura do GPT sobre o que falta ao site. Cada etapa vai ao ar no `main` logo depois de conferida. O que não estiver na tese entra só como acréscimo datado e por ordem do autor.

## Etapa 1 · Fundação. Concluída em 09/12/2026

Licença CC BY 4.0, compartilhar em todas as páginas, busca com Pagefind nas três línguas, medição com GoatCounter, feed RSS dos casos comentados, contato@lexplataformae.com.br no rodapé e publicação pelo GitHub Actions, com o índice da busca fora do repositório. O histórico de versões continua fora do ar, pela decisão de 25/11/2026. O registro completo está em Decisões tomadas, no `CLAUDE.md`.

Achado para a Etapa 3. Na busca, o título de algumas páginas aparece duas vezes colado (Ser dona da obra não é desculpa para tudoSer dona da obra...), porque o Pagefind junta as variantes do título de cada modo. Resolver marcando o título certo com `data-pagefind-meta="title"`.

## Etapa 2 · Os dois caminhos. No ar em 09/12/2026

Feito. Páginas `o-projeto/`, `conte/` (Compartilhe sua experiência, nome escolhido pelo autor em 09/12/2026), `conte/meu/`, `mural/`, `manifestacao/` e `privacidade/`, nas três línguas, com links no rodapé. Serviço do mural em `servicos/mural/` (Cloudflare Worker com D1, escolha do autor de 09/12/2026), testado localmente, e a ação `.github/workflows/mural.yml`, que traz os aprovados e refaz o mural. Relato publicado sob CC BY 4.0 com aceite, por escolha do autor.

Serviço no ar em 09/12/2026, em https://lexplataformae-mural.lexplataformae.workers.dev. ADMIN_SENHA e GITHUB_TOKEN gravados pelo autor no painel do worker, conferidos no painel em 09/12/2026. A permissão de escrita do token se confirma no primeiro relato aprovado. A inscrição por e-mail fica para depois, porque pede serviço de envio. O feed RSS dos casos já existe.


**Página "O projeto".** Missão, compromisso editorial, como o projeto recebe críticas, como colaborar, como professores usam o material e condições de reuso. Dela partem os dois caminhos.

**O caminho do leitor.**

1. "Conte o que aconteceu com você". Três escolhas para o relato. Publicar com nome, publicar anônimo ou enviar só ao pesquisador. O anonimato vem marcado por padrão.
2. Formato do art. 44 do CDC. Cada relato traz o que aconteceu, o que a pessoa já tentou, a situação atual e se o problema foi resolvido. O autor pode atualizar o desfecho depois.
3. Aviso curto. O site é pesquisa acadêmica e não presta atendimento jurídico. Publicar um relato não substitui reclamação nos canais oficiais, com link para Como reclamar.
4. Retirada. O autor do relato pode retirá-lo a qualquer tempo, sem justificativa.
5. Moderação com critérios públicos. Aprovar ou recusar inteiro, nunca reescrever. Empresa pode ser nomeada. Pessoa física nunca. Relatos com dados sensíveis ou envolvendo menores recebem tratamento próprio.
6. Privacidade. Política de privacidade e consentimento pela LGPD para o formulário.
7. Regra interna, fora do texto público. Relato recebido pelo site não vira cliente pelo site.

**O caminho da plataforma.**

1. Direito de resposta em cada relato que nomeia a empresa, publicado junto do relato e datado.
2. Página de manifestação, com a diferença entre falar como pessoa e falar como empresa. Funcionário ou advogado pode se manifestar com o próprio nome a qualquer tempo. O selo de posição oficial exige a comprovação abaixo.
3. Documentos mínimos para o selo. Comprovante de CNPJ ou registro estrangeiro com indicação do representante no Brasil. Ato constitutivo atualizado com a ata de eleição da diretoria. Procuração ou delegação, quando quem assina não for administrador. Identidade e cargo do signatário. Envio por e-mail do domínio oficial, conferível com os dados do Decreto 7.962/2013. Declaração de posição oficial com autorização de publicação nos termos da licença do site.
4. Atalho e-CNPJ. Manifestação assinada com certificado ICP-Brasil substitui todos os documentos menos a declaração.
5. Plataformas que já falaram com o pesquisador confirmam pelo canal já estabelecido.
6. Ponte para o regime. A página de manifestação liga ao que o regime espera de quem governa plataformas.

**Acompanhar o projeto.** Inscrição por e-mail alimentada pelo feed.

Decisão técnica a tomar no começo da etapa. O site é estático no GitHub Pages, e o formulário e o mural precisam de um lugar para guardar os relatos e moderá-los.

## Etapa 3 · Entradas e leitura. No ar em 09/12/2026

Feito, com o título repetido da busca corrigido. Detalhes no CLAUDE.md, na entrada de 09/12/2026 da Etapa 3.

1. Cabeçalho limpo. Aviso e instrução de uso aparecem uma vez e depois se recolhem.
2. Segunda porta na capa. Quanto da sua vida pertence a uma plataforma?, abaixo da pergunta central.
3. O regime em uma página, imprimível e compartilhável.
4. Autometria no Vocabulário, com entrada própria.
5. Movimento e links, com animações básicas e a densidade de links do site da CCS.

## Etapa 4 · Ciência em movimento. No ar em 09/12/2026

Feito. Caderno de pesquisa em `caderno/`, Objeções e limites em `objecoes/` (Quando a plataforma tem razão?, na Informação) e Atlas dos conceitos em `atlas/`. Detalhes no CLAUDE.md, na entrada de 09/12/2026 da Etapa 4.

Achado para a Etapa 7. O caderno ganha uma entrada a cada acréscimo novo. Quando os relatos do mural começarem a originar casos, a entrada dos dois caminhos deve dizer como.

1. Caderno de pesquisa. Linha do tempo pós-defesa, começando pela defesa, pelo OIFG e pela autometria, cada entrada com problema de origem, acréscimo e o que segue aberto.
2. Objeções e limites, em texto ancorado na tese, com casos em que o regime não incide e casos em que a plataforma tem razão.
3. Atlas navegável, gerado do `dados/atlas.json`.

## Etapa 5 · Instrumentos para levar. No ar em 09/12/2026

Feito. Índice em `para-levar/` e sete instrumentos, gerados por `ferramentas/gerar_para_levar.py`. Detalhes no CLAUDE.md, na entrada de 09/12/2026 da Etapa 5.


1. Consumidor. Organizador do ocorrido e reclamação fundamentada adaptável, ligados ao formulário do mural.
2. Quem opera o direito. Ficha de qualificação do OIC, matriz de provas, guia de incidência para o julgador (roteiro para o magistrado no plano original) e matriz de investigação para o Ministério Público.
3. Pesquisador e professor. Referências em BibTeX e RIS, dados abertos e casos hipotéticos.
4. Você constrói plataformas? Autoavaliação de governança, a partir de Quando a plataforma vai embora e ligada ao caminho da plataforma.

## Etapa 6 · Demonstração interativa. No ar em 10/12/2026

Feito. Página `demonstracao/`, gerada por `ferramentas/gerar_demonstracao.py`. Detalhes no CLAUDE.md, na entrada de 10/12/2026.

A loja fictícia com as duas perspectivas, a do consumidor e a da plataforma, depois equivalência de valor funcional e custo de saída.

## Etapa 7 · Observatório e acervo

Itens 1 e 2 no ar em 10/12/2026, na página `observatorio/` e no caderno. Item 3 no ar em 10/12/2026, em `colunas/`, com as 55 colunas do PDF mandado pelo autor. O item 4 saiu do plano, porque o autor mandou deixar a jurisprudência de fora.

1. Observatório. Os casos comentados classificados pelas situações de a a k e pelas sete perdas, com cadência mensal.
2. Relatos como indício. Relatos do mural podem originar casos depois de conferidos. As respostas das plataformas entram como dado sobre o mecanismo de governança.
3. Colunas Tecnolegal incorporadas ao acervo.
4. Arquivo de decisões em antecedentes materiais, convergências e recepção expressa.

## Etapa 8 · Voz e cultura

1. Áudio e vídeo. Aulas de cinco minutos e Siga a skin narrada.
2. A economia digital fora das telas, com epígrafes e HQs como ponte, sem imagens de obras de terceiros.
