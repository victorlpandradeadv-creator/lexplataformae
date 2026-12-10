"""Etapa 7 do plano de ação de 09/12/2026, o observatório dos casos comentados, em observatorio/.

A matriz põe cada caso comentado nas sete portas da capa e nas onze situações. Nada é classificado à mão. As portas vêm
do campo problemas de cada caso, pelas famílias de FAMILIAS_PROBLEMAS, e as situações vêm do campo direitos de cada
problema. Caso novo entra sozinho. O texto vem de conteudo/observatorio.md, no formato de objecoes.md.
O módulo recebe o gerador do site (g) e não repete nada dele.
"""

CAMINHO = "observatorio/"
DATA = "10/12/2026"
EXPLICA = "Acréscimo posterior, de 10 de dezembro de 2026."


def classificar(g, caso):
    probs = [s.strip() for s in caso["meta"].get("problemas", "").split(",") if s.strip() in g.PROBLEMAS]
    portas = [i for i, (_, lista) in enumerate(g.FAMILIAS_PROBLEMAS) if any(p in lista for p in probs)]
    letras = sorted({l for p in probs for l in g.PROBLEMAS[p]["direitos"] if l in g.SITUACOES})
    return probs, portas, letras


def _secao(g, x, prefixo):
    modos = " ".join(f"modo-{m}" for m in x["modos"])
    rot = '<p class="sobrelinha">Como a página foi montada</p>' if x["campo"] == "nota" else ""
    return (f'<div class="em-modo {modos} demo-texto">{rot}<h2 class="pergunta-secao">{g.esc(x["pergunta"])}</h2>'
            + "".join(f"<p>{g.esc(t)}</p>" for t in x["paragrafos"]) + g.expansao(x["citacoes"], prefixo) + "</div>")


def _matriz(g, prefixo, colunas, rotulo, celulas, legenda):
    casos = sorted(g.CASOS, key=lambda c: c["meta"]["data"], reverse=True)
    cab = "".join(f'<th scope="col"><span title="{g.esc(t)}">{g.esc(c)}</span></th>' for c, t in colunas)
    linhas = ""
    for c in casos:
        marcas = celulas(c)
        nome = g.esc(c.get("titulo") or c["meta"]["slug"])
        linhas += (f'<tr><th scope="row"><a href="{prefixo}casos/{c["meta"]["slug"]}/">{nome}</a>'
                   f'<span class="obs-data">{g._data_curta(c["meta"]["data"])}</span></th>'
                   + "".join(f'<td data-rotulo="{g.esc(t)}">{"<span class=obs-sim aria-label=sim>●</span>" if i in marcas else "<span class=so-leitor>não</span>"}</td>'
                             for i, (_, t) in enumerate(colunas))
                   + "</tr>")
    total = "".join(f'<td>{sum(1 for c in casos if i in celulas(c))}</td>' for i in range(len(colunas)))
    return (f'<div class="obs-tabela"><table><caption>{g.esc(legenda)}</caption><thead><tr><th scope="col">{g.esc(rotulo)}</th>{cab}</tr></thead>'
            f'<tbody>{linhas}</tbody><tfoot><tr><th scope="row">Casos</th>{total}</tr></tfoot></table></div>')


def gerar(g):
    A = g.carregar_alem_do_consumo("observatorio.md")
    if not A:
        return False
    prefixo = "../"
    sec = {x["campo"]: x for x in A["secoes"]}
    titulo_t = sec["titulo-tecnico"]["pergunta"]
    abert_t = sec["abertura-tecnica"]["paragrafos"]
    portas = [(nome, nome) for nome, _ in g.FAMILIAS_PROBLEMAS]
    letras = list(g.SITUACOES)
    situacoes = [(l, f"{l}. {g.SITUACOES[l]}") for l in letras]
    m_portas = _matriz(g, prefixo, portas, "Caso", lambda c: classificar(g, c)[1], "Por qual porta cada caso entra")
    m_sit = _matriz(g, prefixo, situacoes, "Caso", lambda c: [letras.index(l) for l in classificar(g, c)[2]],
                    "Em quais das onze situações cada caso cai")
    legenda_sit = ('<ul class="obs-legenda">' + "".join(f'<li><b>{l}</b> <a href="{prefixo}roteiro/{l}/">{g.esc(t)}</a></li>'
                                                        for l, t in g.SITUACOES.items()) + "</ul>")
    textos = lambda campos: "".join(f'<section class="ext">{_secao(g, x, prefixo)}</section>' for x in A["secoes"] if x["campo"] in campos)
    marca = g.marca_acrescimo(DATA, EXPLICA)
    corpo = ('<article class="folha alem-pagina obs-pagina">'
             f'<p class="sobrelinha-ext"><a href="{prefixo}casos/">Casos comentados</a> {marca}</p>'
             f'<header class="folha-cabeca ext-cabeca"><h1><span class="em-modo modo-0">{g.esc(A["titulo"])}</span>'
             f'<span class="em-modo modo-1 modo-2">{g.esc(titulo_t)}</span></h1></header>'
             '<section class="ext abertura-problema em-modo modo-0">' + "".join(f"<p>{g.esc(t)}</p>" for t in A["abertura"]) + "</section>"
             '<section class="ext abertura-problema em-modo modo-1 modo-2">' + "".join(f"<p>{g.esc(t)}</p>" for t in abert_t) + "</section>"
             f'<section class="ext" id="portas"><h2 class="pergunta-secao">Pelas portas</h2>{m_portas}</section>'
             f'<section class="ext" id="situacoes"><h2 class="pergunta-secao">Pelas situações</h2>{m_sit}{legenda_sit}</section>'
             + textos(("como", "cadencia", "relatos", "nota"))
             + g.saidas_html([("Casos comentados", f"{prefixo}casos/"), ("Compartilhe sua experiência", f"{prefixo}conte/"),
                              ("O que aconteceu com você?", f"{prefixo}problemas/"), ("Situações", f"{prefixo}roteiro/")])
             + "</article>")
    destino = g.SAIDA / CAMINHO
    destino.mkdir(parents=True, exist_ok=True)
    ld = {"@context": "https://schema.org", "@type": "WebPage", "name": A["titulo"], "inLanguage": "pt-BR", "url": f"{g.BASE}/{CAMINHO}",
          "isBasedOn": g.BASE + "/#tese", "license": g.LICENCA_URL,
          "dateModified": max([c["meta"]["data"] for c in g.CASOS] or ["2026-12-10"])}
    (destino / "index.html").write_text(
        g.pagina("O que as plataformas estão tomando, caso a caso? · Observatório · Lex Plataformae",
                 "Os casos comentados juntos, pelas portas por onde a perda chega e pelas onze situações. Um caso mostra uma conduta, a tabela mostra o padrão.",
                 corpo, prefixo, CAMINHO, ld, camada="mista", lei=False), encoding="utf-8")
    return True


def urls(g):
    return [f"{g.BASE}/{CAMINHO}"]
