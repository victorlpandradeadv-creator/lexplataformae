"""As obras anteriores à tese, no mesmo formato do texto integral. Expansão de 18/12/2026, por ordem do autor.

A monografia de graduação (2018) e a dissertação de mestrado (2021) entram seção por seção, com o texto do
original extraído por ferramentas/extrair_obras.py. Os PDFs ficam no repositório institucional da UNESP, e o
site aponta para lá. Entram também a página das obras, que mostra a genealogia das três, e as fichas dos
conceitos que nascem nas duas obras anteriores.
"""
import html
import json
import re

DATA = "18/12/2026"
DATA_LONGA = "18 de dezembro de 2026"

OBRAS = {
    "monografia": {
        "rotulo": "Monografia",
        "ano": "2018",
        "curto": "Indicações de procedência",
        "titulo": "Indicações de procedência contemporâneas: o paradigma brasileiro frente à gestão privada de direitos coletivos de propriedade intelectual",
        "tipo": "Trabalho de conclusão de curso (graduação em Direito)",
        "handle": "https://hdl.handle.net/11449/349037",
        "orientacao": "Luciana Lopes Canavez",
        "apoio": "Pesquisa realizada com apoio da Fundação de Amparo à Pesquisa do Estado de São Paulo (FAPESP).",
        "chamada": "Quem governa o acesso a um direito coletivo que não é seu",
        "lead": ("A primeira obra estuda as indicações de procedência brasileiras e as entidades privadas que passaram a administrá-las. "
                 "É nela que aparece a titularidade líquida, um direito que nasce do fato de produzir e que só existe enquanto o fato existe. "
                 "E é nela que se documenta, pela primeira vez, um gestor que sobe a régua de acesso a um direito que não lhe pertence."),
        "abnt": ("ANDRADE, Victor Luiz Pereira de. <b>Indicações de procedência contemporâneas</b>: o paradigma brasileiro frente à gestão "
                 "privada de direitos coletivos de propriedade intelectual. 2018. 341 f. Trabalho de Conclusão de Curso (Graduação em Direito) "
                 "- Faculdade de Ciências Humanas e Sociais, Universidade Estadual Paulista (UNESP), Franca, 2018."),
    },
    "dissertacao": {
        "rotulo": "Dissertação",
        "ano": "2021",
        "curto": "A constitucionalização da P.I.",
        "titulo": "A constitucionalização da propriedade industrial: tendo em vista o interesse social e o desenvolvimento tecnológico e econômico do Brasil",
        "tipo": "Dissertação (mestrado em Direito)",
        "handle": "http://hdl.handle.net/11449/216223",
        "orientacao": "Luciana Lopes Canavez",
        "apoio": "O presente trabalho foi realizado com apoio da Coordenação de Aperfeiçoamento de Pessoal de Nível Superior - Brasil (CAPES).",
        "chamada": "Por que a Constituição condiciona a propriedade industrial",
        "lead": ("A segunda obra lê o art. 5º, XXIX, da Constituição pela letra, pelos valores, pelo sistema, pelo Supremo Tribunal Federal e pelos "
                 "debates da Assembleia Nacional Constituinte. Conclui que a propriedade industrial é reconhecida, mas condicionada ao interesse social "
                 "e ao desenvolvimento do país. É o fundamento da função social da propriedade intelectual que a tese aplica às plataformas."),
        "abnt": ("ANDRADE, Victor Luiz Pereira de. <b>A constitucionalização da propriedade industrial</b>: tendo em vista o interesse social e o "
                 "desenvolvimento tecnológico e econômico do Brasil. 2021. 255 f. Dissertação (Mestrado em Direito) - Faculdade de Ciências Humanas "
                 "e Sociais, Universidade Estadual Paulista (UNESP), Franca, 2021."),
        "livro": ("A dissertação deu origem ao livro <i>Propriedade industrial na Constituição: interesse social e desenvolvimento</i> "
                  "(Curitiba, Juruá, 2022). O texto que está aqui é o da dissertação, depositada no repositório da UNESP."),
    },
}

# Começos de letras de canção citadas nas obras, que o site não reproduz.
LETRAS_FORA = ["Deu um arrocho no peito"]

COLUNAS_FRANCA = [
    ("A quem pertence o nome Franca?", "colunas/a-quem-pertence-o-nome-franca/"),
    ("Quando Franca entra no mapa", "colunas/quando-franca-entra-no-mapa/"),
    ("201 anos da Franca", "colunas/201-anos-da-franca-diamantes-cafes-calcados-e-o-futuro-do/"),
]

# Fichas dos conceitos que nascem nas obras anteriores. Cada definição é literal e vem do corpus, pela frase que abre e pela que fecha.
def selo(nome, texto=None):
    """Selo da obra anterior. O nome curto à vista, com a cor da obra, e o tipo e o ano só no title.
    Por ordem do autor de 19/12/2026, o site deixa de repetir Monografia de 2018 e Dissertação de 2021."""
    o = OBRAS[nome]
    return f'<span class="selo-obra selo-{nome}" title="{o["rotulo"]} de {o["ano"]}">{texto or o["curto"]}</span>'


