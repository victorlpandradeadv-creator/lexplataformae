"""Mede, no navegador, se o texto preenche o espaço que a página dá a ele.

Uso
    python3 ferramentas/medir_regua.py [docs] [--larguras 1280,1000,390] [--modos 0,1,2]
        [--paginas problemas/,=/] [--idioma pt|en|todos] [--processos 2] [--saida /tmp/regua.json] [--exemplos 2]

A régua do texto é a moldura da página e as colunas que a grade tira dela, a coluna de texto, a lateral e as colunas
dos cartões. Nenhum trecho de texto tem largura própria. A ferramenta acusa o que contraria essa regra e as quebras
de linha que não fazem sentido, tudo medido na página desenhada.
    medida      caixa em fluxo normal, do bloco de texto até a sua coluna, que deixa mais de 48px livres na caixa do pai,
                sinal de largura, largura máxima ou margem própria
    sobra       bloco com linhas a mais do que precisaria se ocupasse a coluna inteira
    encolhido   bloco de duas linhas ou mais, quebrado só pelo navegador, em que a linha mais longa não chega a 80% da
                largura do próprio bloco, efeito do equilíbrio de linhas
    partida     título de até quatro linhas quebrado no meio de uma frase quando um fim de frase, na mesma linha ou na
                seguinte, podia receber a quebra sem acrescentar linha, como em «bloqueada ou / banida. E o que eu comprei?»
    solta       título em que a linha termina em artigo, preposição ou conjunção curta, que pedem a palavra seguinte
    viuva       última linha com uma palavra só

Título, aqui, é o que se lê de uma vez, como os títulos, as faixas, os cartões, as legendas e as caixas dos esquemas.
Parágrafo corrido quebra no meio da frase por natureza e só entra na medida, na sobra, no encolhido e na viúva.
Cada achado sai agrupado pelo componente, com as páginas, modos e larguras e exemplos. O resumo traz também as linhas
de texto contadas em toda a medição, para comparar antes e depois. Feito em 03/12/2026, pela crítica do autor às
quebras e às margens individuais.
"""
import argparse
import functools
import http.server
import json
import multiprocessing
import re
import shutil
import threading
import time
from collections import defaultdict
from pathlib import Path

from playwright.sync_api import sync_playwright

RAIZ = Path(__file__).resolve().parent.parent

