"""Gera a versão hispânica do site em docs/es/, a partir das páginas portuguesas já geradas em docs/.

Feita em 07/12/2026, por ordem do autor, a partir de ferramentas/en/gerar_en.py, com a mesma lógica.
A versão hispânica é dedicada à Prof.ª Dr.ª Vanessa Corsetti Gonçalves Teixeira, ao Prof. Dr. Jorge
David Barrientos-Parra, à professora Natalia Miacci e à memória de José “Pepe” Mujica, na página
dedicatoria/, que só existe nela.

Uso
    python3 ferramentas/gerar_site.py     # gera docs/, chama gerar_en.py e este script no fim
    python3 ferramentas/es/gerar_es.py    # sozinho, se docs/ e docs/en/ já estiverem gerados

Enquanto PUBLICA for False, a versão sai com noindex, fora do sitemap e sem link nas versões
portuguesa e inglesa. Quem tem o endereço lê. Por decisão do autor de 07/12/2026, ela fica assim
até a tradução cobrir o site inteiro e a tese.

Cada segmento traduzível da página portuguesa é trocado pela tradução guardada em
traducao/saida/*.jsonl, pela chave do HTML interno exato. Segmento sem tradução fica
em português e entra no relatório traducao/faltam.json, que lotes.py transforma em
novos lotes. Nenhum texto em inglês nasce aqui, salvo os avisos de tradução abaixo.

Os trechos literais da tese e os textos de lei ganham a marca PT, que abre o original
em português. As páginas do texto integral abrem com o aviso de tradução por máquina.
As páginas portuguesas ganham o link para a versão inglesa e as marcas hreflang.
"""
import copy
import html
import json
import re
import sys
from pathlib import Path

from bs4 import BeautifulSoup, NavigableString, Tag

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "en"))
from marcas import marcar, desmarcar, assinatura
from segmentos import unidades, interno, html_de, tem_texto, chave, ATRIBUTOS, META, textos_jsonld, CAMPOS_LD

RAIZ = Path(__file__).resolve().parents[2]
DOCS = RAIZ / "docs"
ES = DOCS / "es"
BASE = "https://lexplataformae.com.br"
T = RAIZ / "traducao"

PUBLICA = True

# Avisos próprios da versão hispânica. Acréscimo posterior de 07/12/2026.
AVISO_TESE = ("Esta es una traducción automática de la tesis, hecha para este sitio y revisada en cuanto a exactitud y continuidad, pero todavía no revisada por el autor. "
              "El original en portugués es el texto auténtico.")
PDF_ES = RAIZ / "site" / "andrade-2026-tesis-oic-lex-plataformae-es.pdf"
TITULO_TESE_ES = ("Del régimen jurídico del Objeto Inmaterial de Consumo (OIC) bajo la Lex Plataformae: "
                  "la tutela de la vulnerabilidad semiótica del consumidor a la luz del orden constitucional y económico de Brasil")
ROTULO_PT = "PT"
TITULO_PT = "Traducción libre. Ver el original en portugués"
TITULO_PT_LEI = "Traducción no oficial. Ver el original en portugués"
IDIOMAS = (("pt-BR", "Português"), ("en", "English"), ("es", "Español"))
ARQUIVOS_SUBIR = ("assets/", "dados/", "fontes/")

# Endereços em inglês, por ordem do autor de 12/11/2026. Cada parte do caminho português tem a sua parte inglesa
# em traducao/enderecos.json. As âncoras dos títulos e dos termos também passam ao inglês, pelo texto traduzido.
ENDERECOS = json.loads((T / "es" / "enderecos.json").read_text(encoding="utf-8"))
IDS = {}


def es_rel(rel):
    """Caminho espanhol de um caminho relativo à raiz de docs/."""
    return "/".join(ENDERECOS.get(p, p) for p in rel.split("/"))


def ancora_espanhola(texto, usados):
    import unicodedata
    t = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode().lower()
    t = re.sub(r"[^a-z0-9]+", "-", t).strip("-")[:60].rstrip("-") or "seccion"
    base, n = t, 2
    while t in usados:
        t = f"{base}-{n}"
        n += 1
    usados.add(t)
    return t


def memoria():
    mem = {}
    for arq in sorted((T / "es" / "saida").glob("*.jsonl")):
        for linha in arq.read_text(encoding="utf-8").splitlines():
            if linha.strip():
                d = json.loads(linha)
                mem[d["k"]] = d["es"]
    return mem


MEM = memoria()
FALTAM = {}


VERSAO_DA_MEMORIA = "0.27"
VERSAO_ATUAL = re.search(r'VERSAO = "([^"]+)"', (RAIZ / "ferramentas" / "gerar_site.py").read_text(encoding="utf-8")).group(1)
VERSAO_RE = re.compile(r"(?<=[Vv]ersão )(0\.\d+)")