FICHAS = [
    {
        "id": "titularidade-liquida",
        "nome": "Titularidade líquida",
        "obra": "monografia",
        "pergunta": "De quem é um direito que só existe enquanto você continua fazendo o que o criou?",
        "trechos": [("3-2-1", "A LPI confere às indicações de procedência", "notoriedade (BRASIL, 1996)."),
                    ("3-2-2", "Para Pontes de Miranda, as indicações", "da criação intelectual” (MIRANDA, 1956, p. 196)."),
                    ("3-2-2", "Além disso, o ente não possui pessoa", "“titularidade líquida”.")],
        "simples": [
            "Há direitos que não se compram nem se recebem de alguém. Eles nascem de um fato. Na indicação de procedência, o direito de usar o nome do lugar nasce do ato de produzir ali, no lugar que ficou conhecido por aquela produção.",
            "Por isso a titularidade é líquida. Ela existe enquanto o fato existe e varia com ele. Quem se estabelece no lugar e passa a produzir se torna titular. Quem para de produzir deixa de ser. Ninguém vende essa posição, ninguém a transfere e ninguém a perde só por deixar de usar o nome.",
            "O direito é sempre do titular. Mas quem governa a estrutura que dá acesso a ele é outra pessoa. Na indicação de procedência, é a entidade que pediu o registro e administra o selo. Ela não é dona do nome, atua só como substituta processual, e ainda assim pode impor credenciamento, associação, auditoria e regulamento, subindo a régua de acesso a um direito que não lhe pertence.",
        ],
        "ponte": [
            "A mesma estrutura aparece no Objeto Imaterial de Consumo. O direito à fruição é do consumidor, que pagou por ela. Quem governa a estrutura que dá acesso a esse direito é o fornecedor. A relação é simétrica. De um lado, um gestor de um direito de propriedade intelectual. Do outro, um gestor de feixes de fruição.",
            "Nos dois lados, o problema não está em uma exigência isolada. Está no poder continuado de quem governa a estrutura de mudar as condições de acesso a um direito que é do outro. É o que liga a titularidade líquida ao feixe de fruição governada, à equivalência de valor funcional e à Lex Plataformae.",
        ],
        "relacionados": ["feixe-de-fruicao-governada", "equivalencia-de-valor-funcional", "lex-plataformae", "teleologia-abusiva", "autometria"],
        "ler": [("monografia", "3-2-1"), ("monografia", "3-2-2"), ("monografia", "4-1-1-2"), ("monografia", "5")],
    },
    {
        "id": "microrregulacao-privada",
        "nome": "Microrregulação privada",
        "obra": "monografia",
        "pergunta": "E quando a regra que vale não é a regra que foi registrada?",
        "trechos": [("3-2-3", "A ausência de uma previsão normativa", "através dos estudos de caso."),
                    ("4-1-1-2", "Em segundo lugar, o órgão", "diferentes entre si")],
        "simples": [
            "A indicação de procedência é registrada no INPI com um regulamento de uso. Esse é o documento público, que qualquer pessoa pode conferir. Mas a lei não diz como esse regulamento pode ser mudado depois.",
            "No vazio, a entidade que administra a indicação passa a mudar as regras por conta própria. No caso de Franca, o regulamento registrado e o regulamento exigido na prática conviviam, com normas diferentes entre si. O produtor que conferisse o documento oficial não saberia o que de fato lhe seria cobrado.",
            "É uma regulação feita por um ente privado, sobre um direito que é de outros, longe do controle que o registro deveria garantir. Contraria a segurança jurídica que o próprio registro existe para dar.",
        ],
        "ponte": [
            "As plataformas fazem o mesmo com os termos de uso. Há o texto publicado e há a regra aplicada pelo sistema, que muda sem aviso e sem rastro. A microrregulação privada é o embrião documentado do que o site chama de Lex Plataformae.",
            "A própria monografia descreve o antídoto pelo direito comparado. Na lei espanhola de 2003, as decisões do órgão gestor são públicas e impugnáveis, e a gestão fica separada do controle. É a ideia que reaparece, para as plataformas, na auditabilidade aberta.",
        ],
        "relacionados": ["lex-plataformae", "auditabilidade-aberta", "transparencia-performatica", "titularidade-liquida"],
        "ler": [("monografia", "3-2-3"), ("monografia", "3-2-3-1"), ("monografia", "4-1-1-2"), ("monografia", "4-1-3-1")],
    },
    {
        "id": "indicacao-de-procedencia-nao-primaria",
        "nome": "Indicação de procedência não primária",
        "obra": "monografia",
        "pergunta": "O que acontece quando a fama de um lugar vem da indústria, e não da terra?",
        "trechos": [("4", "Objeto de atenção especial neste estudo", "em outros países")],
        "simples": [
            "Vinho, café e queijo dependem da matéria-prima do lugar. Calçado, couro acabado, doces de confeitaria e serviços digitais não. A fama desses lugares vem de como se produz ali, e não do que a terra dá.",
            "A lei brasileira admite indicações de procedência para esses produtos e serviços sem nenhuma restrição. O problema aparece quando elas são administradas como se fossem denominações de origem, com controle de qualidade rígido. Uma cidade com centenas de fábricas, cada uma produzindo coisas diferentes, não cabe num padrão único.",
            "O resultado, nos casos estudados, é uma indicação que existe no papel e quase não é usada, porque só quem tem estrutura para se adequar consegue usá-la. Os pequenos produtores, titulares do mesmo direito, ficam de fora.",
        ],
        "ponte": [
            "A exclusão dos pequenos por exigência de adequação é a mesma que o site descreve na concorrência sob as plataformas. Quem não consegue cumprir a régua sai do mercado ou passa a depender de quem consegue.",
        ],
        "relacionados": ["titularidade-liquida", "microrregulacao-privada", "lex-plataformae"],
        "ler": [("monografia", "4"), ("monografia", "4-1"), ("monografia", "4-1-1"), ("monografia", "4-1-3"), ("monografia", "5")],
    },
    {
        "id": "clausula-finalistica",
        "nome": "Cláusula finalística do art. 5º, XXIX",
        "obra": "dissertacao",
        "pergunta": "A Constituição protege a propriedade industrial sem condição nenhuma?",
        "trechos": [("6", "Em outras palavras, a Constituição", "irrevogavelmente condicionada."),
                    ("6", "Conclui-se, portanto, pela corroboração", "desenvolvimento tecnológico e econômico do Brasil.")],
        "simples": [
            "O art. 5º, XXIX, da Constituição garante patentes, desenhos industriais, marcas, nomes de empresas e outros signos distintivos. Mas termina com uma condição. A proteção existe tendo em vista o interesse social e o desenvolvimento tecnológico e econômico do país.",
            "Essas palavras não são enfeite. Elas dizem para que a proteção existe e, por isso, até onde ela vai. A propriedade industrial é reconhecida, mas condicionada. Uma lei que a proteja contra o interesse social e o desenvolvimento do país perde o apoio da Constituição.",
            "Os debates da Assembleia Nacional Constituinte mostram de onde veio a condição. Ela foi a síntese possível entre quem queria limites duros às patentes, para proteger a indústria nacional, e quem temia que o Brasil fechasse as portas ao capital estrangeiro.",
        ],
        "ponte": [
            "É a cláusula que sustenta a função social da propriedade intelectual nas plataformas. Quando o fornecedor invoca propriedade intelectual para fechar a fruição do que o consumidor comprou, a exclusividade precisa responder à finalidade que a Constituição lhe deu.",
        ],
        "relacionados": ["funcao-social-da-pi", "garantia-institucional", "equivalencia-de-valor-funcional"],
        "ler": [("dissertacao", "4"), ("dissertacao", "4-1"), ("dissertacao", "4-2"), ("dissertacao", "5"), ("dissertacao", "6")],
    },
    {
        "id": "garantia-institucional",
        "nome": "Garantia institucional da propriedade industrial",
        "obra": "dissertacao",
        "pergunta": "A quem se dirige a proteção constitucional da propriedade industrial?",
        "trechos": [("6", "Mais adiante, portanto, em interpretação", "garantia institucional de caráter fundamental."),
                    ("6", "Como se depreende da própria literalidade", "seu caráter original, sua essência fundamental.")],
        "simples": [
            "Uma garantia institucional não protege só uma pessoa. Protege um instituto inteiro, com a sua essência e a sua finalidade. O destinatário principal é o legislador, que não pode desfigurar o instituto por lei ordinária.",
            "No caso da propriedade industrial, a Constituição foi além. Ao garantir o instituto, acrescentou o núcleo que o define, o interesse social e o desenvolvimento do país. A finalidade faz parte da essência protegida.",
        ],
        "ponte": [
            "Por isso a finalidade não vale só contra o legislador. Vale também para quem interpreta e aplica a propriedade intelectual entre particulares, inclusive quando uma plataforma a usa para governar a fruição do consumidor.",
        ],
        "relacionados": ["clausula-finalistica", "funcao-social-da-pi"],
        "ler": [("dissertacao", "4-3"), ("dissertacao", "6"), ("monografia", "3-1")],
    },
]

