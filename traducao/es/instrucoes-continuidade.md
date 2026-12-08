# Leitura de continuidade da tese em espanhol

Ordem do autor de 08/12/2026. A tradução espanhola da tese foi feita em 07/12/2026 por tradutores paralelos, segmento a segmento. Ela precisa ficar pronta como texto contínuo, como um jurista latino-americano leria um livro acadêmico, antes de virar PDF. Esta leitura faz para o espanhol o que a leitura de continuidade de 12/11/2026 fez para o inglês.

## Ferramenta

- `python3 ferramentas/es/continuidade.py ler <seção> --pt` imprime a seção em espanhol, na ordem da página, segmento a segmento, cada um com a chave entre colchetes e o original português (PT) logo abaixo. Corpo e notas de rodapé vêm juntos, na ordem da página.
- Se a saída vier cortada, redirecione para um arquivo em `/tmp` e leia em pedaços com o Read, até cobrir tudo.
- `python3 ferramentas/es/continuidade.py gravar <revisor> < correcoes.jsonl` grava as correções. Uma linha por segmento, `{"k": "<chave>", "es": "<texto inteiro corrigido>"}`. O texto vai inteiro, não só o trecho mudado. As marcas numeradas (`<1>`, `</1>`, `<2/>`) têm de ficar exatamente como no segmento, na mesma quantidade, ou a linha é recusada. O `<revisor>` é o nome que a sua tarefa lhe deu.
- Grave aos poucos, a cada seção, e não tudo no fim. Gravar de novo o mesmo segmento vale, e a última gravação vence.
- Não edite nenhum outro arquivo do repositório. Não rode `gerar_site.py` nem `gerar_es.py`. Não faça commit.

## Autoridade

1. `traducao/es/glossario.md`, que fixa os termos. Leia antes de começar.
2. O original português, que é o texto autêntico.
3. O uso jurídico latino-americano corrente.

Espanhol neutro latino-americano, acadêmico, legível de México a Argentina. Sem voseo, sem vosotros, sem regionalismo.

## O que procurar

Leitura integral. Leia cada parágrafo e cada nota do seu trecho, em ordem, do começo ao fim. Nada de amostragem nem de leitura por busca.

- Sentido trocado, ressalva perdida, negação invertida, modal enfraquecido ou reforçado (pode, deve, tende a, em regra).
- Omissão ou acréscimo em relação ao português.
- Falsos cognatos e portunhol. Em especial `apenas`, que em português é solamente e em espanhol é casi no (o espanhol pede solo, solamente, únicamente, nada más que), `desde que` condicional (siempre que, con tal de que), `enquanto` traduzido por en cuanto quando é mientras ou como, `todavia` (sin embargo), `ainda` (aún, todavía), `acordar`, `contestar`, `exquisito`, `propina`, `oficina`, `polvo`, `rato`, `borrar`, `cena`, `cuadro`, `latir`, `largo`, `pronto`, `vaso`, `brincar`, `esquisito`, `prejuízo` (perjuicio, daño), `aceitar` (aceptar).
- Gênero e regência que vazam do português (el análisis, el origen, el viaje e todo -aje masculino, la sal, la leche, el dolor, la nariz, la sangre, el puente, el árbol, la señal). Crase e preposição portuguesa (a, à, em) que ficou. Colocação pronominal portuguesa (`se` entre auxiliar e verbo à brasileira, ênclise lusitana).
- Construções portuguesas que soam mal em espanhol. Gerúndio em cadeia, `vir a` + infinitivo, `ter` como haber, `vez que` (ya que, dado que), `na medida em que`, futuro do subjuntivo (quando houver → cuando haya), infinitivo pessoal.
- Termo técnico traduzido de dois jeitos no seu trecho, ou fora do glossário.
- Remissões internas incoerentes (como se vio en la sección X, el primero, el segundo, el anterior), conectivos entre parágrafos que não fazem a ligação do português, frase partida pela divisão em segmentos, repetição mecânica do mesmo começo de frase em parágrafos seguidos.
- Notas de rodapé com forma diferente das vizinhas.
- Acentuação (solo sem acento, este, ese e aquel sem acento, qué, cuál, cómo e dónde nas interrogativas indiretas), sinal de abertura ¿ e ¡ em toda pergunta e exclamação traduzida.
- Português que ficou sem tradução, salvo título de obra, citação que a tese dá em português de outro autor brasileiro e que a tradução decidiu manter, nome de lei e nome de órgão na primeira menção.

## O que não fazer

- Não reescreva o que está bom. O tom é acadêmico, fluente e fiel, e a voz do autor, em primeira pessoa quando o original usa, fica.
- A pontuação da tese é preservada. Aqui pode haver ponto e vírgula, dois pontos e travessão, porque é a tese.
- Citações que a tese traz em inglês ou em outra língua estrangeira ficam como estão. Citação que a tese traz em espanhol fica como está.
- Referências entre parênteses (Autor, ano, p. n), marcas de página, chamadas de nota, endereços, números de lei e de artigo não mudam.
- Títulos de obras na referência e nas notas ficam no idioma original.
- Não troque escolha legítima de estilo por outra equivalente. Só corrija o que está errado, estranho ou incoerente.

## Relatório

No fim, relate em português, em poucas linhas, as seções lidas (todas, ou quais não), quantos segmentos gravou, os problemas recorrentes e até cinco exemplos de antes e depois. Diga com honestidade o que não foi lido.
