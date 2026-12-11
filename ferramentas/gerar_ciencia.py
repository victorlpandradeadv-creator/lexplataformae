"""Páginas da Etapa 4 do plano de ação de 09/12/2026, Ciência em movimento.

Caderno de pesquisa (caderno/), a linha do tempo da pesquisa depois da defesa, só na Ciência, com texto em conteudo/caderno.md.
Objeções e limites (objecoes/), em todos os modos, com texto em conteudo/objecoes.md, no formato de alem-do-consumo.md.
Atlas dos conceitos (atlas/), só na Ciência, gerado de dados/atlas.json, com as três leituras lado a lado e cada conceito
com o caminho até onde ele opera no site.

Nenhuma frase do caderno e do atlas nasce aqui além dos rótulos. O caderno repete o que as páginas de cada acréscimo já dizem,
e o atlas lê o atlas.json e os mapas do gerador. As objeções não são acréscimo, porque cada resposta se ancora no texto de 2026.
O módulo recebe o gerador do site (g) e não repete nada dele.
"""
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]
DEFESA = "2026-03-30"


def data_longa(iso):
    a, m, d = iso.split("-")
    return f"{int(d)} de {MESES[int(m) - 1]} de {a}"


def data_curta(iso):
    a, m, d = iso.split("-")
    return f"{d}/{m}/{a}"


# ---------- caderno ----------

def carregar_caderno():
    arq = RAIZ / "conteudo" / "caderno.md"
    if not arq.exists():
        return None
    dados = {"titulo": "", "abertura": [], "entradas": []}
    bloco, atual, entrada, campo = None, None, None, None
    for linha in arq.read_text(encoding="utf-8").splitlines():
        if linha.startswith("## "):
            bloco, atual, entrada = linha[3:].strip(), None, None
            continue
        if linha.startswith("### "):
            if bloco == "entradas":
                data, titulo, hrefs = [x.strip() for x in linha[4:].split("|")]
                entrada = {"data": data, "titulo": titulo, "hrefs": [h.strip() for h in hrefs.split(",") if h.strip()],
                           "problema": {"p": [], "c": []}, "acrescimo": {"p": [], "c": []}, "aberto": {"p": [], "c": []}}
                dados["entradas"].append(entrada)
                campo = None
            else:
                atual = linha[4:].strip()
            continue
        if not linha.strip() or bloco is None:
            continue
        if bloco == "pagina":
            if atual == "titulo":
                dados["titulo"] = (dados["titulo"] + " " + linha.strip()).strip()
            elif atual == "abertura":
                dados["abertura"].append(linha.strip())
            continue
        if bloco == "entradas" and entrada:
            if linha.strip() in ("problema:", "acrescimo:", "aberto:"):
                campo = linha.strip()[:-1]
                continue
            if not campo:
                continue
            m = re.match(r"^> (.+?) \((p\. [\d\-]+)\)\s*$", linha)
            if m:
                entrada[campo]["c"].append({"texto": m.group(1), "ref": m.group(2)})
            else:
                entrada[campo]["p"].append(linha.strip())
    return dados


def rotulo_destino(g, href):
    """O nome de cada página a que uma entrada do caderno leva, tirado do próprio site sempre que existe."""
    fixos = {"tese/": "Texto integral", "aviso/": "Isso já vale na Justiça?", "alem-do-consumo/": "Além do consumo",
             "saida-responsavel/": "Se a plataforma vai embora", "conceitos/autometria/": "Autometria, no vocabulário",
             "casos/": "Casos comentados", "o-projeto/": "O que é este projeto?", "mural/": "Mural de relatos",
             "manifestacao/": "Manifestação das plataformas"}
    if href in fixos:
        return fixos[href]
    m = re.fullmatch(r"casos/([a-z0-9-]+)/", href)
    if m:
        caso = next((c for c in g.CASOS if c["meta"]["slug"] == m.group(1)), None)
        if caso:
            return caso["titulo"]
    m = re.fullmatch(r"problemas/([a-z0-9-]+)/", href)
    if m and m.group(1) in g.PROBLEMAS:
        return g.PROBLEMAS[m.group(1)]["titulo"]
    m = re.fullmatch(r"siga/([a-z0-9-]+)/", href)
    if m:
        return "Siga o " + m.group(1) if m.group(1) == "selo" else "Siga " + m.group(1)
    return href