# Diálogos de cada seção das obras com o resto do site.
DIALOGOS = {
    "monografia": {
        "2-1-4": [("Os tratados lidos na dissertação", "dissertacao/2-1-1/")],
        "2-2": [("Vulnerabilidade semiótica", "conceitos/vulnerabilidade-semiotica/"), ("Você confiou num perfil com selo de verificado. Quem conferiu?", "siga/selo/")],
        "3-1": [("Garantia institucional da propriedade industrial", "conceitos/garantia-institucional/"), ("A dissertação, capítulo 4", "dissertacao/4/")],
        "3-1-1": [("Cláusula finalística do art. 5º, XXIX", "conceitos/clausula-finalistica/"), ("Função social da propriedade intelectual", "conceitos/funcao-social-da-pi/"), ("A dissertação, conclusões", "dissertacao/6/")],
        "3-2-1": [("Titularidade líquida", "conceitos/titularidade-liquida/"), ("Feixe de fruição governada", "conceitos/feixe-de-fruicao-governada/")],
        "3-2-2": [("Titularidade líquida", "conceitos/titularidade-liquida/"), ("Outros signos distintivos, na dissertação", "dissertacao/3-3-5/")],
        "3-2-3": [("Microrregulação privada", "conceitos/microrregulacao-privada/")],
        "3-2-3-1": [("Microrregulação privada", "conceitos/microrregulacao-privada/"), ("Auditabilidade aberta", "conceitos/auditabilidade-aberta/"), ("Regras privadas, enforcement e a governança da plataforma", "tese/4-2-4/"), ("O STF e o art. 5º, XXIX, na dissertação", "dissertacao/4-4/")],
        "3-4": [("Marcas, na dissertação", "dissertacao/3-3-3/")],
        "4": [("Indicação de procedência não primária", "conceitos/indicacao-de-procedencia-nao-primaria/")],
        "4-1-1": COLUNAS_FRANCA + [("Titularidade líquida", "conceitos/titularidade-liquida/")],
        "4-1-1-2": [("Microrregulação privada", "conceitos/microrregulacao-privada/"), ("Titularidade líquida", "conceitos/titularidade-liquida/")] + COLUNAS_FRANCA[:1],
        "4-1-1-3": COLUNAS_FRANCA[:2],
        "4-1-3-1": [("Microrregulação privada", "conceitos/microrregulacao-privada/")],
        "5": [("Titularidade líquida", "conceitos/titularidade-liquida/"), ("Indicação de procedência não primária", "conceitos/indicacao-de-procedencia-nao-primaria/"), ("A concorrência sob as plataformas", "plataformas/concorrencia/")],
    },
    "dissertacao": {
        "2-1": [("A mutação da concorrência a partir da propriedade intelectual", "tese/3-2-4/")],
        "2-1-1": [("Os tratados na monografia", "monografia/2-1-4/"), ("A mutação da concorrência a partir da propriedade intelectual", "tese/3-2-4/")],
        "2-2": [("A mutação da concorrência a partir da propriedade intelectual", "tese/3-2-4/")],
        "3-3-3": [("Indicação de procedência e marca, na monografia", "monografia/3-4/")],
        "3-3-5": [("A monografia inteira, sobre indicações de procedência", "monografia/"), ("Titularidade líquida", "conceitos/titularidade-liquida/"), ("Da tensão entre exclusividade, proteção do consumidor e integridade dos OICs", "tese/6-5-2/")],
        "4": [("Cláusula finalística do art. 5º, XXIX", "conceitos/clausula-finalistica/"), ("Função social da propriedade intelectual", "conceitos/funcao-social-da-pi/")],
        "4-1": [("Cláusula finalística do art. 5º, XXIX", "conceitos/clausula-finalistica/")],
        "4-2": [("Da função social da propriedade intelectual em plataformas de OIC", "tese/6-5-3/")],
        "4-2-1": [("Da função social da propriedade intelectual em plataformas de OIC", "tese/6-5-3/")],
        "4-2-2": [("Da função social da propriedade intelectual em plataformas de OIC", "tese/6-5-3/")],
        "4-3": [("Garantia institucional da propriedade industrial", "conceitos/garantia-institucional/"), ("A matriz constitucional da defesa do consumidor", "tese/6-1-1/"), ("A eficácia horizontal dos direitos fundamentais", "tese/6-1-2/")],
        "4-4": [("O INPI não exerce jurisdição, na monografia", "monografia/3-2-3-1/")],
        "5": [("Cláusula finalística do art. 5º, XXIX", "conceitos/clausula-finalistica/"), ("O Vanguard e as fronteiras da soberania", "tese/6-1-2-1/")],
        "5-2-3": [("Capitalismo industrial e tecnofeudalismo", "tese/3-2-1/")],
        "6": [("Cláusula finalística do art. 5º, XXIX", "conceitos/clausula-finalistica/"), ("Garantia institucional da propriedade industrial", "conceitos/garantia-institucional/"), ("Compatibilização entre o CDC e a propriedade intelectual", "tese/7-1-1-9/"), ("Da função social da propriedade intelectual em plataformas de OIC", "tese/6-5-3/")],
    },
}

def tipo_dialogo(href):
    """Rótulo de tipo de cada ligação do Esta seção conversa com, no molde das leituras dos casos. Ordem do autor de 19/12/2026."""
    raiz = href.split("/")[0]
    if raiz in OBRAS:
        return selo(raiz, "Obra")
    rot = {"conceitos": "Conceito", "tese": "Tese", "siga": "Caso", "casos": "Caso", "plataformas": "Plataformas", "colunas": "Coluna"}.get(raiz, "Leia")
    return f'<span class="leitura-tipo">{rot}</span>'


# Casos comentados que ganham as fichas das obras anteriores nas leituras do caso (ligar_casos, em gerar_site.py).
CASOS_FICHAS = {
    "impressora-hp": ["conceitos/titularidade-liquida/", "conceitos/microrregulacao-privada/", "conceitos/clausula-finalistica/"],
    "explicou-e-nao-orientou": ["conceitos/microrregulacao-privada/"],
    "direito-de-recusar": ["conceitos/titularidade-liquida/", "conceitos/microrregulacao-privada/"],
    "reembolso-punido": ["conceitos/titularidade-liquida/"],
}