def traduz_html(s, pagina):
    """A memória guarda as frases com a versão em que foram traduzidas. A versão atual entra de volta depois."""
    s = s.strip()
    atual = VERSAO_RE.search(s)
    if atual and atual.group(1) == VERSAO_ATUAL and VERSAO_ATUAL != VERSAO_DA_MEMORIA:
        t = traduz_html(VERSAO_RE.sub(VERSAO_DA_MEMORIA, s), pagina)
        return None if t is None else re.sub(r"(?<=[Vv]ersión )" + re.escape(VERSAO_DA_MEMORIA), atual.group(1), t)
    k = chave(s)
    es = MEM.get(k)
    if es is None:
        FALTAM.setdefault(k, {"k": k, "tipo": "html", "pt": s, "pagina": pagina})
        return None
    marcado, mapa = marcar(s)
    if assinatura(es) != assinatura(marcado):
        FALTAM.setdefault(k, {"k": k, "tipo": "html", "pt": s, "pagina": pagina})
        return None
    return desmarcar(es, mapa)


def traduz_attr(v, pagina):
    v2 = v.strip()
    if not tem_texto(v2):
        return v
    es = MEM.get(chave(v2))
    if es is None:
        FALTAM.setdefault(chave(v2), {"k": chave(v2), "tipo": "attr", "pt": v2, "pagina": pagina})
        return v
    return es


def fragmento(h):
    return list(BeautifulSoup(f"<div>{h}</div>", "html.parser").div.contents)


def texto_plano(el):
    c = copy.copy(el)
    for x in c.select(".pg, .nota-ref, .pg-marca, .cita-sinal, .lei-ref, sup"):
        x.decompose()
    return re.sub(r"\s+", " ", c.get_text(" ")).strip()


def e_pagina(alvo):
    """O destino relativo à raiz de docs/ é página (espelhada em en/) ou arquivo?"""
    alvo = alvo.split("#")[0].split("?")[0]
    if alvo.startswith(ARQUIVOS_SUBIR):
        return False
    if alvo == "" or alvo.endswith("/") or alvo.endswith(".html"):
        return True
    return not re.search(r"\.[a-z0-9]{2,5}$", alvo)


def resolve(rel_pagina, url):
    """Caminho do destino em relação à raiz de docs/."""
    base = rel_pagina.rsplit("/", 1)[0].split("/") if "/" in rel_pagina else []
    partes = base[:]
    for p in url.split("/"):
        if p == "..":
            if partes:
                partes.pop()
        elif p and p != ".":
            partes.append(p)
    fim = "/" if url.endswith("/") or url.split("#")[0].endswith("/") else ""
    return "/".join(partes) + fim


def ajusta_link(url, rel_pagina):
    r = _ajusta_link(url, rel_pagina)
    # Barra dupla em link relativo leva a /en// e quebra o estilo. 12/11/2026.
    return r if re.match(r'^[a-z]+:', r) else re.sub(r'/{2,}', '/', r)


def _ajusta_link(url, rel_pagina):
    if not url or url.startswith(("#", "mailto:", "tel:", "javascript:", "data:")):
        return url
    if url.startswith(BASE):
        resto = url[len(BASE):]
        caminho = resto.lstrip("/")
        return BASE + "/es/" + es_rel(caminho) if e_pagina(caminho) else url
    if re.match(r"^[a-z]+://", url):
        return url
    if url.startswith("/"):
        return "/es/" + es_rel(url.lstrip("/")) if e_pagina(url.lstrip("/")) else url
    alvo = resolve(rel_pagina, url)
    if e_pagina(alvo):
        frag = "#" + url.split("#", 1)[1] if "#" in url else ""
        caminho = alvo.split("#")[0]
        if url.startswith("#"):
            return url
        destino = prefixo_raiz(rel_pagina) + es_rel(caminho)
        return (destino or "./") + frag
    frag = "#" + url.split("#", 1)[1] if "#" in url else ""
    return prefixo_raiz(rel_pagina) + "../" + alvo.split("#")[0] + frag


def url_publica(rel):
    return BASE + "/" + (rel[:-len("index.html")] if rel.endswith("index.html") else rel)


def traduz_jsonld(d, pagina):
    if isinstance(d, dict):
        for k, v in list(d.items()):
            if k in CAMPOS_LD and isinstance(v, str) and tem_texto(v):
                d[k] = traduz_attr(v, pagina)
            elif k == "inLanguage" and v == "pt-BR":
                d[k] = "es"
            elif k in ("url", "@id", "isBasedOn", "mainEntityOfPage") and isinstance(v, str) and v.startswith(BASE):
                d[k] = ajusta_link(v, pagina)
            else:
                traduz_jsonld(v, pagina)
    elif isinstance(d, list):
        for v in d:
            traduz_jsonld(v, pagina)


def marca_original(bq, pt, lei=False):
    det = BeautifulSoup("", "html.parser").new_tag("details")
    det["class"] = ["original"]
    det["lang"] = "pt-BR"
    sm = BeautifulSoup("", "html.parser").new_tag("summary")
    sm["title"] = TITULO_PT_LEI if lei else TITULO_PT
    sm["aria-label"] = TITULO_PT_LEI if lei else TITULO_PT
    sm["lang"] = "es"
    sm.string = ROTULO_PT
    det.append(sm)
    p = BeautifulSoup("", "html.parser").new_tag("span")
    p["class"] = ["original-texto"]
    p.string = pt
    det.append(p)
    bq.append(det)