DETECTOR = r"""
() => {
  const r = {medida: [], sobra: [], encolhido: [], partida: [], solta: [], viuva: []};
  const total = {blocos: 0, linhas: 0, sobra: 0};
  const FRACAS = new Set(('o a os as um uma uns umas de da do das dos em na no nas nos num numa por pelo pela pelos pelas para pra com sem sob ' +
    'ao aos à às e ou que se nem mas the an of to in on at by for from with and or').split(' '));
  const ABREV = /(?:\b(?:p|pp|art|arts|n|nº|cf|ex|Jr|Sr|Sra|Dr|Dra|v|vol|ed|No|Nos|e\.g|i\.e|etc))$/i;

  function assinatura(el) {
    const partes = [];
    let n = el;
    for (let i = 0; i < 4 && n && n !== document.body; i++) {
      const cls = [...n.classList].filter(c => !['arq-acesa', 'curto', 'ativo', 'atual', 'regua'].includes(c)).slice(0, 3);
      partes.unshift(n.tagName.toLowerCase() + (cls.length ? '.' + cls.join('.') : ''));
      n = n.parentElement;
    }
    return partes.join(' > ');
  }
  function amostra(t) { t = (t || '').replace(/\s+/g, ' ').trim(); return t.length > 110 ? t.slice(0, 107) + '...' : t; }
  const disp = new Map();
  function display(el) { if (!disp.has(el)) disp.set(el, getComputedStyle(el).display); return disp.get(el); }
  function bloco(el) {
    let n = el;
    while (n && n !== document.body) {
      const d = display(n);
      if (!d.startsWith('inline') && d !== 'contents') return n;
      n = n.parentElement;
    }
    return document.body;
  }
  function conteudo(el) {
    const cs = getComputedStyle(el);
    return el.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
  }
  // A coluna do bloco é o item de grade ou de caixa flexível em que ele mora, a célula de tabela, a coluna de um texto
  // em várias colunas ou a peça posta em posição fixa, como as caixas do mapa.
  const multi = el => { const s = getComputedStyle(el); return s.columnCount !== 'auto' || s.columnWidth !== 'auto'; };
  function coluna(b) {
    let n = b;
    while (n && n.parentElement && n !== document.body) {
      const d = display(n.parentElement);
      const pos = getComputedStyle(n).position;
      if (d.includes('grid') || d.includes('flex') || d.startsWith('table') || n.matches('main, .moldura, td, th')
          || pos === 'absolute' || pos === 'fixed' || multi(n.parentElement)) return n;
      n = n.parentElement;
    }
    return n || document.body;
  }

  const nos = new Map();
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, {
    acceptNode(t) {
      if (!t.nodeValue.trim()) return NodeFilter.FILTER_REJECT;
      const p = t.parentElement;
      if (!p || p.closest('script, style, noscript, template, svg, .so-leitor, .chave-mestra, pre, code, table, .balao-ref')) return NodeFilter.FILTER_REJECT;
      return NodeFilter.FILTER_ACCEPT;
    }
  });
  let t;
  while ((t = w.nextNode())) {
    const p = t.parentElement;
    if (!p.checkVisibility({opacityProperty: true, visibilityProperty: true})) continue;
    const b = bloco(p);
    if (b === document.body) continue;
    if (!nos.has(b)) nos.set(b, []);
    nos.get(b).push(t);
  }

  const rg = document.createRange();
  const vistosMedida = new Set();
  for (const [b, lista] of nos) {
    const cs = getComputedStyle(b);
    if (cs.position === 'absolute' || cs.position === 'fixed') continue;
    const px = parseFloat(cs.fontSize);
    // Palavras, com a linha em que cada uma cai.
    const palavras = [];
    for (const no of lista) {
      const re = /\S+/g;
      let m;
      while ((m = re.exec(no.nodeValue))) {
        rg.setStart(no, m.index); rg.setEnd(no, m.index + m[0].length);
        const rs = [...rg.getClientRects()].filter(q => q.width >= 0.5 && q.height >= 1);
        if (!rs.length) continue;
        const q = rs[rs.length - 1];
        palavras.push({p: m[0], l: rs[0].left, r: q.right, y: q.top + q.height / 2, h: q.height});
      }
    }
    if (!palavras.length) continue;
    const linhas = [];
    for (const pw of palavras) {
      const ult = linhas[linhas.length - 1];
      if (ult && Math.abs(pw.y - ult.y) < Math.max(ult.h, pw.h) * 0.5) { ult.palavras.push(pw); ult.l = Math.min(ult.l, pw.l); ult.r = Math.max(ult.r, pw.r); }
      else linhas.push({y: pw.y, h: pw.h, l: pw.l, r: pw.r, palavras: [pw]});
    }
    const n = linhas.length;
    total.blocos++;
    total.linhas += n;
    const texto = palavras.map(x => x.p).join(' ');
    const largura = conteudo(b);
    const col = coluna(b);
    // A coluna, menos o recuo e a borda das caixas entre ela e o bloco, que são desenho e não medida. A margem que só
    // centra uma caixa de largura máxima conta como espaço livre.
    let regiao = conteudo(col);
    for (let q = b; q && q !== col; q = q.parentElement) {
      const qs = getComputedStyle(q);
      regiao -= parseFloat(qs.paddingLeft) + parseFloat(qs.paddingRight) + parseFloat(qs.borderLeftWidth) + parseFloat(qs.borderRightWidth);
      const ml = parseFloat(qs.marginLeft), mr = parseFloat(qs.marginRight);
      if (!(qs.maxWidth !== 'none' && Math.abs(ml - mr) < 1)) regiao -= Math.max(0, ml) + Math.max(0, mr);
    }
    const larguras = linhas.map(x => x.r - x.l);
    const maior = Math.max(...larguras);
    const espaco = px * 0.27;
    const soma = larguras.reduce((a, x) => a + x, 0) + espaco * (n - 1);
    const sig = assinatura(b);
    const curto = texto.length <= 320 && n <= 4;
    const forcada = b.querySelector('br:not(.qf)');

    // Largura própria, no bloco ou nas caixas entre ele e a coluna. Caixa em fluxo normal ocupa a largura do pai. Se ela
    // deixa mais de 48px livres, alguma largura, largura máxima ou margem própria a encolheu.
    let k = b;
    while (k && k !== col.parentElement) {
      const pai = k.parentElement;
      if (!vistosMedida.has(k) && pai) {
        vistosMedida.add(k);
        const ks = getComputedStyle(k);
        const dp = display(pai), dk = display(k);
        const fluxo = ['block', 'flow-root', 'list-item'].includes(dp) && ks.position === 'static' && ks.float === 'none'
          && !dk.startsWith('inline') && dk !== 'contents' && dk !== 'table-cell' && !multi(pai);
        if (fluxo) {
          const lk = k.getBoundingClientRect().width;
          const livre = conteudo(pai) - lk;
          if (livre > 48) r.medida.push({sig: assinatura(k), texto: amostra(k.textContent), max: ks.maxWidth, caixa: Math.round(lk), espaco: Math.round(conteudo(pai))});
        }
      }
      if (k === col) break;
      k = k.parentElement;
    }
    if (n < 2 || forcada) continue;
    // Linhas a mais do que a coluna pediria.
    const possivel = Math.max(1, Math.ceil(soma * 1.02 / regiao));
    if (regiao > largura + 8 && n - possivel >= 1) {
      total.sobra += n - possivel;
      r.sobra.push({sig, texto: amostra(texto), linhas: n, bastariam: possivel, caixa: Math.round(largura), coluna: Math.round(regiao)});
    }
    // Linha mais longa bem menor que o bloco, no texto que o navegador quebrou sozinho. É o efeito do equilíbrio de linhas.
    if (!b.querySelector('br.qf') && maior < largura * 0.8 && cs.textAlign !== 'center') {
      r.encolhido.push({sig, texto: amostra(texto), linhas: n, maior: Math.round(maior), caixa: Math.round(largura)});
    }
    // Título é o que se lê de uma vez, como os títulos, as faixas, os cartões e as legendas. Parágrafo é texto corrido,
    // em que a linha quebra no meio da frase por natureza.
    const titulo = b.matches('h1, h2, h3, h4, h5, h6, summary, figcaption, dt, label, legend, a, button, .parte-titulo, .titulo-frase, .esq-nome')
      || !!b.closest('a, button, summary, .esq-caixa, .mapa-no');
    if (!curto || !titulo) {
      if (linhas[n - 1].palavras.length === 1 && texto.length > 60) r.viuva.push({sig, texto: amostra(texto), linhas: n});
      continue;
    }
    // Quebra no meio da frase quando havia um fim de frase ao alcance, na linha seguinte ou na própria linha, e a quebra
    // podia ir para ele sem acrescentar linha.
    const fimFrase = p => /[.?!…]["”’)]?$/.test(p) && !ABREV.test(p.replace(/[.?!…"”’)]+$/, '')) && !/^\d+\.$/.test(p);
    const plano = linhas.map(x => x.palavras);
    let partida = false;
    for (let li = 0; li < n - 1 && !partida; li++) {
      const ws = plano[li], prox = plano[li + 1];
      if (fimFrase(ws[ws.length - 1].p)) continue;
      const larg = ws[ws.length - 1].r - ws[0].l;
      const ultimaLinha = li + 1 === n - 1;
      for (let k = 0; k < prox.length; k++) {
        if (!fimFrase(prox[k].p)) continue;
        if (ultimaLinha && k === prox.length - 1) break;
        if (larg + espaco + (prox[k].r - prox[0].l) <= largura + 0.5) partida = true;
        break;
      }
      for (let k = 0; k < ws.length - 1 && !partida; k++) {
        if (!fimFrase(ws[k].p)) continue;
        const movido = ws[ws.length - 1].r - ws[k + 1].l;
        const largProx = prox[prox.length - 1].r - prox[0].l;
        if (movido + espaco + largProx <= largura + 0.5) partida = true;
      }
    }
    if (partida) r.partida.push({sig, texto: amostra(linhas.map(x => x.palavras.map(y => y.p).join(' ')).join(' / ')), linhas: n});
    for (let li = 0; li < n - 1; li++) {
      const ws = linhas[li].palavras;
      const ult = ws[ws.length - 1].p.toLowerCase().replace(/[^\p{L}]/gu, '');
      if (FRACAS.has(ult) && !/[,.;:!?]$/.test(ws[ws.length - 1].p)) {
        r.solta.push({sig, texto: amostra(linhas.map(x => x.palavras.map(y => y.p).join(' ')).join(' / ')), palavra: ult});
        break;
      }
    }
    if (linhas[n - 1].palavras.length === 1) r.viuva.push({sig, texto: amostra(linhas.map(x => x.palavras.map(y => y.p).join(' ')).join(' / ')), linhas: n});
  }
  return {achados: r, total};
}
"""