# As páginas atuais do site que ganham o Leia também das obras anteriores, pelo mecanismo das ampliações ligadas.
AMPLIACOES = [
    {"id": "obra-dissertacao", "href": "dissertacao/", "ancora": "", "data": DATA, "explica": f"Obra anterior à tese, integrada ao site em {DATA_LONGA}.",
     "leigo": "Por que a Constituição condiciona a propriedade intelectual?",
     "nome": "A constitucionalização da P.I.",
     "frase": "A obra que a tese cita no 6.5, seção por seção, com a leitura da Constituinte e do Supremo Tribunal Federal.",
     "paginas": ["tese/6-5/", "tese/6-5-1/", "tese/6-5-2/", "tese/6-5-3/", "tese/7-1-1-9/", "tese/6-1-1/", "tese/3-2-4/", "conceitos/funcao-social-da-pi/",
                 "doutrina/propriedade-intelectual/", "doutrina/ordem-constitucional/", "roteiro/j/", "legislacao/"]},
    {"id": "conceito-clausula-finalistica", "href": "conceitos/clausula-finalistica/", "ancora": "", "data": DATA, "explica": f"Conceito da dissertação de 2021, integrado ao site em {DATA_LONGA}.",
     "leigo": "A Constituição protege a propriedade industrial sem condição nenhuma?",
     "nome": "Cláusula finalística do art. 5º, XXIX",
     "frase": "A propriedade industrial reconhecida, mas condicionada ao interesse social e ao desenvolvimento do país.",
     "paginas": ["tese/6-5-2/", "tese/6-5-3/", "tese/7-1-1-9/", "conceitos/funcao-social-da-pi/", "doutrina/propriedade-intelectual/", "roteiro/j/"]},
    {"id": "conceito-titularidade-liquida", "href": "conceitos/titularidade-liquida/", "ancora": "", "data": DATA, "explica": f"Conceito da monografia de 2018, ligado às plataformas em {DATA_LONGA}.",
     "leigo": "De quem é um direito que só existe enquanto você continua fazendo o que o criou?",
     "nome": "Titularidade líquida",
     "frase": "O direito é do titular, mas quem limita o acesso é quem governa a estrutura. Na indicação de procedência e no OIC.",
     "paginas": ["problemas/servico-piorou/", "problemas/exclusivo-voltou/", "problemas/trabalho-por-app/", "problemas/regras-escondidas/", "problemas/vendo-na-plataforma/",
                 "plataformas/produtividade-gig-economy/", "plataformas/administracao-de-confianca/", "plataformas/concorrencia/", "plataformas/consumidor-equiparado/",
                 "conceitos/feixe-de-fruicao-governada/", "conceitos/equivalencia-de-valor-funcional/", "conceitos/teleologia-abusiva/", "conceitos/lex-plataformae/",
                 "conceitos/autometria/", "doutrina/objeto/", "doutrina/lei-da-plataforma/"] + [c[1] for c in COLUNAS_FRANCA]},
    {"id": "conceito-microrregulacao-privada", "href": "conceitos/microrregulacao-privada/", "ancora": "", "data": DATA, "explica": f"Conceito da monografia de 2018, ligado às plataformas em {DATA_LONGA}.",
     "leigo": "E quando a regra que vale não é a regra que foi registrada?",
     "nome": "Microrregulação privada",
     "frase": "O gestor que muda as regras de um direito alheio, longe do controle do registro. O embrião da Lex Plataformae.",
     "paginas": ["problemas/regras-escondidas/", "conceitos/lex-plataformae/", "conceitos/auditabilidade-aberta/", "conceitos/transparencia-performatica/",
                 "tese/4-2-4/", "doutrina/lei-da-plataforma/", "doutrina/auditabilidade/"] + [c[1] for c in COLUNAS_FRANCA]},
    {"id": "obra-monografia", "href": "monografia/", "ancora": "", "data": DATA, "explica": f"Obra anterior à tese, integrada ao site em {DATA_LONGA}.",
     "leigo": "A quem pertence o nome de uma cidade famosa pelo que produz?",
     "nome": "Indicações de procedência",
     "frase": "Franca, Pelotas, Porto Digital, Vale do Sinos e Vale dos Vinhedos, e as entidades que passaram a administrar um direito coletivo.",
     "paginas": [c[1] for c in COLUNAS_FRANCA] + ["siga/selo/"]},
    {"id": "obras", "href": "obras/", "ancora": "", "data": DATA, "explica": f"Página das obras, criada em {DATA_LONGA}.",
     "leigo": "De onde vem esta pesquisa?",
     "nome": "Três obras, um mesmo problema",
     "frase": "As três obras, na íntegra e ligadas entre si.",
     "paginas": ["autor/", "tese/"]},
]


DATA_REVISAO = "19/12/2026"
# Revisão de escrita das obras anteriores, autorizada pelo autor em 18/12/2026, e correção dos pontos de conteúdo,
# autorizada em 19/12/2026. A edição exposta no site é ampliada, revista e atualizada nessa data.
# Cada item é (obra, contexto, errado, certo). O contexto localiza o trecho no HTML do corpus. Dentro do parêntese da
# citação a correção entra sem marca ("sem marca"), para o balão achar a entrada, que já mostra a referência certa.
REVISOES = [
    ("dissertacao", "circunstâncias nas quais nas quais", "nas quais nas quais", "nas quais"),
    ("dissertacao", "produtos de melhoramento genérico", "genérico", "genético"),
    ("dissertacao", "como propõe a autora Amartya Sen", "a autora", "o autor"),
    ("dissertacao", "Karin Grau-Kuntz, autor que", "autor que", "autora que"),
    ("dissertacao", "jurisprudência do Superior Tribunal Federal", "Superior Tribunal Federal", "Supremo Tribunal Federal"),
    ("dissertacao", "promovido pelo Supremo Tribunal de Justiça", "Supremo Tribunal de Justiça", "Supremo Tribunal Federal"),
    ("dissertacao", "cumprisse realizada a promessa realizada", "cumprisse realizada a promessa", "cumprisse a promessa"),
    ("dissertacao", "Hasencleveer", "Hasencleveer", "Hasenclever", "sem marca"),
    ("dissertacao", "LUNARDI; DIMITRI", "DIMITRI", "DIMOULIS", "sem marca"),
    ("dissertacao", "BRASIIL", "BRASIIL", "BRASIL", "sem marca"),
    ("dissertacao", "Ação Direta de Constitucionalidade", "Ação Direta de Constitucionalidade", "Ação Direta de Inconstitucionalidade"),
    ("dissertacao", "Norvartis", "Norvartis", "Novartis"),
    ("dissertacao", "José Elias Muramad", "Muramad", "Murad"),
    ("dissertacao", "Neilton Friedrich", "Neilton", "Nelton"),
    ("dissertacao", "torna o reconhecimento das patentes cria", "torna o reconhecimento das patentes cria", "faz com que o reconhecimento das patentes crie"),
    ("dissertacao", "na segunda deste trabalho", "na segunda deste", "na segunda seção deste"),
    ("dissertacao", "longa e ardilosa luta", "ardilosa", "árdua"),
    ("dissertacao", "Convenções de Berna (1883) e de Paris (1886)", "Berna (1883) e de Paris (1886)", "Berna (1886) e de Paris (1883)"),
    # Pontos de conteúdo, corrigidos por ordem do autor de 19/12/2026.
    ("dissertacao", "Constituição dos Estados Unidos da América, promulgada em 4 de julho de 1776", "promulgada em 4 de julho de 1776", "assinada em 17 de setembro de 1787"),
    ("dissertacao", "Masson de Puitneuf C. Musard, de 1936", "1936", "1836"),
    ("dissertacao", "a Lei nº 11.529, de 30 de novembro de 2011", "11.529", "12.529"),
    ("dissertacao", "o Poder Executivo emite um Decreto Legislativo", "o Poder Executivo emite", "o Congresso Nacional edita"),
    ("dissertacao", "discurso de Marta Martinez", "Marta", "Mara"),
    ("dissertacao", "Estado americano, George Schultz", "Schultz", "Shultz"),
    ("dissertacao", "Contudo, Schultz não", "Schultz", "Shultz"),
    ("dissertacao", "constituinte Onofre Correia", "Correia", "Corrêa"),
    ("dissertacao", "os vinte e dois discursos individuais", "vinte e dois", "vinte e um"),
]
# Notas sem conteúdo no original (o marcador de rascunho da 117 e a 131, vazia no próprio PDF). A chamada e a nota saem.
NOTAS_SUPRIMIDAS = {"dissertacao": {"117", "131"}}


def _revisar(h, itens):
    for ctx, errado, certo, *op in itens:
        if not errado or ctx not in h:
            continue
        if op and op[0] == "sem marca":
            h = h.replace(ctx, ctx.replace(errado, certo, 1))
            continue
        marca = (f'<ins class="correcao" title="Revisão de {DATA_REVISAO}. O texto original registra {html.escape(errado, quote=True)}">'
                 f'{certo}</ins>')
        h = h.replace(ctx, ctx.replace(errado, marca, 1))
    return h


def carregar(g, nome):
    arq = g.RAIZ / "dados" / f"corpus-{nome}.json"
    if not arq.exists():
        return None
    c = json.loads(arq.read_text(encoding="utf-8"))
    itens = [r[1:] for r in REVISOES if r[0] == nome]
    fora = NOTAS_SUPRIMIDAS.get(nome, set())
    for s in c["secoes"]:
        if s["slug"] == "referencias":
            continue
        for b in s["blocos"]:
            b["html"] = _revisar(b["html"], itens)
            for n in fora:
                b["html"] = re.sub(r'<sup class="nota-ref"[^>]*>(?:(?!</sup>).)*?>' + n + r'<(?:(?!</sup>).)*</sup>', "", b["html"])
        s["notas"] = [dict(n, html=_revisar(n["html"], itens)) for n in s.get("notas", []) if n["n"] not in fora]
    return c