def url_idioma(rel_pt, lang):
    """Endereço público da página em cada língua, a partir do caminho português relativo a docs/."""
    pt = url_publica(rel_pt)
    resto = pt[len(BASE) + 1:]
    if lang == "en":
        import importlib
        return BASE + "/en/" + "/".join(ENDERECOS_EN.get(p, p) for p in resto.split("/"))
    if lang == "es":
        return BASE + "/es/" + es_rel(resto)
    return pt


ENDERECOS_EN = json.loads((T / "enderecos.json").read_text(encoding="utf-8"))


def seletor_idiomas(sopa, rel_pt, atual, linguas):
    """Os links de idioma no cabeçalho, um por língua que não é a da página, na ordem de IDIOMAS. 07/12/2026."""
    topo = sopa.select_one("header.topo")
    if not topo:
        return
    for a in topo.select("a.idioma"):
        a.decompose()
    for lang, rotulo in IDIOMAS:
        if lang == atual or lang not in linguas:
            continue
        a = sopa.new_tag("a", href=url_idioma(rel_pt, lang))
        a["class"] = ["idioma"]
        a["hreflang"] = lang
        a["lang"] = lang
        a["aria-label"] = rotulo
        # No celular, com duas línguas ao lado do tema, o rótulo vira a sigla, para os dois links caberem numa linha. 07/12/2026.
        longo = sopa.new_tag("span", attrs={"class": "idioma-longo"})
        longo.string = rotulo
        curto = sopa.new_tag("span", attrs={"class": "idioma-curto", "aria-hidden": "true"})
        curto.string = {"pt-BR": "PT", "en": "EN", "es": "ES"}[lang]
        a.append(longo)
        a.append(curto)
        topo.append(a)


def alternativas(sopa, rel_pt, linguas):
    cab = sopa.head
    if not cab:
        return
    for l in cab.select('link[rel="alternate"][hreflang]'):
        l.decompose()
    for lang, _ in IDIOMAS:
        if lang in linguas:
            l = sopa.new_tag("link", rel="alternate", href=url_idioma(rel_pt, lang))
            l["hreflang"] = lang
            cab.append(l)
    l = sopa.new_tag("link", rel="alternate", href=url_idioma(rel_pt, "pt-BR"))
    l["hreflang"] = "x-default"
    cab.append(l)


def prefixo_raiz(rel):
    return "../" * rel.count("/")


