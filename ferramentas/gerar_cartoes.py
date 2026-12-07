"""Gera as imagens de compartilhamento das páginas da superfície, 1200 x 630, em site/cartoes/.

Uso
    python3 ferramentas/gerar_cartoes.py

Cada cartão traz a pergunta ou a chamada da página, como está em conteudo/camada-externa.md
e em conteudo/percurso.md, e o nome da ideia ou a parte do percurso quando houver. Nenhum cartão traz o nome do autor, salvo o da página do autor.
Desde 03/12/2026, por ordem do autor, cada cartão traz no canto de cima o símbolo do autor, a pirâmide vista de cima, sem o nome.
O gerador do site copia os cartões para docs/assets/cartoes/ e declara cada um nas metatags.
Rodar de novo sempre que os textos da superfície mudarem.
"""
import html
import json
import re
from pathlib import Path

from playwright.sync_api import sync_playwright

import simbolo

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "site" / "cartoes"
FONTES = RAIZ / "ferramentas" / "fontes"
# As cores do cartão são as do modo Informação, claro, com o azul Klein da tese. Paleta aprovada pelo autor em 27/10/2026.
_C = json.loads((RAIZ / "estrutura" / "cores.json").read_text(encoding="utf-8"))
INFO, TESE = _C["telas"]["informacao"]["claro"], _C["tese"]
# Nome em português dos conceitos que o têm, como no modo Informação do site. Decisão do autor de 27/10/2026.
NOME_COMUM = {"lex-plataformae": "Lei da plataforma"}


def externa():
    dados, pag, campo = {}, None, None
    for linha in (RAIZ / "conteudo" / "camada-externa.md").read_text(encoding="utf-8").splitlines():
        if linha.startswith("## "):
            pag, campo = linha[3:].strip(), None
            dados.setdefault(pag, {})
        elif linha.startswith("### ") and pag:
            campo = linha[4:].strip()
            dados[pag][campo] = []
        elif pag and campo and linha.strip() and not linha.startswith(">"):
            dados[pag][campo].append(linha.strip())
    return dados


def percurso():
    partes, atual, campo = [], None, None
    for linha in (RAIZ / "conteudo" / "percurso.md").read_text(encoding="utf-8").splitlines():
        if linha.startswith("## "):
            atual = {"slug": linha[3:].strip(), "titulo": ""}
            partes.append(atual)
        elif linha.startswith("### "):
            campo = linha[4:].strip()
        elif atual and campo == "titulo" and linha.strip() and not atual["titulo"]:
            atual["titulo"] = linha.strip()
    return partes


def problemas():
    """Os títulos das páginas por problema, em conteudo/problemas.md."""
    lista, atual, campo = [], None, None
    arq = RAIZ / "conteudo" / "problemas.md"
    if not arq.exists():
        return lista
    for linha in arq.read_text(encoding="utf-8").splitlines():
        if linha.startswith("## "):
            atual = {"slug": linha[3:].strip(), "titulo": ""}
            lista.append(atual)
        elif linha.startswith("### "):
            campo = linha[4:].strip()
        elif atual and campo == "titulo" and linha.strip() and not atual["titulo"]:
            atual["titulo"] = linha.strip()
    return lista