def plano(h):
    h = re.sub(r'<span class="pg-marca"[^>]*>[^<]*</span>', " ", h)
    h = re.sub(r'<sup class="nota-ref">.*?</sup>', "", h)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", h))).strip()


def rotulo(sec):
    t = sec["titulo"]
    if not sec["n"]:
        return t.capitalize() if t.isupper() else t
    if t.isupper():
        t = t[:1] + t[1:].lower()
    return f'{sec["n"]} {t}'


def paginas_dos_blocos(sec):
    """A página em que cada bloco começa, pela marca de página que vem antes ou dentro dele."""
    atual = sec["pagina_inicio"]
    saida = []
    for b in sec["blocos"]:
        m = re.match(r'\s*<span class="pg-marca" id="p(\d+)"', b["html"])
        if m:
            atual = int(m.group(1))
        ini = atual
        marcas = [int(x) for x in re.findall(r'id="p(\d+)"', b["html"])]
        fim = marcas[-1] if marcas else ini
        saida.append((ini, fim))
        if marcas:
            atual = marcas[-1]
    return saida


def trecho(corpus, slug, comeco, fim):
    sec = next(s for s in corpus["secoes"] if s["slug"] == slug)
    for b, (ini, _) in zip(sec["blocos"], paginas_dos_blocos(sec)):
        texto = plano(b["html"])
        a = texto.find(comeco)
        if a < 0:
            continue
        z = texto.find(fim, a)
        assert z >= 0, f"fim do trecho não encontrado em {slug}: {fim}"
        # A página exata do começo do trecho, pelas marcas que vêm antes dele no bloco.
        pag = ini
        bruto = b["html"]
        for m in re.finditer(r'id="p(\d+)"', bruto):
            if len(plano(bruto[:m.start()])) <= a:
                pag = int(m.group(1))
        return texto[a:z + len(fim)], pag, sec
    raise AssertionError(f"trecho não encontrado em {slug}: {comeco}")


def gerar(g):
    corpora = {n: carregar(g, n) for n in OBRAS}
    if not all(corpora.values()):
        return False
    g.OBRAS_URLS.extend([f"{g.BASE}/obras/"])
    for nome, corpus in corpora.items():
        gerar_obra(g, nome, corpus)
    gerar_fichas(g, corpora)
    gerar_pagina_obras(g, corpora)
    gerar_autores_obras(g, corpora)
    return True


def referencia_html(g, obra):
    return (f'<section class="bloco como-citar"><h2>Como citar</h2><p>{obra["abnt"]} Disponível em: '
            f'<a href="{obra["handle"]}">{g.esc(obra["handle"])}</a>.</p>'
            f'<p class="pequeno">Orientação de {g.esc(obra["orientacao"])}. {g.esc(obra["apoio"])}</p></section>')


def gerar_obra(g, nome, corpus):
    # As citações da obra se resolvem na lista de referências da própria obra (18/12/2026).
    g.REF_OBRA[0] = nome
    try:
        _gerar_obra(g, nome, corpus)
    finally:
        g.REF_OBRA[0] = None