def gerar_caderno(g):
    C = carregar_caderno()
    if not C:
        return False
    prefixo = "../"
    rotulos = (("problema", "Problema de origem"), ("acrescimo", "O que entrou"), ("aberto", "O que segue aberto"))
    itens = []
    vistas = {}
    for e in C["entradas"]:
        # Duas entradas da mesma data, desde 09/12/2026. A primeira guarda o id da data, e as seguintes ganham -2, -3.
        vistas[e["data"]] = vistas.get(e["data"], 0) + 1
        ident = e["data"] if vistas[e["data"]] == 1 else f'{e["data"]}-{vistas[e["data"]]}'
        # A data da entrada é a própria marca de acréscimo, pela orientação de 24/11/2026. A defesa não é acréscimo.
        if e["data"] == DEFESA:
            quando = f'<time datetime="{e["data"]}">{data_longa(e["data"])}</time>'
        else:
            quando = (f'<time datetime="{e["data"]}">'
                      + g.marca_acrescimo(data_longa(e["data"]), f"Acréscimo posterior à defesa, de {data_longa(e['data'])}.") + "</time>")
        partes = "".join(
            f'<section class="caderno-parte caderno-{chave}"><h3>{rotulo}</h3>'
            + "".join(f"<p>{g.esc(t)}</p>" for t in e[chave]["p"]) + g.expansao(e[chave]["c"], prefixo) + "</section>"
            for chave, rotulo in rotulos if e[chave]["p"])
        links = "".join(f'<li><a href="{prefixo}{h}">{g.esc(rotulo_destino(g, h))}</a></li>' for h in e["hrefs"])
        itens.append(f'<li class="caderno-entrada" id="e-{ident}"><p class="caderno-data">{quando}</p>'
                     f'<h2 id="t-{ident}">{g.esc(e["titulo"])}</h2>{partes}'
                     f'<ul class="partes-curtas caderno-links" aria-label="Onde está">{links}</ul></li>')
    corpo = ('<article class="folha leitura caderno-pagina">'
             f'<p class="sobrelinha"><a href="{prefixo}metodo/">Método</a> · <a href="{prefixo}referencias/">Referências</a></p>'
             f'<header class="folha-cabeca"><h1>{g.esc(C["titulo"])}</h1></header>'
             '<section class="abertura-problema">' + "".join(f"<p>{g.esc(t)}</p>" for t in C["abertura"]) + "</section>"
             f'<ol class="caderno-linha">{"".join(itens)}</ol>'
             + g.saidas_html([("Objeções e limites do regime", f"{prefixo}objecoes/"), ("Atlas dos conceitos", f"{prefixo}atlas/"),
                              ("O que é este projeto?", f"{prefixo}o-projeto/")])
             + "</article>")
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": C["titulo"], "inLanguage": "pt-BR",
          "url": f"{g.BASE}/caderno/", "dateModified": "2026-12-09", "license": g.LICENCA_URL, "isBasedOn": g.BASE + "/#tese"}
    destino = g.SAIDA / "caderno"
    destino.mkdir(parents=True, exist_ok=True)
    (destino / "index.html").write_text(
        g.pagina("Caderno de pesquisa · o que entrou depois da defesa e o que segue aberto · Lex Plataformae",
                 "A linha do tempo da pesquisa depois da defesa, com o problema de origem, o acréscimo e o que segue aberto em cada entrada.",
                 corpo, prefixo, "caderno/", ld, camada="ciencia", superficie=f"{prefixo}o-projeto/"), encoding="utf-8")
    return True


# ---------- objeções e limites ----------

