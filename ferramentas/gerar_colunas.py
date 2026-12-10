"""Etapa 7 do plano de ação de 09/12/2026, item 3, as colunas do Jornal RS Connect, em colunas/.

As colunas semanais que o autor publica no Jornal RS Connect, de Franca, desde novembro de 2025, vindas do PDF das páginas do
jornal que o autor mandou em 10/12/2026. O texto de cada coluna fica como foi publicado, em conteudo/colunas.json, só com a
emenda das palavras partidas na linha. Não é texto da tese nem passa pelo script das citações. Fica em português nas três
línguas, dentro de translate="no", porque é obra publicada, e só a moldura da página se traduz. O nome do autor não aparece
no corpo, pela regra do nome por último, e fica nos dados estruturados.
O módulo recebe o gerador do site (g) e não repete nada dele.
"""
import json

CAMINHO = "colunas/"
MESES = "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split()


def carregar(g):
    arq = g.RAIZ / "conteudo" / "colunas.json"
    return sorted(json.loads(arq.read_text(encoding="utf-8")), key=lambda c: c["data"], reverse=True) if arq.exists() else []


def _longa(iso):
    a, m, d = iso.split("-")
    return f"{int(d)} de {MESES[int(m) - 1]} de {a}"


def _curta(iso):
    a, m, d = iso.split("-")
    return f"{d}/{m}/{a}"


def gerar(g):
    C = carregar(g)
    if not C:
        return False
    autor = {"@type": "Person", "name": "Victor Luiz Pereira de Andrade", "alternateName": "Victor L. P. Andrade"}
    jornal = {"@type": "Periodical", "name": "Jornal RS Connect", "locationCreated": "Franca, SP"}
    for i, c in enumerate(C):
        prefixo = "../../"
        marca = g.marca_acrescimo(_curta(c["data"]), "Coluna publicada em " + _longa(c["data"]) + ", fora do texto da tese.")
        vizinhas = []
        if i + 1 < len(C):
            vizinhas.append(("Coluna anterior", f'{prefixo}colunas/{C[i + 1]["slug"]}/'))
        if i > 0:
            vizinhas.append(("Coluna seguinte", f'{prefixo}colunas/{C[i - 1]["slug"]}/'))
        corpo = ('<article class="folha alem-pagina coluna-pagina">'
                 f'<p class="sobrelinha-ext"><a href="{prefixo}colunas/">Colunas</a> {marca}</p>'
                 f'<header class="folha-cabeca ext-cabeca"><h1 translate="no" lang="pt-BR">{g.esc(c["titulo"])}</h1></header>'
                 f'<p class="ext coluna-onde">Publicada no Jornal RS Connect, de Franca, em {_longa(c["data"])}.</p>'
                 '<section class="ext coluna-texto" translate="no" lang="pt-BR">'
                 + "".join(f"<p>{g.esc(p)}</p>" for p in c["paras"]) + "</section>"
                 + g.saidas_html(vizinhas + [("Todas as colunas", f"{prefixo}colunas/"), ("Sobre o autor", f"{prefixo}autor/")])
                 + "</article>")
        destino = g.SAIDA / CAMINHO / c["slug"]
        destino.mkdir(parents=True, exist_ok=True)
        ld = {"@context": "https://schema.org", "@type": "OpinionNewsArticle", "headline": c["titulo"], "inLanguage": "pt-BR",
              "datePublished": c["data"], "author": autor, "isPartOf": jornal, "url": f'{g.BASE}/{CAMINHO}{c["slug"]}/'}
        resumo = c["paras"][0]
        desc = resumo if len(resumo) <= 158 else resumo[:155].rsplit(" ", 1)[0] + "..."
        desc = desc.replace('"', "'")  # aspas retas quebrariam o atributo da descrição
        (destino / "index.html").write_text(
            g.pagina(f'{c["titulo"]} · Colunas · Lex Plataformae', desc, corpo, prefixo, f'{CAMINHO}{c["slug"]}/', ld, camada="mista", lei=False,
                     irmas=("Colunas", [(g.esc(o["titulo"]), f'{prefixo}colunas/{o["slug"]}/', o is c) for o in C[max(0, i - 4):i + 5]])),
            encoding="utf-8")
    prefixo = "../"
    lista = ('<nav class="ext casos-lista" aria-label="Colunas"><ul class="partes problemas-lista">' + "".join(
        f'<li><a href="{prefixo}colunas/{c["slug"]}/"><span class="parte-titulo" translate="no" lang="pt-BR">{g.esc(c["titulo"])}</span></a>'
        f'<p class="cartao-marca">{_curta(c["data"])}</p></li>' for c in C) + "</ul></nav>")
    corpo = ('<article class="folha alem-pagina casos-indice colunas-indice">'
             f'<p class="sobrelinha-ext">{g.marca_acrescimo("10/12/2026", "Seção acrescentada em 10 de dezembro de 2026.")}</p>'
             '<header class="folha-cabeca ext-cabeca"><h1>Colunas</h1></header>'
             '<section class="ext abertura-problema">'
             '<p>Toda semana, desde novembro de 2025, o autor deste site escreve uma coluna no Jornal RS Connect, de Franca. Muitas tratam de plataformas, marcas e consumo, e outras tratam de negócios e de como uma empresa se governa.</p>'
             f'<p>As colunas aparecem aqui como foram publicadas, em português, da mais nova para a mais antiga. São {len(C)} até agora.</p>'
             "</section>" + lista
             + g.saidas_html([("Sobre o autor", f"{prefixo}autor/"), ("Casos comentados", f"{prefixo}casos/"), ("O projeto", f"{prefixo}o-projeto/")])
             + "</article>")
    destino = g.SAIDA / CAMINHO
    destino.mkdir(parents=True, exist_ok=True)
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Colunas", "inLanguage": "pt-BR", "url": f"{g.BASE}/{CAMINHO}",
          "author": autor, "dateModified": C[0]["data"]}
    (destino / "index.html").write_text(
        g.pagina("Colunas no Jornal RS Connect · Lex Plataformae",
                 "As colunas semanais do autor do site no Jornal RS Connect, de Franca, sobre plataformas, marcas, consumo e negócios, como foram publicadas.",
                 corpo, prefixo, CAMINHO, ld, camada="mista", lei=False), encoding="utf-8")
    return True


def urls(g):
    return [f"{g.BASE}/{CAMINHO}"] + [f'{g.BASE}/{CAMINHO}{c["slug"]}/' for c in carregar(g)]