def _gerar_obra(g, nome, corpus):
    obra = OBRAS[nome]
    pasta = g.SAIDA / nome
    pasta.mkdir(exist_ok=True)
    secoes = corpus["secoes"]
    g.OBRAS_URLS.extend([f"{g.BASE}/{nome}/"] + [f'{g.BASE}/{nome}/{s["slug"]}/' for s in secoes])
    marca = g.marca_acrescimo(DATA, f"Obra anterior à tese, integrada ao site em {DATA_LONGA}.")

    itens = []
    for s in secoes:
        nivel = s["n"].count(".") if s["n"] else 0
        num = g.esc(s["n"])
        tit = rotulo(s)[len(s["n"]) + 1:] if s["n"] else rotulo(s)
        itens.append(f'<li class="nivel-{nivel}"><a href="{s["slug"]}/"><span class="num num-secao">{num}</span>'
                     f'<span class="tit">{g.esc(tit)}</span></a><span class="pag ciencia">p. {s["pagina_inicio"]}</span></li>')
    resumo = corpus.get("resumo")
    bloco_resumo = ""
    if resumo and resumo.get("texto"):
        chaves = "".join(f"<li>{g.esc(k)}</li>" for k in resumo.get("palavras_chave", []))
        bloco_resumo = (f'<section class="bloco" id="resumo"><h2>Resumo</h2><p>{g.esc(resumo["texto"])}</p>'
                        f'<ul class="lugares">{chaves}</ul></section>')
    livro = f'<p>{obra["livro"]}</p>' if obra.get("livro") else ""
    corpo = (
        '<article class="folha leitura">'
        f'<header class="folha-cabeca"><p class="edicao-obra">Edição ampliada, revista e atualizada em {DATA_REVISAO}</p><p class="sobrelinha"><a href="../obras/">Obras</a> · {selo(nome)} {marca}</p>'
        f'<h1>{g.esc(obra["titulo"])}</h1>'
        f'<p class="abertura-pagina">{g.esc(obra["lead"])}</p>'
        f'<p><a class="botao" href="{obra["handle"]}">Baixar o texto integral no repositório da UNESP</a></p></header>'
        f'{bloco_resumo}'
        '<section class="bloco"><h2>Como ler aqui</h2><p>O texto de cada seção é o do original, extraído do PDF depositado na UNESP e '
        f'conferido por script. Esta é a edição ampliada, revista e atualizada em {DATA_REVISAO}. As correções de escrita e de dados aparecem marcadas, com o texto original ao passar o mouse. Os dados e as normas citados são os de {obra["ano"]}. Em Ciência, cada página impressa aparece marcada '
        'no ponto em que começa. As notas de rodapé vêm ao fim de cada seção. Ao pé de cada seção estão as páginas do site que conversam com ela.</p>'
        + livro +
        ('<p>Os anexos com os regulamentos de uso e os documentos do Comitê de Ética em Pesquisa são imagens e estão no PDF do repositório.</p>' if nome == "monografia" else "")
        + '</section>'
        + referencia_html(g, obra) +
        f'<nav class="bloco sumario" aria-label="Sumário"><h2>Sumário</h2><ol>{"".join(itens)}</ol></nav>'
        '</article>')
    jsonld = {"@context": "https://schema.org", "@type": "Thesis", "@id": f"{g.BASE}/{nome}/#obra", "name": obra["titulo"],
              "author": {"@type": "Person", "name": "Victor Luiz Pereira de Andrade"}, "datePublished": obra["ano"], "inLanguage": "pt-BR",
              "url": f"{g.BASE}/{nome}/", "sameAs": obra["handle"], "abstract": (resumo or {}).get("texto")}
    (pasta / "index.html").write_text(
        g.pagina(f'{obra["titulo"].split(":")[0]} · Lex Plataformae', obra["lead"], corpo, "../", f"{nome}/", jsonld, camada="interna", lei=False),
        encoding="utf-8")

    por_n = {s["n"]: s for s in secoes if s["n"]}
    for i, sec in enumerate(secoes):
        prefixo = "../../"
        partes_n = sec["n"].split(".") if sec["n"] else []
        anc = [por_n[".".join(partes_n[:k])] for k in range(1, len(partes_n)) if ".".join(partes_n[:k]) in por_n]
        trilha = [f'<a href="../../obras/">Obras</a>', f'<a href="../">{obra["curto"]}</a>'] + [f'<a href="../{a["slug"]}/">{g.esc(rotulo(a))}</a>' for a in anc]
        faixa = f'p. {sec["pagina_inicio"]}' + (f' a {sec["pagina_fim"]}' if sec["pagina_fim"] != sec["pagina_inicio"] else "")
        partes = []
        if sec["slug"] == "referencias":
            # Cada entrada da lista tem endereço próprio, para o balão da citação levar a ela.
            ultima = None
            for e in g.referencias_obra(nome):
                vistas = set(re.findall(r'id="p(\d+)"', "".join(partes)))
                if e["pagina"] != ultima and str(e["pagina"]) not in vistas:
                    partes.append(f'<p class="marca-solta"><span class="pg-marca" id="p{e["pagina"]}">p. {e["pagina"]}</span></p>')
                    ultima = e["pagina"]
                partes.append(f'<p id="{e["id"]}" data-ref="p. {e["pagina"]}" data-alvo="{prefixo}{nome}/referencias/#p{e["pagina"]}">{e["html"]}</p>')
        for b, (ini, fim) in ([] if sec["slug"] == "referencias" else zip(sec["blocos"], paginas_dos_blocos(sec))):
            ref = f"p. {ini}" if ini == fim else f"p. {ini}-{fim}"
            attrs = f' data-ref="{ref}" data-alvo="{prefixo}{nome}/{sec["slug"]}/#p{ini}"'
            if b["tipo"] == "citacao" and any(t in b["html"] for t in LETRAS_FORA):
                # Letra de canção não é reproduzida no site, como as epígrafes da tese.
                partes.append(f'<p class="marca-solta">A letra da canção não é reproduzida aqui. Ela está no <a href="{obra["handle"]}">texto integral do repositório</a>, p. {ini}.</p>')
            elif b["tipo"] == "citacao":
                partes.append(f'<blockquote class="citacao-longa"{attrs}>{b["html"]}</blockquote>')
            elif b["tipo"] == "tabela":
                partes.append(f'<div class="tabela-tese">{b["html"]}</div>')
            elif b["tipo"] == "marca":
                partes.append(f'<p class="marca-solta">{b["html"]}</p>')
            else:
                partes.append(f"<p{attrs}>{b['html']}</p>")
        notas = ""
        if sec["notas"]:
            notas = ('<section class="notas" aria-labelledby="notas-titulo"><h2 id="notas-titulo">Notas</h2><ol>'
                     + "".join(f'<li id="n{n["n"]}" value="{n["n"]}">{n["html"]} <a class="volta" href="#r{n["n"]}" aria-label="Voltar à chamada da nota {n["n"]}">↩</a></li>' for n in sec["notas"])
                     + "</ol></section>")
        dialogo = ""
        lig = DIALOGOS.get(nome, {}).get(sec["slug"], [])
        if lig:
            dialogo = (f'<aside class="conceitos-aqui" data-arq="acréscimo posterior · diálogos desta seção com o site">'
                       f'<p class="sobrelinha">Esta seção conversa com {g.marca_acrescimo(DATA, "Ligações feitas em " + DATA_LONGA + ", fora do texto original.")}</p><ul>'
                       + "".join(f'<li><a href="{prefixo}{href}">{tipo_dialogo(href)} {g.esc(t)}</a></li>' for t, href in lig) + "</ul></aside>")
        ant = secoes[i - 1] if i > 0 else None
        prox = secoes[i + 1] if i + 1 < len(secoes) else None
        viz = ('<nav class="vizinhos" aria-label="Seções vizinhas">'
               + (f'<a href="../{ant["slug"]}/">← {g.esc(rotulo(ant))}</a>' if ant else "<span></span>")
               + (f'<a href="../{prox["slug"]}/">{g.esc(rotulo(prox))} →</a>' if prox else "<span></span>") + "</nav>")
        titulo = g.esc(rotulo(sec))
        if sec["n"]:
            titulo = f'<span class="num-secao">{g.esc(sec["n"])} </span>' + g.esc(rotulo(sec)[len(sec["n"]) + 1:])
        corpo = (f'<article class="folha leitura texto-integral"><nav class="trilha" aria-label="Você está em">{" › ".join(trilha)}</nav>'
                 f'<header class="folha-cabeca"><p class="edicao-obra">Edição ampliada, revista e atualizada em {DATA_REVISAO}</p><p class="sobrelinha ciencia">{faixa}</p>'
                 f'<h1>{titulo}</h1>'
                 f'<p class="ler-pdf"><a href="{obra["handle"]}">Ver a obra no repositório da UNESP</a></p></header>'
                 f'<div class="texto">{"".join(partes)}</div>{notas}{dialogo}{viz}</article>')
        texto_puro = plano(" ".join(b["html"] for b in sec["blocos"] if not any(t in b["html"] for t in LETRAS_FORA))[:2000])
        jsonld = {"@context": "https://schema.org", "@type": "Chapter", "name": rotulo(sec), "inLanguage": "pt-BR",
                  "pageStart": sec["pagina_inicio"], "pageEnd": sec["pagina_fim"], "url": f'{g.BASE}/{nome}/{sec["slug"]}/',
                  "isPartOf": {"@type": "Thesis", "@id": f"{g.BASE}/{nome}/#obra", "name": obra["titulo"]},
                  "author": {"@type": "Person", "name": "Victor Luiz Pereira de Andrade"}}
        cap = sec["n"].split(".")[0] if sec["n"] else None
        irmas = [x for x in secoes if (x["n"] and cap and x["n"].split(".")[0] == cap)] if cap else [x for x in secoes if not x["n"] or "." not in x["n"]]
        destino = pasta / sec["slug"]
        destino.mkdir(parents=True, exist_ok=True)
        (destino / "index.html").write_text(
            g.pagina(f'{rotulo(sec)} · {obra["curto"]} · Lex Plataformae', g.resumir_texto(texto_puro), corpo, prefixo, f'{nome}/{sec["slug"]}/', jsonld,
                     camada="interna", lei=False,
                     irmas=("Neste capítulo" if cap else "A obra", [(g.esc(rotulo(x)), f'../{x["slug"]}/', x is sec) for x in irmas])),
            encoding="utf-8")