def gerar_objecoes(g):
    A = g.carregar_alem_do_consumo("objecoes.md")
    if not A:
        return False
    prefixo = "../"
    sec = {x["campo"]: x for x in A["secoes"]}
    titulo_t = sec.pop("titulo-tecnico")["pergunta"] if "titulo-tecnico" in sec else A["titulo"]
    abert_t = sec.pop("abertura-tecnica")["paragrafos"] if "abertura-tecnica" in sec else A["abertura"]
    secoes = [x for x in A["secoes"] if x["campo"] in sec]

    def secao(x):
        modos = " ".join(f"modo-{m}" for m in x["modos"])
        if 1 in x["modos"] and 2 not in x["modos"]:
            modos += " modo-2"
        rot = '<p class="sobrelinha">Como a página foi montada</p>' if x["campo"] == "nota" else ""
        impacto = "".join(f'<aside class="caixa-citacao"><blockquote class="citacao impacto"><p>{g.esc(q["texto"])}{g.pg(q["ref"], prefixo, q["texto"])}</p></blockquote></aside>'
                          for q in x.get("impacto", []))
        return (f'<section class="ext em-modo {modos} objecao-{x["campo"]}">{rot}<h2 class="pergunta-secao" id="{x["campo"]}">{g.esc(x["pergunta"])}</h2>'
                + "".join(f"<p>{g.esc(t)}</p>" for t in x["paragrafos"]) + impacto + g.expansao(x["citacoes"], prefixo) + "</section>")

    def saidas(itens, modos):
        return g.saidas_html(itens).replace('<nav class="ext saidas"', f'<nav class="ext saidas em-modo {modos}"', 1)

    corpo = ('<article class="folha alem-pagina objecoes-pagina">'
             f'<p class="sobrelinha-ext"><span class="em-modo modo-0"><a href="{prefixo}direitos/">Seus direitos</a> · <a href="{prefixo}aviso/">Isso já vale na Justiça?</a></span>'
             f'<span class="em-modo modo-1 modo-2"><a href="{prefixo}roteiro/">Situações</a> · <a href="{prefixo}conceitos/">Vocabulário</a></span></p>'
             f'<header class="folha-cabeca ext-cabeca"><h1><span class="em-modo modo-0">{g.esc(A["titulo"])}</span>'
             f'<span class="em-modo modo-1 modo-2">{g.esc(titulo_t)}</span></h1></header>'
             '<section class="ext abertura-problema em-modo modo-0">' + "".join(f"<p>{g.esc(t)}</p>" for t in A["abertura"]) + "</section>"
             '<section class="ext abertura-problema em-modo modo-1 modo-2">' + "".join(f"<p>{g.esc(t)}</p>" for t in abert_t) + "</section>"
             + "".join(secao(x) for x in secoes)
             + saidas([("Seus direitos", f"{prefixo}direitos/"), ("O que aconteceu com você?", f"{prefixo}problemas/"),
                       ("Isso já vale na Justiça?", f"{prefixo}aviso/")], "modo-0")
             + saidas([("As onze situações", f"{prefixo}roteiro/"), ("Do fato ao pedido", f"{prefixo}do-fato-ao-pedido/"),
                       ("Atlas dos conceitos", f"{prefixo}atlas/"), ("Caderno de pesquisa", f"{prefixo}caderno/")], "modo-1 modo-2")
             + "</article>")
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": titulo_t, "alternativeHeadline": A["titulo"], "inLanguage": "pt-BR",
          "url": f"{g.BASE}/objecoes/", "dateModified": "2026-12-09", "isBasedOn": g.BASE + "/#tese", "license": g.LICENCA_URL,
          "author": {"@type": "Person", "name": "Victor Luiz Pereira de Andrade"}}
    destino = g.SAIDA / "objecoes"
    destino.mkdir(parents=True, exist_ok=True)
    (destino / "index.html").write_text(
        g.pagina("Quando a plataforma tem razão · objeções e limites do regime das compras digitais · Lex Plataformae",
                 "Quando a plataforma pode mudar, moderar e punir, onde a proteção não chega e o que o regime responde às objeções mais comuns.",
                 corpo, prefixo, "objecoes/", ld, camada="mista"), encoding="utf-8")
    return True


# ---------- atlas ----------

TIPO_ROTULO = {"conceito": "um dos nove", "roteiro": "fora dos nove · passo das Situações", "bens": "fora dos nove · bens protegidos",
               "passo": "enunciado dos Parâmetros"}