def paginas(docs, idioma, filtro):
    saida = []
    for arq in sorted(docs.rglob("*.html")):
        rel = arq.relative_to(docs).as_posix()
        if rel.startswith("assets/"):
            continue
        en = rel.startswith("en/")
        if idioma == "pt" and en or idioma == "en" and not en:
            continue
        if 'http-equiv="refresh"' in arq.read_text(encoding="utf-8", errors="ignore")[:3000]:
            continue
        url = "/" + (rel[:-len("index.html")] if rel.endswith("index.html") else rel)
        if filtro and not any((url == "/" + f[1:].lstrip("/")) if f.startswith("=") else url.startswith("/" + f.lstrip("/")) for f in filtro):
            continue
        saida.append(url)
    return saida


class Calado(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def servir(docs):
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Calado, directory=str(docs)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def trabalhar(args):
    base, urls, larguras, modos = args
    resultado = []
    exe = shutil.which("google-chrome") or shutil.which("chromium")
    with sync_playwright() as pw:
        nav = pw.chromium.launch(executable_path=exe, args=["--no-sandbox", "--font-render-hinting=none"]) if exe else pw.chromium.launch()
        for largura in larguras:
            celular = largura < 700
            for modo in modos:
                ctx = nav.new_context(viewport={"width": largura, "height": 900}, device_scale_factor=1,
                                      is_mobile=celular, has_touch=celular, reduced_motion="reduce", color_scheme="light")
                ctx.add_init_script(f"try{{localStorage.setItem('lexp-nivel','{modo}');localStorage.removeItem('lexp-tema')}}catch(e){{}}")
                ctx.route(re.compile(r"^https?://(?!127\.0\.0\.1)"), lambda rota: rota.abort())
                pg = ctx.new_page()
                for url in urls:
                    try:
                        pg.goto(base + url, wait_until="load", timeout=60000)
                        pg.evaluate("document.fonts.ready.then(() => true)")
                        pg.wait_for_timeout(350)
                        r = pg.evaluate(DETECTOR)
                        resultado.append({"url": url, "largura": largura, "modo": modo, **r})
                    except Exception as e:  # noqa: BLE001
                        resultado.append({"url": url, "largura": largura, "modo": modo, "erro": str(e)[:300]})
                        try:
                            pg.close()
                        except Exception:  # noqa: BLE001
                            pass
                        pg = ctx.new_page()
                ctx.close()
        nav.close()
    return resultado


NOMES_MODO = {0: "Informação", 1: "Doutrina", 2: "Ciência"}
ORDEM = ["medida", "sobra", "encolhido", "partida", "solta", "viuva"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("docs", nargs="?", default="docs")
    ap.add_argument("--larguras", default="1280,1000,390")
    ap.add_argument("--modos", default="0,1,2")
    ap.add_argument("--paginas", default="")
    ap.add_argument("--idioma", default="todos")
    ap.add_argument("--processos", type=int, default=2)
    ap.add_argument("--saida", default="/tmp/regua.json")
    ap.add_argument("--exemplos", type=int, default=2)
    a = ap.parse_args()
    docs = (RAIZ / a.docs).resolve() if not Path(a.docs).is_absolute() else Path(a.docs)
    larguras = [int(x) for x in a.larguras.split(",") if x]
    modos = [int(x) for x in a.modos.split(",") if x]
    urls = paginas(docs, a.idioma, [x for x in a.paginas.split(",") if x])
    srv = servir(docs)
    base = f"http://127.0.0.1:{srv.server_address[1]}"
    inicio = time.time()
    n = max(1, min(a.processos, len(urls)))
    with multiprocessing.get_context("spawn").Pool(n) as pool:
        partes = pool.map(trabalhar, [(base, urls[i::n], larguras, modos) for i in range(n)])
    srv.shutdown()
    resultados = [x for p in partes for x in p]
    Path(a.saida).write_text(json.dumps(resultados, ensure_ascii=False), encoding="utf-8")
    grupos = defaultdict(lambda: {"paginas": set(), "larguras": set(), "modos": set(), "exemplos": [], "n": 0})
    soma = {"blocos": 0, "linhas": 0, "sobra": 0}
    erros = [x for x in resultados if "erro" in x]
    for res in resultados:
        if "erro" in res:
            continue
        for k in soma:
            soma[k] += res["total"][k]
        for cat, itens in res["achados"].items():
            for it in itens:
                g = grupos[(cat, it["sig"])]
                g["n"] += 1
                g["paginas"].add(res["url"])
                g["larguras"].add(res["largura"])
                g["modos"].add(res["modo"])
                if len(g["exemplos"]) < a.exemplos and not any(e["texto"] == it["texto"] for e in g["exemplos"]):
                    g["exemplos"].append({"url": res["url"], "largura": res["largura"], "modo": res["modo"], **{k: v for k, v in it.items() if k != "sig"}})
    print(f"{len(urls)} páginas, larguras {larguras}, modos {modos}, {len(resultados)} medições em {time.time() - inicio:.0f}s")
    print(f"{soma['blocos']} blocos de texto, {soma['linhas']} linhas, {soma['sobra']} linhas a mais do que a coluna pediria")
    contagem = {cat: sum(g["n"] for (c, _), g in grupos.items() if c == cat) for cat in ORDEM}
    print("achados " + ", ".join(f"{cat} {contagem[cat]}" for cat in ORDEM))
    for cat in ORDEM:
        itens = sorted(((k[1], g) for k, g in grupos.items() if k[0] == cat), key=lambda x: -x[1]["n"])
        if not itens:
            continue
        print(f"\n== {cat} ({len(itens)} componentes, {contagem[cat]} ocorrências)")
        for sig, g in itens:
            modos_txt = ",".join(NOMES_MODO[m] for m in sorted(g["modos"]))
            print(f"- {sig}\n    {g['n']} vezes em {len(g['paginas'])} páginas, larguras {sorted(g['larguras'])}, {modos_txt}")
            for e in g["exemplos"]:
                det = {k: v for k, v in e.items() if k not in ("url", "largura", "modo", "texto")}
                print(f"    ex. {e['url']} @{e['largura']} m{e['modo']} «{e['texto']}» {det if det else ''}")
    if erros:
        print(f"\n{len(erros)} erros de carga")
        for e in erros[:10]:
            print("  ", e["url"], e["largura"], e["modo"], e["erro"][:160])
    print(f"\nRelatório completo em {a.saida}")


if __name__ == "__main__":
    main()