def gerar_fichas(g, corpora):
    nomes = {f["id"]: f["nome"] for f in FICHAS}
    for f in FICHAS:
        prefixo = "../../"
        obra = OBRAS[f["obra"]]
        literais = ""
        for slug, comeco, fim in f["trechos"]:
            texto, pag, sec = trecho(corpora[f["obra"]], slug, comeco, fim)
            literais += (f'<blockquote class="citacao-longa" data-ref="p. {pag}" data-alvo="{prefixo}{f["obra"]}/{slug}/#p{pag}"><p>{g.esc(texto)}</p>'
                         f'<p class="fonte-trecho"><a href="{prefixo}{f["obra"]}/{slug}/#p{pag}">{obra["curto"]}, {g.esc(rotulo(sec))}, p. {pag}</a></p></blockquote>')
        rel = []
        for cid in f["relacionados"]:
            existe = (g.SAIDA / "conceitos" / cid).exists() or cid in nomes
            if existe:
                titulo = nomes.get(cid) or _titulo_conceito(g, cid)
                rel.append(f'<li><a href="{prefixo}conceitos/{cid}/">{g.esc(titulo)}</a></li>')
        ler = "".join(f'<li><a href="{prefixo}{o}/{s}/">{selo(o)} {g.esc(rotulo(next(x for x in corpora[o]["secoes"] if x["slug"] == s)))}</a></li>' for o, s in f["ler"])
        marca = g.marca_acrescimo(DATA, f"Ficha criada em {DATA_LONGA}. O conceito vem da {obra['rotulo'].lower()} de {obra['ano']}, anterior à tese.")
        marca_ponte = g.marca_acrescimo(DATA, f"Relação com as plataformas escrita em {DATA_LONGA}, depois da tese de 2026.")
        corpo = (
            f'<article class="folha leitura derivado-pagina ficha-obra">'
            f'<header class="folha-cabeca"><p class="sobrelinha">Conceito de {selo(f["obra"])} {marca}</p>'
            f'<h1><span class="em-modo modo-0">{g.esc(f["pergunta"])}</span><span class="em-modo modo-1 modo-2">{g.esc(f["nome"])}</span></h1></header>'
            '<section class="bloco"><h2 class="em-modo modo-0">Em palavras simples</h2><h2 class="em-modo modo-1 modo-2">O conceito</h2>'
            + "".join(f"<p>{g.esc(p)}</p>" for p in f["simples"]) + '</section>'
            f'<section class="bloco"><h2>E nas plataformas?</h2><p class="sobrelinha">{marca_ponte}</p>' + "".join(f"<p>{g.esc(p)}</p>" for p in f["ponte"]) + '</section>'
            f'<section class="bloco interno"><h2>No texto da obra</h2>{literais}</section>'
            + (f'<section class="bloco"><h2>Conceitos relacionados</h2><ul class="secoes-lista">{"".join(rel)}</ul></section>' if rel else "")
            + f'<section class="bloco"><h2>Onde ler</h2><ul class="secoes-lista">{ler}</ul></section>'
            + g.saidas_html([("Todos os conceitos", f"{prefixo}conceitos/"), ("As três obras", f"{prefixo}obras/")])
            + '</article>')
        url = f'{g.BASE}/conceitos/{f["id"]}/'
        g.OBRAS_URLS.append(url)
        jsonld = {"@context": "https://schema.org", "@type": "DefinedTerm", "@id": url, "name": f["nome"], "description": f["simples"][0], "url": url,
                  "inLanguage": "pt-BR", "inDefinedTermSet": {"@type": "DefinedTermSet", "@id": g.BASE + "/#atlas", "name": "Atlas Lex Plataformae"},
                  "author": {"@type": "Person", "name": "Victor Luiz Pereira de Andrade"}}
        destino = g.SAIDA / "conceitos" / f["id"]
        destino.mkdir(parents=True, exist_ok=True)
        g.REF_OBRA[0] = f["obra"]
        (destino / "index.html").write_text(
            g.pagina(f'{f["nome"]} · Conceitos · Lex Plataformae', f["simples"][0], corpo, prefixo, f'conceitos/{f["id"]}/', jsonld, camada="mista",
                     irmas=("Das obras anteriores", [(g.esc(x["nome"]), f'{prefixo}conceitos/{x["id"]}/', x is f) for x in FICHAS])),
            encoding="utf-8")
        g.REF_OBRA[0] = None
    anexar_ao_indice_de_conceitos(g)


def _titulo_conceito(g, cid):
    arq = g.SAIDA / "conceitos" / cid / "index.html"
    h = arq.read_text(encoding="utf-8")
    m = re.search(r"<title>(.*?)</title>", h, re.S)
    return html.unescape(m.group(1).split(" · ")[0]).strip() if m else cid


def anexar_ao_indice_de_conceitos(g):
    arq = g.SAIDA / "conceitos" / "index.html"
    if not arq.exists():
        return
    h = arq.read_text(encoding="utf-8")
    marca = g.marca_acrescimo(DATA, f"Conceitos das obras anteriores à tese, integrados em {DATA_LONGA}.")
    bloco = (f'<section class="bloco conceitos-obras" id="obras-anteriores"><h2>Das obras anteriores</h2><p class="sobrelinha">{marca}</p>'
             '<p>Conceitos que nasceram antes da tese, nas obras sobre as indicações de procedência e sobre a constitucionalização da propriedade industrial, e que hoje ajudam a ler as plataformas.</p><ul class="secoes-lista">'
             + "".join(f'<li><a href="{x["id"]}/">{g.esc(x["nome"])}</a> {selo(x["obra"])}</li>' for x in FICHAS)
             + "</ul></section>")
    i = h.rfind("</article>")
    if i < 0:
        i = h.rfind("</main>")
    arq.write_text(h[:i] + bloco + h[i:], encoding="utf-8")


def gerar_pagina_obras(g, corpora):
    prefixo = "../"
    marca = g.marca_acrescimo(DATA, f"Página criada em {DATA_LONGA}, com as obras anteriores à tese.")
    cartoes = []
    linhas = [
        ("monografia", "monografia/", OBRAS["monografia"]),
        ("dissertacao", "dissertacao/", OBRAS["dissertacao"]),
    ]
    for nome, href, o in linhas:
        fichas = [x for x in FICHAS if x["obra"] == nome]
        cartoes.append(
            f'<section class="bloco obra-cartao"><p class="sobrelinha">{o["rotulo"]} · {o["ano"]}</p>'
            f'<h2><a href="{prefixo}{href}">{g.esc(o["titulo"])}</a></h2><p>{g.esc(o["lead"])}</p>'
            + (f'<p class="pequeno">Conceitos que nascem aqui. ' + ", ".join(f'<a href="{prefixo}conceitos/{x["id"]}/">{g.esc(x["nome"])}</a>' for x in fichas) + ".</p>" if fichas else "")
            + f'<p class="pequeno"><a href="{o["handle"]}">Versão integral no repositório da UNESP</a></p></section>')
    cartoes.append(
        f'<section class="bloco obra-cartao"><p class="sobrelinha">Tese · 2026</p>'
        f'<h2><a href="{prefixo}tese/">{g.esc(g.TITULO_TESE)}</a></h2>'
        '<p>A obra que deu origem a este site. Define o Objeto Imaterial de Consumo e o regime jurídico da fruição governada pelas plataformas, '
        'e aplica às plataformas a função social da propriedade intelectual construída na dissertação.</p></section>')
    corpo = (
        '<article class="folha leitura obras-pagina">'
        f'<header class="folha-cabeca"><p class="sobrelinha">As obras {marca}</p>'
        '<h1>Três obras, um mesmo problema</h1>'
        '<p class="abertura-pagina">Em 2018, um gestor privado que sobe a régua de acesso a um direito coletivo que não é seu. '
        'Em 2021, a Constituição que condiciona a propriedade industrial ao interesse social e ao desenvolvimento. '
        'Em 2026, a plataforma que governa a fruição do que o consumidor comprou. As três obras estão aqui na íntegra, com as ligações entre elas.</p></header>'
        + "".join(cartoes)
        + '<section class="bloco"><h2>O fio entre as três</h2>'
        '<p>A titularidade líquida, da monografia, descreve um direito que nasce de um fato e um gestor que governa o acesso a ele. '
        'A mesma estrutura reaparece no Objeto Imaterial de Consumo, com o fornecedor no lugar do gestor e o feixe de fruição no lugar da indicação de procedência.</p>'
        '<p>A cláusula finalística do art. 5º, XXIX, da dissertação, é o fundamento constitucional que a tese usa quando a propriedade intelectual vira escudo da plataforma contra o consumidor.</p></section>'
        + g.saidas_html([("Titularidade líquida", f"{prefixo}conceitos/titularidade-liquida/"), ("Cláusula finalística do art. 5º, XXIX", f"{prefixo}conceitos/clausula-finalistica/"), ("Sobre o autor", f"{prefixo}autor/")])
        + '</article>')
    jsonld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Três obras, um mesmo problema", "url": f"{g.BASE}/obras/",
              "author": {"@type": "Person", "name": "Victor Luiz Pereira de Andrade"}}
    destino = g.SAIDA / "obras"
    destino.mkdir(exist_ok=True)
    (destino / "index.html").write_text(
        g.pagina("As obras · Monografia, dissertação e tese · Lex Plataformae", "A monografia de 2018, a dissertação de 2021 e a tese de 2026, na íntegra e ligadas entre si.",
                 corpo, prefixo, "obras/", jsonld, camada="externa", lei=False), encoding="utf-8")