def traduz_pagina(arq, rel):
    fonte = arq.read_text(encoding="utf-8")
    sopa = BeautifulSoup(fonte, "lxml")
    for velho in sopa.select("a.idioma, link[hreflang], link[href$='en.css'], link[href*='en.css?'], link[href*='es.css']"):
        velho.decompose()
    # Os originais dos trechos literais, antes da tradução
    originais = []
    for bq in sopa.select("blockquote.citacao, .lei-texto"):
        originais.append((bq, texto_plano(bq), "lei-texto" in (bq.get("class") or [])))
    # Segmentos em HTML
    for el, corrida in list(unidades(sopa)):
        s = interno(el) if corrida is None else html_de(corrida)
        if not s.strip() or not tem_texto(s):
            continue
        t = traduz_html(s, rel)
        if t is None:
            continue
        novos = fragmento(t)
        if corrida is None:
            el.clear()
            for n in novos:
                el.append(n)
        else:
            primeiro = corrida[0]
            for n in novos:
                primeiro.insert_before(n)
            for n in corrida:
                n.extract()
    # O sinal da citação sem autor diz "fonte", que o gerador português escreve e a memória nem sempre traduz.
    # Vira "fuente" em todo sinal, traduzido ou não. 08/12/2026.
    for s_ in sopa.select(".cita-sinal"):
        t_ = s_.get_text()
        if re.search(r"\bfonte\b", t_):
            s_.string = re.sub(r"\bfonte\b", "fuente", t_)
    # Atributos e metadados
    for el in sopa.find_all(True):
        for a in ATRIBUTOS:
            v = el.get(a)
            if isinstance(v, str) and tem_texto(v):
                el[a] = traduz_attr(v, rel)
        if el.name == "meta" and (el.get("name") in META or el.get("property") in META):
            el["content"] = traduz_attr(el.get("content", ""), rel)
            # A descrição traduzida pode passar de 158 caracteres, o limite das descrições do site. Corta na palavra. 12/11/2026.
            if (el.get("name") == "description" or el.get("property") in ("og:description", "twitter:description")) and len(el["content"]) > 158:
                el["content"] = el["content"][:157].rsplit(" ", 1)[0].rstrip(",.;:") + "…"
        # Cartão de compartilhamento em espanhol, gerado por gerar_cartoes.py --es, quando existir. 07/12/2026.
        if el.name == "meta" and el.get("property") in ("og:image", "twitter:image") or (el.name == "meta" and el.get("name") == "twitter:image"):
            c = el.get("content", "")
            if "/assets/cartoes/" in c and "/cartoes/es/" not in c and (RAIZ / "site" / "cartoes" / "es" / c.rsplit("/", 1)[1]).exists():
                el["content"] = c.replace("/assets/cartoes/", "/assets/cartoes/es/")
        if el.name == "link" and el.get("type") == "application/json" and str(el.get("href", "")).endswith("dados/atlas.json"):
            if (T / "es" / "atlas-es.json").exists():
                el["href"] = prefixo_raiz(rel) + "es/dados/atlas.json"
                el["title"] = "Datos del Atlas (español)"
            else:
                el["title"] = "Datos del Atlas (original en portugués)"
        if el.name == "meta" and el.get("property") == "og:locale":
            el["content"] = "es_LA"
        for a in ("href", "src", "action", "data-superficie", "poster"):
            v = el.get(a)
            if isinstance(v, str):
                el[a] = ajusta_link(v, rel)
        if el.has_attr("srcset"):
            el["srcset"] = ", ".join(" ".join([ajusta_link(p.split()[0], rel)] + p.split()[1:]) for p in el["srcset"].split(","))
    for sc in sopa.find_all("script", type="application/ld+json"):
        try:
            d = json.loads(sc.string or "")
        except Exception:
            continue
        traduz_jsonld(d, rel)
        sc.string = json.dumps(d, ensure_ascii=False)
    # Endereços públicos que aparecem como texto, como na citação sugerida
    for no in sopa.find_all(string=re.compile(re.escape(BASE) + r"/")):
        if no.parent.name in ("script", "style"):
            continue
        novo = re.sub(re.escape(BASE) + r"/(?!en/|es/)([^\s<\"']*)", lambda m: BASE + "/es/" + es_rel(m.group(1)) if e_pagina(m.group(1)) else m.group(0), str(no))
        no.replace_with(novo)
    # Marca dos originais
    for bq, pt, lei in originais:
        if pt and texto_plano(bq) != pt:
            alvo = bq.find("p", recursive=False) if bq.name == "blockquote" and bq.find("p", recursive=False) else bq
            marca_original(alvo, pt, lei)
    html_el = sopa.html
    html_el["lang"] = "es"
    if rel.startswith("tese/"):
        conteudo = sopa.select_one("#conteudo-principal") or sopa.select_one("main") or sopa.body
        aviso = sopa.new_tag("p")
        aviso["class"] = ["aviso-traducao"]
        aviso.append(AVISO_TESE + " ")
        a = sopa.new_tag("a", href=prefixo_raiz(rel) + "../" + rel.replace("index.html", ""), hreflang="pt-BR", lang="pt-BR")
        a.string = "Ler em português"
        aviso.append(a)
        aviso.append(".")
        if rel == "tese/index.html":
            # Título espanhol da tese, com o original logo abaixo, e o botão para o PDF espanhol quando existir. 07/12/2026.
            h1 = sopa.select_one("h1")
            if h1 and "Do regime jurídico" in h1.get_text():
                orig = h1.get_text()
                h1.string = TITULO_TESE_ES
                pt = sopa.new_tag("p", attrs={"class": "titulo-original", "lang": "pt-BR"})
                pt.string = orig
                h1.insert_after(pt)
            for b in sopa.select('a.botao[href$=".pdf"]'):
                if PDF_ES.exists():
                    b["href"] = PDF_ES.name
                    b.string = "Descargar la traducción al español en PDF"
                    o = sopa.new_tag("a", attrs={"class": "botao botao-secundario", "href": prefixo_raiz(rel) + "../tese/andrade-2026-tese-oic-lex-plataformae.pdf", "hreflang": "pt-BR"})
                    o.string = "Original en portugués (PDF)"
                    b.insert_after(o)
                    b.insert_after(" ")
        conteudo.insert(0, aviso)
    # Citação sugerida com o título espanhol da página e a data à espanhola. 07/12/2026.
    cit = sopa.select_one("p.citar-pagina")
    if cit and sopa.title and sopa.title.string:
        tit_es = sopa.title.string.split(" · ")[0].strip()
        fim = "" if tit_es[-1:] in "?!." else "."
        t = cit.get_text(" ")
        v = re.search(r"(?:versão|versión) ([\d.]+)", t); d = re.search(r"(\d{2})/(\d{2})/(\d{4})", t); u = re.search(r"https://[^\s]+?(?=\.?(?:\s|$))", t)
        MESES = ["ene.", "feb.", "mar.", "abr.", "may.", "jun.", "jul.", "ago.", "sept.", "oct.", "nov.", "dic."]
        data = f"{int(d.group(1))} {MESES[int(d.group(2)) - 1]} {d.group(3)}" if d else ""
        acesso = f'Consultado el: <span class="acesso-data" title="Fecha de consulta. Verifíquela antes de citar.">{data}</span>.'
        t = (f'<p class="{" ".join(cit.get("class", []))}">ANDRADE, Victor L. P. {html.escape(tit_es)}{fim} <i>Lex Plataformae</i>, '
             f'versión {v.group(1) if v else ""}, {data}. Disponible en: {html.escape(u.group(0)) if u else ""}. {acesso}</p>')
        # No texto integral a citação é a da tese, que fica em português, como toda referência. 22/11/2026.
        if t_cru := cit.decode_contents():
            if t_cru.startswith("ANDRADE, Victor Luiz Pereira de."):
                ref = re.sub(r"\s*(?:Disponível em|Disponible en):? \S+.*$", "", t_cru)
                t = f'<p class="{" ".join(cit.get("class", []))}">{ref} Disponible en: {html.escape(u.group(0)) if u else ""}. {acesso}</p>'
        cit.replace_with(BeautifulSoup(t, "html.parser"))
    # Os metadados do Google Acadêmico ficam só na página portuguesa da tese, para que a obra apareça uma vez. 22/11/2026.
    for m in sopa.select('meta[name^="citation_"]'):
        m.decompose()
    # Estilo dos acréscimos das traduções (en.css) e da versão hispânica (es.css)
    estilo = sopa.select_one('link[rel="stylesheet"]')
    if sopa.head and estilo:
        for nome in ("es.css", "en.css"):
            estilo.insert_after(sopa.new_tag("link", rel="stylesheet", href=estilo["href"].split("?")[0].replace("estilo.css", nome)))
    for m in sopa.select('meta[http-equiv="refresh"]'):
        c = m.get("content", "")
        if "url=" in c:
            antes, alvo = c.split("url=", 1)
            m["content"] = antes + "url=" + ajusta_link(alvo, rel)
    # Âncoras dos títulos e dos termos em espanhol
    usados, mapa = set(), {}
    for el in sopa.select("[id]"):
        velho = el["id"]
        if el.name in ("h1", "h2", "h3", "h4", "h5") or velho.startswith("termo-"):
            fonte_ = el if not velho.startswith("termo-") else (el.select_one("h2,h3,h4,strong,.termo-nome") or el)
            fonte_ = copy.copy(fonte_)
            for x in fonte_.select(".area-rotulo, .so-leitor, .pg, sup"):
                x.decompose()
            novo = ancora_espanhola(("termino-" if velho.startswith("termo-") else "") + fonte_.get_text(" ", strip=True), usados)
            mapa[velho] = novo
            el["id"] = novo
        else:
            usados.add(velho)
    for a in sopa.select('a[href^="#"]'):
        f = a["href"][1:]
        if f in mapa:
            a["href"] = "#" + mapa[f]
    IDS[es_rel(rel)] = mapa
    if not PUBLICA and sopa.head:
        sopa.head.append(sopa.new_tag("meta", attrs={"name": "robots", "content": "noindex, nofollow"}))
    linguas = ("pt-BR", "en", "es")
    alternativas(sopa, rel, linguas if PUBLICA else ())
    seletor_idiomas(sopa, rel, "es", linguas)
    rodape_dedicatoria(sopa, rel)
    rodape_jurisdicao(sopa)
    return str(sopa)