def cartoes():
    e = externa()
    nomes = {c["id"]: NOME_COMUM.get(c["id"], c["nome"]) for c in json.loads((RAIZ / "dados" / "atlas.json").read_text(encoding="utf-8"))["conceitos"]}
    lista = [("inicio", " ".join(e["inicio"]["chamada"]), "Um caminho pelo consumo digital")]
    partes = percurso()
    for i, parte in enumerate(partes, 1):
        lista.append((f"percurso-{parte['slug']}", parte["titulo"], f"Caminho da skin · parte {i} de {len(partes)}"))
    for cid in e.get("cartoes", {}):
        if cid in e and e[cid].get("titulo"):
            lista.append((cid, e[cid]["titulo"][0], nomes.get(cid, "")))
    if "epigrafes" in e and e["epigrafes"].get("titulo"):
        lista.append(("epigrafes", e["epigrafes"]["titulo"][0], "Trilha sonora"))
    if problemas():
        lista.append(("problemas", "O que aconteceu com você?", "Seus direitos · por problema"))
        # Do fato ao pedido, a lista dos problemas lida por quem opera. 04/12/2026.
        lista.append(("do-fato-ao-pedido", "Do fato ao pedido", "Doutrina · para quem opera"))
    for prob in problemas():
        lista.append((f"problema-{prob['slug']}", prob["titulo"], "Seus direitos · por problema"))
    lista.append(("laboratorio", e["laboratorio"]["titulo"][0], "Plataformas"))
    for fam in ("funcionalidade-cognitiva", "infraestrutura-e-intermediacao", "produtividade-gig-economy", "administracao-de-confianca"):
        if fam in e and e[fam].get("titulo"):
            lista.append((fam, e[fam]["titulo"][0], "Plataformas"))
    # Cartões das páginas novas de 15/11 e 17/11/2026, que usavam o cartão de outra página. Correção de 21/11/2026.
    lista.append(("siga", "Qual destas é a sua história?", "Seus direitos · por história"))
    for slug, chamada in siga():
        lista.append((f"siga-{slug}", chamada, "Qual destas é a sua história?"))
    for ident, arq, rotulo in (("como-reclamar", "como-reclamar.md", "Seus direitos"), ("alem-do-consumo", "alem-do-consumo.md", "Seus direitos"), ("saida-responsavel", "saida-responsavel.md", "Seus direitos"), ("aviso", "aviso.md", "Aviso")):
        t = titulo_arquivo(arq)
        if t:
            lista.append((ident, t, rotulo))
    # Casos comentados, desde 02/12/2026. A capa da seção e um cartão por caso, com o título de cada arquivo de conteudo/casos/.
    if titulo_arquivo("casos-comentados.md"):
        lista.append(("casos", titulo_arquivo("casos-comentados.md"), "Notícias lidas pelo direito do consumidor"))
    for arq in sorted((RAIZ / "conteudo" / "casos").glob("*.md")) if (RAIZ / "conteudo" / "casos").exists() else []:
        slug = re.search(r"^slug:\s*(\S+)", arq.read_text(encoding="utf-8"), re.M)
        titulo = titulo_arquivo(f"casos/{arq.name}")
        if slug and titulo:
            lista.append((f"casos-{slug.group(1)}", titulo, "Casos comentados"))
    lista.append(("autor", "Quem está por trás desta teoria?", "Victor L. P. Andrade"))
    return lista


def titulo_arquivo(nome):
    """A primeira linha do campo titulo de um arquivo de conteudo/."""
    arq = RAIZ / "conteudo" / nome
    if not arq.exists():
        return ""
    m = re.search(r"^### titulo\s*\n\s*\n?(.+)$", arq.read_text(encoding="utf-8"), re.M)
    return m.group(1).strip() if m else ""


def siga():
    """Os caminhos de conteudo/siga.md, com a pergunta do alto de cada página."""
    arq = RAIZ / "conteudo" / "siga.md"
    if not arq.exists():
        return []
    lista, slug, campo = [], None, None
    for linha in arq.read_text(encoding="utf-8").splitlines():
        if linha.startswith("## "):
            slug, campo = linha[3:].strip(), None
        elif linha.startswith("### "):
            campo = linha[4:].strip()
        elif slug and campo == "chamada" and linha.strip() and not any(s == slug for s, _ in lista):
            lista.append((slug, linha.strip()))
    return lista


def pagina(frase, rotulo, en=False):
    f = FONTES.as_uri()
    return f"""<!doctype html><html lang="{"es" if en == "es" else "en" if en else "pt-BR"}"><head><meta charset="utf-8"><style>
@font-face {{ font-family: "Archivo"; font-weight: 100 900; font-stretch: 62% 125%; src: url({f}/archivo-latin-wdth-normal.woff2) format("woff2"); }}
@font-face {{ font-family: "Newsreader"; font-style: italic; font-weight: 200 800; src: url({f}/newsreader-latin-opsz-italic.woff2) format("woff2"); }}
@font-face {{ font-family: "IBM Plex Mono"; font-weight: 500; src: url({f}/ibm-plex-mono-latin-500-normal.woff2) format("woff2"); }}
html, body {{ margin: 0; width: 1200px; height: 630px; }}
body {{ position: relative; }}
body {{ box-sizing: border-box; padding: 64px 72px; background: {INFO["papel"]}; color: {INFO["tinta"]}; display: grid; grid-template-rows: auto 1fr auto; font-family: "Archivo", sans-serif; }}
.simbolo {{ position: absolute; top: 58px; right: 72px; width: 50px; height: 50px; color: {INFO["tinta"]}; }}
.marca {{ display: inline-flex; flex-direction: column; align-items: center; justify-self: start; line-height: 1.05; font-stretch: 112%; font-weight: 700; font-size: 26px; }}
.marca small {{ font-size: 0.5em; font-weight: 400; letter-spacing: 0.04em; }}
.frase {{ align-self: center; font-stretch: 108%; font-weight: 800; font-size: 72px; line-height: 1.08; letter-spacing: -0.01em; max-width: 980px; text-wrap: balance; margin: 0; }}
.pe {{ display: flex; justify-content: space-between; align-items: end; gap: 32px; border-top: 2px solid {INFO["tinta"]}; padding-top: 22px; }}
.rotulo {{ font-family: "Newsreader", serif; font-style: italic; font-size: 32px; line-height: 1.2; color: {TESE["texto"]}; }}
.url {{ font-family: "IBM Plex Mono", monospace; font-weight: 500; font-size: 22px; color: {INFO["tinta2"]}; white-space: nowrap; }}
.chave {{ display: inline-flex; align-items: center; gap: 12px; }}
.chave i {{ display: inline-block; width: 44px; height: 26px; border-radius: 99px; background: {TESE["chapado"]}; position: relative; }}
.chave i::after {{ content: ""; position: absolute; top: 4px; right: 4px; width: 18px; height: 18px; border-radius: 50%; background: {INFO["papel"]}; }}
</style></head><body>
<div class="marca"><small>{"Proyecto" if en == "es" else "Project" if en else "Projeto"}</small>Lex Plataformae</div>
{simbolo.svg(50, "simbolo")}
<p class="frase" id="frase">{html.escape(frase)}</p>
<div class="pe"><span class="rotulo">{html.escape(rotulo)}</span><span class="url chave"><i></i>lexplataformae.com.br</span></div>
</body></html>"""