# Autores das obras anteriores. Página nova para os que a tese não cita, e o bloco Nas obras anteriores nos que já têm página.
# A contagem é mecânica, pelo sobrenome seguido de um ano a até 60 caracteres, no corpo e nas notas, e só nas obras em
# cuja lista de referências o autor aparece.
AUTORES_OBRAS = [
    ("liliana-locatelli", "Liliana Locatelli", "LOCATELLI, Liliana", r"\bLocatelli\b"),
    ("camila-biral-vieira-da-cunha-martins", "Camila Biral Vieira da Cunha Martins", "MARTINS, Camila", r"\bMartins\b"),
    ("hulda-oliveira-giesbrecht", "Hulda Oliveira Giesbrecht", "GIESBRECHT, Hulda", r"\bGiesbrecht\b"),
    ("eliane-yachouh-abrao", "Eliane Yachouh Abrão", "ABRÃO, Eliane", r"\bAbrão\b"),
    ("pontes-de-miranda", "Pontes de Miranda", "MIRANDA,", r"\bMiranda\b"),
    ("alberto-francisco-ribeiro-de-almeida", "Alberto Francisco Ribeiro de Almeida", "ALMEIDA, Alberto Francisco", r"\bAlmeida\b"),
    ("maristela-basso", "Maristela Basso", "BASSO, Maristela", r"\bBasso\b"),
    ("paulo-bonavides", "Paulo Bonavides", "BONAVIDES, Paulo", r"\bBonavides\b"),
    ("paulo-gustavo-gonet-branco", "Paulo Gustavo Gonet Branco", "BRANCO, Paulo Gustavo", r"\bBranco\b"),
    ("maria-sylvia-zanella-di-pietro", "Maria Sylvia Zanella Di Pietro", "DI PIETRO,", r"\bDi Pietro\b"),
    ("valerio-de-oliveira-mazzuoli", "Valerio de Oliveira Mazzuoli", "MAZZUOLI, Valerio", r"\bMazzuoli\b"),
    ("denis-borges-barbosa", "Denis Borges Barbosa", "BARBOSA, Denis", r"\bBarbosa\b(?!, P\.)"),
    ("jose-de-oliveira-ascensao", "José de Oliveira Ascensão", "ASCENSÃO, José", r"\bAscensão\b"),
    ("jose-afonso-da-silva", "José Afonso da Silva", "SILVA, José Afonso", r"\bSilva\b(?=[^.;]{0,20}\b(?:2005|2009)\b)"),
]


def _entradas(corpus):
    sec = next(s for s in corpus["secoes"] if s["slug"] == "referencias")
    return [plano(b["html"]) for b in sec["blocos"] if b["tipo"] == "p"]


def _citacoes(corpus, padrao):
    achados = []
    for s in corpus["secoes"]:
        if s["slug"] == "referencias":
            continue
        t = plano(" ".join(b["html"] for b in s["blocos"]) + " " + " ".join(n["html"] for n in s["notas"]))
        n = len(re.findall(padrao + r"[^.;]{0,60}?\b(?:1[89]\d\d|20\d\d)\b", t, re.I))
        if n:
            achados.append((s, n))
    return achados


def bloco_autor(g, corpora, prefixo, chave, padrao):
    partes = ""
    for nome, corpus in corpora.items():
        ents = [e for e in _entradas(corpus) if e.upper().startswith(chave.upper())]
        if not ents:
            continue
        achados = _citacoes(corpus, padrao)
        o = OBRAS[nome]
        secs = "".join(f'<li><a href="{prefixo}{nome}/{s["slug"]}/">{g.esc(rotulo(s))}</a></li>' for s, n in achados)
        partes += (f'<h3>{selo(nome)}</h3><ul class="secoes-lista obras-refs">' + "".join(f"<li>{g.esc(e)}</li>" for e in ents) + "</ul>"
                   + (f'<p class="pequeno">Seções que citam a obra</p><ul class="secoes-lista">{secs}</ul>' if secs else ""))
    if not partes:
        return ""
    marca = g.marca_acrescimo(DATA, f"Citações das obras anteriores à tese, integradas em {DATA_LONGA}.")
    return f'<section class="bloco autor-obras"><h2>Nas obras anteriores</h2><p class="sobrelinha">{marca}</p>{partes}</section>'


def gerar_autores_obras(g, corpora):
    novos = []
    for slug, nome, chave, padrao in AUTORES_OBRAS:
        destino = g.SAIDA / "autores" / slug
        arq = destino / "index.html"
        if arq.exists():
            h = arq.read_text(encoding="utf-8")
            bloco = bloco_autor(g, corpora, "../../", chave, padrao)
            if bloco and "nas-obras-anteriores" not in h:
                i = h.find('<nav class="ext saidas"')
                i = i if i >= 0 else h.rfind("</article>")
                arq.write_text(h[:i] + bloco + h[i:], encoding="utf-8")
            continue
        bloco = bloco_autor(g, corpora, "../../", chave, padrao)
        if not bloco:
            continue
        novos.append((slug, nome))
        corpo = ('<article class="folha leitura autor-pagina">'
                 f'<header class="folha-cabeca"><p class="sobrelinha"><a href="../">Autores</a> · obras anteriores à tese</p><h1>{g.esc(nome)}</h1>'
                 '<p class="abertura-pagina">Autor citado nas obras anteriores à tese.</p></header>'
                 + bloco + g.saidas_html([("Todos os autores", "../"), ("As três obras", "../../obras/")]) + "</article>")
        destino.mkdir(parents=True, exist_ok=True)
        jsonld = {"@context": "https://schema.org", "@type": "Person", "name": nome, "url": f"{g.BASE}/autores/{slug}/"}
        arq.write_text(g.pagina(f"{nome} · Autores · Lex Plataformae", f"{nome}, autor citado nas obras anteriores à tese.", corpo, "../../", f"autores/{slug}/", jsonld, camada="interna", lei=False), encoding="utf-8")
        g.OBRAS_URLS.append(f"{g.BASE}/autores/{slug}/")
    idx = g.SAIDA / "autores" / "index.html"
    if novos and idx.exists():
        h = idx.read_text(encoding="utf-8")
        marca = g.marca_acrescimo(DATA, f"Autores das obras anteriores à tese, integrados em {DATA_LONGA}.")
        bloco = (f'<section class="bloco" id="autores-obras-anteriores"><h2>Das obras anteriores</h2><p class="sobrelinha">{marca}</p>'
                 '<p>Autores que as obras anteriores citam e que a tese não cita.</p><ul class="partes-curtas">'
                 + "".join(f'<li><a href="{s}/">{g.esc(n)}</a></li>' for s, n in novos) + "</ul></section>")
        i = h.rfind("</article>")
        i = i if i >= 0 else h.rfind("</main>")
        idx.write_text(h[:i] + bloco + h[i:], encoding="utf-8")