def rodape_dedicatoria(sopa, rel):
    """O link Dedicatoria no rodapé de todas as páginas da versão hispânica. 07/12/2026."""
    ass = sopa.select_one("footer.rodape p.assinatura")
    if not ass or ass.select_one("a.dedicatoria-link"):
        return
    a = sopa.new_tag("a", href=prefixo_raiz(rel) + "dedicatoria/")
    a["class"] = ["dedicatoria-link"]
    a.string = "Dedicatoria"
    ass.append(" ")
    ass.append(a)


# Auditoria editorial de 08/12/2026, por ordem do autor. Quem chega a uma página pelo buscador precisa saber, em
# qualquer modo, que as categorias valem além do Brasil, mas que a lei, os prazos e os órgãos citados são brasileiros.
JURISDICAO = ("Esta edición presenta una teoría jurídica desarrollada en Brasil. Sus categorías tienen alcance transnacional, "
              "pero las referencias normativas, los plazos, los órganos y las orientaciones procesales se basan en el "
              "ordenamiento jurídico brasileño. Los textos de leyes brasileñas aparecen en traducción informativa, no oficial.")


def rodape_jurisdicao(sopa):
    rod = sopa.select_one("footer.rodape")
    if not rod or rod.select_one("p.jurisdicao"):
        return
    p = sopa.new_tag("p")
    p["class"] = ["jurisdicao"]
    p.string = JURISDICAO
    ass = rod.select_one("p.assinatura")
    if ass:
        ass.insert_before(p)
    else:
        rod.append(p)


def marca_outras(rel):
    """Nas versões portuguesa e inglesa, o seletor de três línguas e as alternativas, quando a hispânica está publicada. 07/12/2026."""
    linguas = ("pt-BR", "en", "es")
    for lang, arq in (("pt-BR", DOCS / rel), ("en", DOCS / "en" / "/".join(ENDERECOS_EN.get(p, p) for p in rel.split("/")))):
        if not arq.exists():
            continue
        sopa = BeautifulSoup(arq.read_text(encoding="utf-8"), "lxml")
        alternativas(sopa, rel, linguas)
        seletor_idiomas(sopa, rel, lang, linguas)
        estilo = sopa.select_one('link[rel="stylesheet"]')
        if estilo and not sopa.select_one('link[href*="es.css"]'):
            estilo.insert_after(sopa.new_tag("link", rel="stylesheet", href=estilo["href"].split("?")[0].replace("estilo.css", "es.css")))
        arq.write_text(str(sopa), encoding="utf-8")