def cartoes_en(lingua="en"):
    """Cartões da versão inglesa, lidos do og:image:alt das páginas de docs/en/ (frase · rótulo · Lex Plataformae). 12/11/2026.
    Desde 07/12/2026 serve também à versão hispânica, com lingua="es", lendo docs/es/."""
    import sys
    vistos = {}
    raiz_en = RAIZ / "docs" / lingua
    # Primeiro as páginas que dão nome ao próprio cartão, depois as que só o herdam, da mais rasa à mais funda.
    # Antes a ordem era alfabética, e o cartão padrão da capa saía da página de um autor citado. Correção de 21/11/2026.
    def dona(pag):
        t = pag.read_text(encoding="utf-8")
        img = re.search(r'content="[^"]*/assets/cartoes/(?:en/|es/)?([\w-]+)\.png" property="og:image"', t)
        rel = pag.parent.relative_to(raiz_en).as_posix()
        ultimo = "" if rel == "." else rel.rsplit("/", 1)[-1]
        nome = img.group(1) if img else ""
        propria = nome == "inicio" and rel == "." or nome in (ultimo, f"siga-{ultimo}", f"problema-{ultimo}") or nome.endswith("-" + ultimo)
        return (0 if propria else 1, rel.count("/") + (rel != "."), rel)
    for pag in sorted(raiz_en.rglob("index.html"), key=dona):
        t = pag.read_text(encoding="utf-8")
        img = re.search(r'content="[^"]*/assets/cartoes/(?:en/|es/)?([\w-]+)\.png" property="og:image"', t)
        alt = re.search(r'content="([^"]*)" property="og:image:alt"', t)
        if not img or not alt or img.group(1) in vistos:
            continue
        partes = [html.unescape(x) for x in alt.group(1).split(" · ")]
        if partes and partes[-1] == "Lex Plataformae":
            partes = partes[:-1]
        # A capa inglesa põe o nome do site antes da pergunta. A frase do cartão é a pergunta. Correção de 21/11/2026.
        if len(partes) > 1 and partes[0] == "Lex Plataformae":
            partes = partes[1:] + ["Camino por el consumo digital" if lingua == "es" else "Path through digital consumption"]
        vistos[img.group(1)] = (partes[0], " · ".join(partes[1:]))
    return [(k, f, r) for k, (f, r) in vistos.items()]


def main():
    import sys
    global SAIDA
    en = "es" if "--es" in sys.argv else "--en" in sys.argv
    if en:
        SAIDA = SAIDA / ("es" if en == "es" else "en")
    SAIDA.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        nav = pw.chromium.launch()
        p = nav.new_page(viewport={"width": 1200, "height": 630})
        temp = SAIDA / "_cartao.html"
        for ident, frase, rotulo in (cartoes_en("es") if en == "es" else cartoes_en() if en else cartoes()):
            # Página em arquivo, para que as fontes locais carreguem.
            temp.write_text(pagina(frase, rotulo, en), encoding="utf-8")
            p.goto(temp.as_uri())
            p.evaluate("document.fonts.ready.then(() => true)")
            p.wait_for_timeout(150)
            # Frases longas descem de tamanho até caber em três linhas.
            for tamanho in (72, 64, 58, 52, 48):
                p.evaluate(f"document.getElementById('frase').style.fontSize = '{tamanho}px'")
                linhas = p.evaluate("(() => { const e = document.getElementById('frase'); return Math.round(e.getBoundingClientRect().height / parseFloat(getComputedStyle(e).lineHeight)); })()")
                if linhas <= 3:
                    break
            p.screenshot(path=str(SAIDA / f"{ident}.png"))
            print(f"{ident}.png  {frase[:60]}")
        nav.close()
        temp.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