def ordem_atlas(g):
    """O OIC e o feixe primeiro, os outros sete em ordem alfabética, e depois o que fica fora dos nove, na ordem do atlas.json."""
    nove = g.conceitos_do_atlas()
    eixo = g.EIXO
    par = g.POR_ID.get((eixo.get("par") or {}).get("id"))
    resto = g.em_ordem([c for c in nove if c is not eixo and c is not par])
    fora = [c for c in g.D["conceitos"] if c["tipo"] != "conceito"]
    itens = [{"id": c["id"], "tipo": c["tipo"], "c": c} for c in [eixo] + ([par] if par else []) + resto + fora]
    for pid, p in g.D["passos"].items():
        itens.append({"id": pid, "tipo": "passo", "c": None, "nome": p["nome"], "secao": p["secao"]})
    return itens


def letra_da_secao(g, secao):
    return next((l for l, (s, _) in g.ROTEIRO_MAPA.items() if s == secao), None)


def gerar_atlas(g):
    D = g.D
    prefixo = "../"
    leituras = list(D["percursos"].items())
    itens = ordem_atlas(g)
    cart = g.EXTERNA.get("cartoes", {})

    def nome_de(it):
        return g.nome_html(it["c"]) if it["c"] else g.esc(it["nome"])

    def href_de(it):
        if it["c"]:
            return f'{prefixo}conceitos/{it["id"]}/'
        l = letra_da_secao(g, it["secao"])
        return f"{prefixo}roteiro/{l}/" if l else f"{prefixo}roteiro/parametros/"

    # Posição de cada item em cada leitura. O par entra na mesma posição, com o rótulo da ligação.
    posicoes = {it["id"]: {} for it in itens}
    for chave, p in leituras:
        for n, s in enumerate(p["sequencia"], 1):
            if s["id"] in posicoes:
                posicoes[s["id"]][chave] = (n, s["papel"], None)
            if s.get("par") in posicoes:
                posicoes[s["par"]][chave] = (n, s["papel"], (s["id"], s.get("par_rotulo")))

    cab = "".join(
        f'<th scope="col" data-leitura="{k}"><span class="atlas-leitura">{g.esc(p["nome"])}</span>'
        f'<span class="atlas-onde">{g.esc(p["onde"])}, {g.pg(p["fonte"], prefixo, p["trecho"]["texto"])}</span></th>' for k, p in leituras)
    linhas = []
    for it in itens:
        celulas = []
        for k, pk in leituras:
            movel = f'<span class="atlas-rotulo-movel">{g.esc(pk["nome"])}</span>'
            pos = posicoes[it["id"]].get(k)
            if not pos:
                celulas.append(f'<td data-leitura="{k}" class="atlas-vazio"><span class="so-leitor">fora desta leitura</span></td>')
                continue
            n, papel, par = pos
            par_txt = ""
            if par:
                outro = g.POR_ID.get(par[0])
                par_txt = f' <span class="atlas-par">em par com {g.nome_html(outro, False) if outro else g.esc(par[0])}</span>'
            celulas.append(f'<td data-leitura="{k}" data-pos="{n}">{movel}<span class="atlas-pos">{n}</span> {g.esc(papel)}{par_txt}</td>')
        linhas.append(f'<tr data-tipo="{it["tipo"]}"><th scope="row"><a href="#c-{it["id"]}">{nome_de(it)}</a></th>{"".join(celulas)}</tr>')
    ordenar = ('<p class="atlas-ordenar" hidden><span class="rotulo-dado">Ordenar pela leitura</span> '
               + "".join(f'<button type="button" class="atlas-botao" data-ordem="{k}" aria-pressed="false">{g.esc(p["nome"])}</button>' for k, p in leituras)
               + '<button type="button" class="atlas-botao" data-ordem="" aria-pressed="true">Ordem do atlas</button></p>')
    tabela = (f'<section class="atlas-leituras" aria-labelledby="leituras-titulo"><h2 id="leituras-titulo">As três leituras lado a lado</h2>'
              f'<p>Cada linha é um conceito, e cada coluna é uma das três ordens em que o texto integral percorre os conceitos. O número diz a posição do conceito na leitura.</p>'
              f'{ordenar}<div class="tabela-rolagem"><table class="atlas-tabela"><thead><tr><th scope="col">Conceito</th>{cab}</tr></thead>'
              f'<tbody>{"".join(linhas)}</tbody></table></div>'
              + "".join(f'<details class="atlas-logica"><summary>{g.esc(p["nome"])}</summary><p>{g.esc(p["logica"])}</p>'
                        f'<blockquote class="citacao"><p>{g.esc(p["trecho"]["texto"])}{g.pg(p["trecho"]["ref"], prefixo, p["trecho"]["texto"])}</p></blockquote></details>'
                        for k, p in leituras)
              + "</section>")

    nos = []
    for it in itens:
        c = it["c"]
        partes = []
        frase = (cart.get(it["id"], {}).get("paragrafos") or [""])[0]
        if frase:
            partes.append(f'<p class="atlas-frase">{g.esc(frase)}</p>')
        if c and c.get("par") and c["par"].get("id") in g.POR_ID:
            partes.append(f'<p class="atlas-ligacao"><span class="rotulo-dado">Em par</span> {g.esc(c["par"]["rotulo"])} '
                          f'<a href="#c-{c["par"]["id"]}">{g.nome_html(g.POR_ID[c["par"]["id"]], False)}</a></p>')
        defin = g.canonica(c) if c else None
        if c and not defin:
            f5 = g.campo(c, "Definição do 5.1.4")
            defin = f5["citacoes"][0] if f5 and f5["citacoes"] else None
        if defin:
            if not frase:
                partes.append('<p class="rotulo-dado">Definição</p>')
            partes.append(f'<blockquote class="canonica"><p>{g.esc(defin["texto"])}{g.pg(defin["ref"], prefixo, defin["texto"])}</p></blockquote>')
        # Os caminhos até onde o conceito opera no site.
        lugares = []
        letras = [l for l, (s, ids) in g.ROTEIRO_MAPA.items() if it["id"] in ids or (it["tipo"] == "passo" and s == it.get("secao"))]
        lugares += [(f"Situação {l}, {g.SITUACOES[l]}", f"{prefixo}roteiro/{l}/") for l in letras if g.POR_NUMERO.get("7.1.2")]
        cap = g.capitulo_curso(slug=g.CURSO_CONCEITO.get(it["id"]))
        if cap:
            lugares.append((f'Doutrina, {cap["titulo"]}', f'{prefixo}doutrina/{cap["slug"]}/'))
        lugares += [(f'Seus direitos, {g.DIREITOS[l]["titulo"]}' if g.DIREITOS[l].get("titulo") else f"Seus direitos, situação {l}", f"{prefixo}direitos/{l}/")
                    for l in g.direitos_da_ideia(it["id"])]
        lugares += [(f'Caminho, {parte["titulo"]}', f'{prefixo}caminho/{parte["slug"]}/') for _, parte in g.partes_com_ideia(it["id"])]
        if lugares:
            partes.append('<p class="rotulo-dado">Onde opera no site</p><ul class="partes-curtas atlas-lugares">'
                          + "".join(f'<li><a href="{h}">{g.esc(r)}</a></li>' for r, h in lugares) + "</ul>")
        vive = g.campo(c, "Onde vive") if c else None
        if vive and vive["texto"]:
            partes.append(f'<p class="atlas-vive"><span class="rotulo-dado">Onde vive no texto integral</span> {g.com_ancoras(vive["texto"], prefixo)}</p>')
        elif it["tipo"] == "passo":
            partes.append(f'<p class="atlas-vive"><span class="rotulo-dado">Onde vive no texto integral</span> {g.esc(it["secao"])}</p>')
        nos.append(f'<li class="atlas-no" id="c-{it["id"]}" data-tipo="{it["tipo"]}"><p class="atlas-tipo">{g.esc(TIPO_ROTULO[it["tipo"]])}</p>'
                   f'<h3><a href="{href_de(it)}">{nome_de(it)}</a></h3>{"".join(partes)}</li>')
    fichas = (f'<section class="atlas-fichas" aria-labelledby="fichas-titulo"><h2 id="fichas-titulo">Cada conceito e onde ele opera</h2>'
              f'<ul class="atlas-nos">{"".join(nos)}</ul></section>')

    ab = D["abertura"]
    script = ("<script>(function(){var t=document.querySelector('.atlas-tabela');if(!t)return;var b=t.tBodies[0],orig=[].slice.call(b.rows),"
              "p=document.querySelector('.atlas-ordenar');p.hidden=false;"
              "p.addEventListener('click',function(e){var k=e.target.getAttribute('data-ordem');if(k===null)return;"
              "[].forEach.call(p.querySelectorAll('button'),function(x){x.setAttribute('aria-pressed',x===e.target?'true':'false')});"
              "var r=orig.slice();if(k){r.sort(function(a,c){function n(x){var d=x.querySelector('td[data-leitura=\"'+k+'\"]');var v=d&&d.getAttribute('data-pos');return v?+v:999}return n(a)-n(c)})}"
              "[].forEach.call(t.querySelectorAll('[data-leitura]'),function(x){x.classList.toggle('atlas-em-foco',!!k&&x.getAttribute('data-leitura')===k)});"
              "r.forEach(function(x){b.appendChild(x)})})})()</script>")
    corpo = ('<article class="folha leitura atlas-pagina">'
             f'<p class="sobrelinha"><a href="{prefixo}conceitos/">Vocabulário</a> · <a href="{prefixo}objeto-e-instrumentos/">Objeto e instrumentos</a></p>'
             '<header class="folha-cabeca"><h1>Atlas dos conceitos</h1>'
             '<p class="folha-lema">Cada conceito, o lugar dele nas três leituras do texto integral e as páginas do site em que ele é aplicado.</p></header>'
             '<section class="abertura-problema"><p>Os conceitos são independentes e funcionam integrados sob o OIC. As três leituras são ordens do texto, e não hierarquia entre eles.</p>'
             '<p>O atlas sai inteiro do arquivo de dados do site, o mesmo que as máquinas leem, e cada definição aponta para a página de onde vem.</p>'
             f'<blockquote class="citacao"><p>{g.esc(ab["texto"])}{g.pg(ab["ref"], prefixo, ab["texto"])}</p></blockquote>'
             f'<p class="ver-mais"><a href="{prefixo}dados/atlas.json">Os dados do atlas, em JSON</a></p></section>'
             + tabela + fichas + g.ampliacoes_vocabulario(prefixo).replace("em-modo modo-1 modo-2 ", "")
             + g.saidas_html([("Vocabulário", f"{prefixo}conceitos/"), ("Objeções e limites do regime", f"{prefixo}objecoes/"),
                              ("Caderno de pesquisa", f"{prefixo}caderno/")])
             + script + "</article>")
    ld = {"@context": "https://schema.org", "@type": "DefinedTermSet", "@id": g.BASE + "/atlas/#atlas", "name": "Atlas dos conceitos",
          "inLanguage": "pt-BR", "url": f"{g.BASE}/atlas/", "isBasedOn": g.BASE + "/#tese", "license": g.LICENCA_URL,
          "hasDefinedTerm": [{"@type": "DefinedTerm", "name": it["c"]["nome"], "url": g.url_conceito(it["id"])} for it in itens if it["c"]]}
    destino = g.SAIDA / "atlas"
    destino.mkdir(parents=True, exist_ok=True)
    (destino / "index.html").write_text(
        g.pagina("Atlas dos conceitos · as três leituras e onde cada conceito opera · Lex Plataformae",
                 "Os conceitos do regime nas três leituras do texto integral, com a definição de cada um e o caminho até as páginas em que ele opera.",
                 corpo, prefixo, "atlas/", ld, camada="ciencia", superficie=f"{prefixo}conceitos/"), encoding="utf-8")
    return True


def gerar(g):
    feitos = []
    if gerar_caderno(g):
        feitos.append("caderno")
    if gerar_objecoes(g):
        feitos.append("objecoes")
    if gerar_atlas(g):
        feitos.append("atlas")
    return feitos


def urls(g):
    return [f"{g.BASE}/{c}/" for c in ("caderno", "objecoes", "atlas") if (g.SAIDA / c).exists()]