def sitemap():
    arq = DOCS / "sitemap.xml"
    urls = [u for u in re.findall(r"<loc>([^<]+)</loc>", arq.read_text(encoding="utf-8")) if not u.startswith((BASE + "/en/", BASE + "/es/"))]
    linhas = ['<?xml version="1.0" encoding="UTF-8"?>',
              '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for u in urls:
        resto = u[len(BASE) + 1:]
        en = BASE + "/en/" + "/".join(ENDERECOS_EN.get(p, p) for p in resto.split("/"))
        es = BASE + "/es/" + es_rel(resto)
        alt = (f'<xhtml:link rel="alternate" hreflang="pt-BR" href="{u}"/>'
               f'<xhtml:link rel="alternate" hreflang="en" href="{en}"/>'
               f'<xhtml:link rel="alternate" hreflang="es" href="{es}"/>')
        for loc in (u, en, es):
            linhas.append(f"  <url><loc>{loc}</loc>{alt}</url>")
    for ded in (BASE + "/en/dedication/", BASE + "/es/dedicatoria/"):
        linhas.append(f"  <url><loc>{ded}</loc></url>")
    linhas.append("</urlset>")
    arq.write_text("\n".join(linhas) + "\n", encoding="utf-8")


CSS = """/* Acréscimos da versão hispânica e do seletor de três línguas. 07/12/2026. */
.topo a.idioma + a.idioma { margin-left: .4rem; }
/* Cabeçalho limpo, Etapa 3 do plano de 09/12/2026. As línguas ficam sempre pela sigla, para o cabeçalho caber numa linha. */
.topo a.idioma .idioma-longo { display: none; }
.topo a.idioma .idioma-curto { display: inline; }
@media (max-width: 400px) {
  header.topo { column-gap: .75rem; }
}
.dedicatoria-pagina .dedicatoria { font-family: Newsreader, serif; font-size: clamp(1.25rem, 1.05rem + .9vw, 1.65rem); line-height: 1.5; font-style: italic; margin: 2.5rem 0 1.5rem; }
.dedicatoria-pagina .dedicatoria + .dedicatoria { margin-top: 0; font-size: clamp(1.1rem, 1rem + .5vw, 1.35rem); }
footer.rodape p.jurisdicao { font-size: .875rem; line-height: 1.5; color: var(--tinta-2); margin: 0 0 1rem; }
.dedicatoria-pagina .dedicatoria-data { font-size: .875rem; opacity: .75; margin: 0; }
"""


def llms_es():
    """llms.txt da versão hispânica, com cada página pelo título e pela descrição traduzidos. 07/12/2026."""
    linhas = ["# Lex Plataformae (español)", "",
              "> Versión en español de lexplataformae.com.br, que adapta la tesis doctoral de Victor L. P. Andrade, \"Do regime jurídico do Objeto Imaterial de Consumo (OIC) sob a Lex Plataformae\" (UNESP, Franca, 2026), sobre el régimen jurídico del Objeto Inmaterial de Consumo (OIC) en el derecho del consumidor brasileño. La tesis fue aprobada por unanimidad, con distinción y recomendación de publicación, según el acta de la defensa del 30 de marzo de 2026. Las citas literales aparecen en traducción libre, con el original en portugués al lado. El texto íntegro de la tesis es una traducción automática, revisada en cuanto a continuidad pero todavía no revisada por el autor. La versión en portugués es la auténtica. Esta versión está dedicada a la Prof.ª Dra. Vanessa Corsetti Gonçalves Teixeira, al Prof. Dr. Jorge David Barrientos-Parra, a la profesora Natalia Miacci y a la memoria de José “Pepe” Mujica.", "",
              f"- [Versión en portugués]({BASE}/llms.txt)", f"- [English version]({BASE}/en/llms.txt)", f"- [PDF de la tesis, original en portugués]({BASE}/tese/andrade-2026-tese-oic-lex-plataformae.pdf)", "", "## Páginas", ""]
    if PDF_ES.exists():
        linhas.insert(7, f"- [PDF de la tesis, traducción al español]({BASE}/es/tesis/{PDF_ES.name})")
    for f in sorted(ES.rglob("index.html")):
        t = f.read_text(encoding="utf-8")
        tit = re.search(r"<title>(.*?)</title>", t, re.S)
        desc = re.search(r'<meta content="([^"]*)" name="description"', t) or re.search(r'<meta name="description" content="([^"]*)"', t)
        if not tit or 'http-equiv="refresh"' in t:
            continue
        rel = f.relative_to(ES).parent.as_posix()
        url = f"{BASE}/es/" + ("" if rel == "." else rel + "/")
        linhas.append(f"- [{html.unescape(tit.group(1)).strip()}]({url})" + (f": {html.unescape(desc.group(1))}" if desc else ""))
    (ES / "llms.txt").write_text("\n".join(linhas) + "\n", encoding="utf-8")


def atlas_es():
    """atlas.json da versão hispânica, com as cadeias traduzidas em traducao/es/atlas-es.json, quando existir. 07/12/2026."""
    arq = T / "es" / "atlas-es.json"
    if not arq.exists():
        return
    mapa = {x["pt"]: x["es"] for x in json.loads(arq.read_text(encoding="utf-8")) if x.get("es")}
    def tr(x, k=""):
        if isinstance(x, dict):
            return {kk: tr(v, kk) for kk, v in x.items()}
        if isinstance(x, list):
            return [tr(v, k) for v in x]
        if isinstance(x, str) and k not in ("id", "slug"):
            return mapa.get(x, x)
        return x
    d = tr(json.loads((RAIZ / "dados" / "atlas.json").read_text(encoding="utf-8")))
    d = {"lingua": "es", "aviso": "Traducción libre. Las citas se traducen de la tesis en portugués, y el original en portugués es el auténtico.", "original": f"{BASE}/dados/atlas.json", **d}
    (ES / "dados").mkdir(exist_ok=True)
    (ES / "dados" / "atlas.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")


# A dedicatória, texto do autor da versão hispânica, por ordem de 07/12/2026. Só existe em docs/es/.
DEDICATORIA_TITULO = "Dedicatoria"
DEDICATORIA = [
    "Esta versión en español está dedicada, en agradecimiento, a la profesora <b>Dra. Vanessa Corsetti Gonçalves Teixeira</b> "
    "y al profesor <b>Dr. Jorge David Barrientos-Parra</b>, por el lugar que ocuparon en mi formación y porque en ellos mi "
    "genealogía intelectual encuentra sus lazos más especiales con el pensamiento hispanoamericano.",
    "Está dedicada también a la profesora <b>Natalia Miacci</b>, que me enseñó la lengua en la que hoy llega esta obra.",
    "Y a la memoria de <b>José “Pepe” Mujica</b>, que advirtió que el mundo se iría dividiendo entre los irrelevantes y los "
    "dueños del conocimiento, y que la respuesta está en la cultura, el conocimiento y el ejemplo. Esta obra es mi parte en esa pelea.",
    "Con ellos, la dedico a todos los latinoamericanos usuarios de tecnología y, en especial, a todos los gamers, nerds, geeks, "
    "otakus y entusiastas de toda clase de entretenimiento digital, de un extremo a otro de nuestra América. A quienes "
    "aprendieron que lo que se pierde no es solo un ítem, un acceso o una cuenta, sino también tiempo, atención, historia "
    "acumulada y el espacio donde hoy se forjan algunos de los lazos humanos más importantes.",
    "La dedico a quienes comprenden que el ciudadano digital es el mismo sujeto reconocido en la figura del ciudadano "
    "tradicional. La misma dignidad. La misma persona humana. Las mismas vulnerabilidades. El mismo derecho a no ser tratado "
    "como objeto de manipulación.",
    "La dedico, por último, a quienes entienden que perder un patrimonio digital puede doler como perder cualquier bien de "
    "valor afectivo o económico, porque lo digital no sucede fuera de la vida. Es vida en modo mediado. Por eso, lo que "
    "ocurre, aun dentro de las pantallas, no pide indulgencia. Pide consecuencias.",
]
DEDICATORIA_DATA = "7 de diciembre de 2026."
DEDICATORIA_DESC = "Dedicatoria de la versión en español a la profesora Dra. Vanessa Corsetti Gonçalves Teixeira, al profesor Dr. Jorge David Barrientos-Parra, a la profesora Natalia Miacci y a la memoria de José “Pepe” Mujica."


def pagina_dedicatoria():
    """Monta es/dedicatoria/ a partir da página Sobre já traduzida, que dá o molde (cabeçalho, menu, rodapé e faixa do modo). 07/12/2026."""
    base = ES / es_rel("autor/index.html")
    if not base.exists():
        return
    sopa = BeautifulSoup(base.read_text(encoding="utf-8"), "lxml")
    rel = "dedicatoria/index.html"
    titulo = f"{DEDICATORIA_TITULO} · Lex Plataformae"
    if sopa.title:
        sopa.title.string = titulo
    for m in sopa.select('meta[name="description"], meta[property="og:description"], meta[name="twitter:description"]'):
        m["content"] = DEDICATORIA_DESC
    for m in sopa.select('meta[property="og:title"], meta[property="og:image:alt"], meta[name="twitter:title"]'):
        m["content"] = titulo
    # O cartão da página Sobre traz o nome do autor. A dedicatória usa o cartão da capa.
    for m in sopa.select('meta[property="og:image"], meta[name="twitter:image"]'):
        m["content"] = re.sub(r"/[\w-]+\.png$", "/inicio.png", m.get("content", ""))
    for m in sopa.select('meta[property="og:url"]'):
        m["content"] = BASE + "/es/dedicatoria/"
    for l in sopa.select('link[rel="canonical"]'):
        l["href"] = BASE + "/es/dedicatoria/"
    for sc in sopa.find_all("script", type="application/ld+json"):
        sc.string = json.dumps({"@context": "https://schema.org", "@type": "WebPage", "url": BASE + "/es/dedicatoria/",
                                "name": DEDICATORIA_TITULO, "inLanguage": "es", "description": DEDICATORIA_DESC}, ensure_ascii=False)
    for l in sopa.select('link[rel="alternate"][hreflang]'):
        l.decompose()
    for a in sopa.select("header.topo a.idioma"):
        a.decompose()
    art = sopa.select_one("main article")
    if not art:
        return
    art["class"] = ["folha", "dedicatoria-pagina"]
    simbolo = art.select_one("svg.simbolo-autor")
    art.clear()
    cab = sopa.new_tag("header", attrs={"class": "folha-cabeca ext-cabeca"})
    h1 = sopa.new_tag("h1")
    h1.string = DEDICATORIA_TITULO
    cab.append(h1)
    art.append(cab)
    corpo = sopa.new_tag("div", attrs={"class": "folha-corpo sem-lateral-0 sem-lateral-1 sem-lateral-2 sem-lateral"})
    texto = sopa.new_tag("div", attrs={"class": "folha-texto"})
    sec = sopa.new_tag("section", attrs={"class": "ext"})
    for par in DEDICATORIA:
        sec.append(BeautifulSoup(f'<p class="dedicatoria">{par}</p>', "html.parser"))
    d = sopa.new_tag("p", attrs={"class": "dedicatoria-data"})
    d.string = DEDICATORIA_DATA
    sec.append(d)
    texto.append(sec)
    corpo.append(texto)
    art.append(corpo)
    # Rodapé sem a citação sugerida da página Sobre
    for x in sopa.select("footer .rodape-citar"):
        x.decompose()
    # Os links relativos da página Sobre valem, porque as duas ficam no mesmo nível (es/autor/ e es/dedicatoria/).
    # O selo do autor leva à página Sobre, como em todas as páginas.
    saida = ES / "dedicatoria" / "index.html"
    saida.parent.mkdir(parents=True, exist_ok=True)
    seletor_idiomas(sopa, "autor/index.html", "es", ())
    saida.write_text(str(sopa), encoding="utf-8")


def sobre_com_dedicatoria():
    """Na página Sobre da versão hispânica, uma linha que leva à dedicatória, logo antes dos botões do fim. 07/12/2026."""
    arq = ES / es_rel("autor/index.html")
    if not arq.exists():
        return
    sopa = BeautifulSoup(arq.read_text(encoding="utf-8"), "lxml")
    texto = sopa.select_one("main .folha-texto")
    if not texto or sopa.select_one(".linha-dedicatoria"):
        return
    p = BeautifulSoup('<p class="linha-dedicatoria">Esta versión en español tiene una <a href="../dedicatoria/">dedicatoria</a>.</p>', "html.parser")
    acoes = texto.select("p.acoes")
    (acoes[-1].insert_before(p) if acoes else texto.append(p))
    arq.write_text(str(sopa), encoding="utf-8")


def main():
    if ES.exists():
        import shutil
        shutil.rmtree(ES)
    paginas = [(p, p.relative_to(DOCS).as_posix()) for p in sorted(DOCS.rglob("*.html")) if not p.relative_to(DOCS).as_posix().startswith(("en/", "es/"))]
    (DOCS / "assets" / "es.css").write_text(CSS, encoding="utf-8")
    for arq, rel in paginas:
        saida = ES / es_rel(rel)
        saida.parent.mkdir(parents=True, exist_ok=True)
        saida.write_text(traduz_pagina(arq, rel), encoding="utf-8")
    # Âncoras de outras páginas
    for arq, rel in paginas:
        er = es_rel(rel)
        f = ES / er
        sopa = BeautifulSoup(f.read_text(encoding="utf-8"), "lxml")
        mudou = False
        for a in sopa.select('a[href*="#"]'):
            href = a["href"]
            if href.startswith("#") or re.match(r"^[a-z]+://", href) and not href.startswith(BASE):
                continue
            caminho, frag = href.split("#", 1)
            if href.startswith(BASE + "/es/"):
                alvo = caminho[len(BASE) + 4:]
            elif caminho.startswith("/"):
                continue
            else:
                alvo = resolve(er, caminho)
            alvo = alvo if alvo.endswith(".html") else (alvo.rstrip("/") + "/index.html").lstrip("/")
            novo = IDS.get(alvo, {}).get(frag)
            if novo:
                a["href"] = caminho + "#" + novo
                mudou = True
        if mudou:
            f.write_text(str(sopa), encoding="utf-8")
    sobre_com_dedicatoria()
    pagina_dedicatoria()
    if PUBLICA:
        for arq, rel in paginas:
            marca_outras(rel)
        sitemap()
    if PDF_ES.exists():
        import shutil as _sh
        _sh.copy(PDF_ES, ES / es_rel("tese/") / PDF_ES.name)
    atlas_es()
    llms_es()
    for k in [k for k, x in FALTAM.items() if x["pt"].startswith("ANDRADE, Victor L. P.")]:
        del FALTAM[k]  # a citação sugerida é montada em espanhol
    (T / "es" / "faltam.json").write_text(json.dumps(list(FALTAM.values()), ensure_ascii=False, indent=0), encoding="utf-8")
    palavras = sum(len(re.sub(r"<[^>]+>", " ", x["pt"]).split()) for x in FALTAM.values())
    print(f"{len(paginas)} páginas em docs/es/{'' if PUBLICA else ' (oculta)'}. Segmentos sem tradução {len(FALTAM)}, {palavras} palavras.")


if __name__ == "__main__":
    main()
