"""Mede, no navegador, a leitura de cada página gerada em docs/, nos três modos e em várias larguras.

Uso
    python3 ferramentas/medir_leitura.py [docs] [--larguras 1280,1000,390] [--modos 0,1,2]
        [--paginas tese/,caminho/,=/] [--idioma pt|en|todos] [--processos 2] [--saida /tmp/leitura.json]

Acusa os defeitos que impedem ou atrapalham a leitura, todos medidos na página desenhada, e não no HTML.
    partida     palavra quebrada no meio entre duas linhas, sem hífen nem barra no ponto da quebra
    espremido   bloco de texto numa coluna tão estreita que cada linha leva poucas letras
    estouro     página com rolagem lateral, ou texto que passa da borda da tela
    cortado     texto escondido por caixa de altura ou largura fixa
    sobreposto  texto desenhado por cima de outro texto
    miudo       letra abaixo de 11px, o mínimo de leitura do site (27/10/2026)
    coladas     linhas com entrelinha menor que o corpo da letra
    contraste   texto com contraste abaixo de 4,5 por 1 (3 por 1 na letra grande), no tema claro e no escuro

Cada achado sai agrupado pelo componente (o caminho de classes do elemento), com as páginas, modos e larguras
em que aparece e um exemplo de texto. Endereços partidos nas referências ficam à parte, em url, porque quebrar
endereço longo é o comportamento esperado. Feito em 02/12/2026, depois do sumário do texto integral que, fora da
Ciência, punha o título na coluna do número e partia as palavras.
"""
import argparse
import functools
import http.server
import json
import multiprocessing
import re
import shutil
import sys
import threading
import time
from collections import defaultdict
from pathlib import Path

from playwright.sync_api import sync_playwright

RAIZ = Path(__file__).resolve().parent.parent

DETECTOR = r"""
(opcoes) => {
  const so = opcoes && opcoes.so;
  const r = {partida: [], url: [], espremido: [], estouro: [], cortado: [], sobreposto: [], miudo: [], coladas: [], contraste: []};
  const de = document.documentElement;
  const vw = de.clientWidth;
  const MAX = 60;

  function assinatura(el) {
    const partes = [];
    let n = el;
    for (let i = 0; i < 4 && n && n !== document.body; i++) {
      const cls = [...n.classList].filter(c => !['arq-acesa', 'curto', 'ativo', 'atual'].includes(c)).slice(0, 3);
      partes.unshift(n.tagName.toLowerCase() + (cls.length ? '.' + cls.join('.') : ''));
      n = n.parentElement;
    }
    return partes.join(' > ');
  }
  function amostra(t) { t = (t || '').replace(/\s+/g, ' ').trim(); return t.length > 90 ? t.slice(0, 87) + '...' : t; }
  function visivel(el) {
    if (!el.checkVisibility({opacityProperty: true, visibilityProperty: true})) return false;
    const b = el.getBoundingClientRect();
    if (b.width <= 1 || b.height <= 1) return false;
    return true;
  }
  const fixoCache = new Map();
  function fixo(el) {
    if (!el || el === document.body || el.nodeType !== 1) return false;
    if (fixoCache.has(el)) return fixoCache.get(el);
    const p = getComputedStyle(el).position;
    const v = p === 'fixed' || p === 'sticky' || fixo(el.parentElement);
    fixoCache.set(el, v);
    return v;
  }
  const blocoCache = new Map();
  function bloco(el) {
    let n = el;
    while (n && n !== document.body) {
      if (blocoCache.has(n)) return blocoCache.get(n);
      const d = getComputedStyle(n).display;
      if (!d.startsWith('inline') && d !== 'contents') { blocoCache.set(el, n); return n; }
      n = n.parentElement;
    }
    return document.body;
  }
  function linhasDe(rects, tol) {
    const tops = [];
    for (const q of rects) {
      if (q.width < 1 || q.height < 1) continue;
      const meio = q.top + q.height / 2;
      if (!tops.some(t => Math.abs(t - meio) < tol)) tops.push(meio);
    }
    return tops.length;
  }

  // Textos visíveis do corpo, fora de script, estilo e conteúdo só para leitor de tela.
  const nos = [];
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, {
    acceptNode(n) {
      if (!n.nodeValue.trim()) return NodeFilter.FILTER_REJECT;
      const p = n.parentElement;
      if (!p || p.closest('script, style, noscript, template, svg, .so-leitor')) return NodeFilter.FILTER_REJECT;
      return NodeFilter.FILTER_ACCEPT;
    }
  });
  let t;
  while ((t = w.nextNode())) {
    const p = t.parentElement;
    if (visivel(p)) nos.push(t);
  }

  // Contraste. Compõe a cor da letra sobre o fundo efetivo, subindo até achar fundo opaco.
  function rgba(s) {
    const m = s.match(/rgba?\(([^)]+)\)/);
    if (!m) return null;
    const v = m[1].split(/[ ,\/]+/).filter(Boolean).map(parseFloat);
    return [v[0], v[1], v[2], v.length > 3 ? v[3] : 1];
  }
  function sobre(a, b) { const al = a[3]; return [a[0] * al + b[0] * (1 - al), a[1] * al + b[1] * (1 - al), a[2] * al + b[2] * (1 - al), 1]; }
  function lum(c) { const f = x => { x /= 255; return x <= 0.03928 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4); }; return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2]); }
  const opCache = new Map();
  function opac(el) {
    if (!el || el.nodeType !== 1) return 1;
    if (opCache.has(el)) return opCache.get(el);
    const v = parseFloat(getComputedStyle(el).opacity) * opac(el.parentElement);
    opCache.set(el, v);
    return v;
  }
  function fundo(el) {
    // Só conta o fundo da caixa que fica de fato atrás da letra. O fio de um esquema, com fundo na cor do traço,
    // não está atrás do rótulo que passa por cima dele.
    const caixa = el.getBoundingClientRect();
    const cx = caixa.left + caixa.width / 2, cy = caixa.top + caixa.height / 2;
    const camadas = [];
    let n = el;
    while (n) {
      const cs = getComputedStyle(n);
      const q = n.getBoundingClientRect();
      const atras = n === de || n === document.body || (cx >= q.left && cx <= q.right && cy >= q.top && cy <= q.bottom);
      if (atras) {
        if (cs.backgroundImage && cs.backgroundImage !== 'none') return null;
        const c = rgba(cs.backgroundColor);
        if (c && c[3] > 0) { camadas.push(c); if (c[3] >= 1) break; }
      }
      n = n.parentElement;
    }
    let base = [255, 255, 255, 1];
    for (let i = camadas.length - 1; i >= 0; i--) base = sobre(camadas[i], base);
    return base;
  }
  function contraste() {
    const vistos = new Set();
    for (const no of nos) {
      const el = no.parentElement;
      if (vistos.has(el)) continue;
      vistos.add(el);
      if (el.closest('figure img, .ilustracao')) continue;
      const cs = getComputedStyle(el);
      const cor = rgba(cs.color);
      const bg = fundo(el);
      if (!cor || !bg) continue;
      const a = [cor[0], cor[1], cor[2], cor[3] * opac(el)];
      const letra = sobre(a, bg);
      const l1 = lum(letra), l2 = lum(bg);
      const razao = (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
      const px = parseFloat(cs.fontSize), peso = parseInt(cs.fontWeight, 10) || 400;
      const grande = px >= 24 || (px >= 18.66 && peso >= 700);
      const minimo = grande ? 3 : 4.5;
      if (razao < minimo) r.contraste.push({sig: assinatura(el), texto: amostra(el.textContent), razao: Math.round(razao * 100) / 100, px, grave: razao < 3});
    }
  }
  if (so === 'contraste') { contraste(); return r; }

  // Estouro da página.
  if (de.scrollWidth > vw + 1) r.estouro.push({sig: 'página', texto: '', excesso: de.scrollWidth - vw});

  const rolagemCache = new Map();
  function rolavelX(el) {
    let n = el.parentElement;
    while (n && n !== document.body) {
      if (rolagemCache.has(n)) return rolagemCache.get(n);
      const ox = getComputedStyle(n).overflowX;
      if (ox === 'auto' || ox === 'scroll') { rolagemCache.set(n, n); return n; }
      n = n.parentElement;
    }
    return null;
  }
  const cortaCache = new Map();
  function cortador(el) {
    let n = el.parentElement;
    while (n && n !== document.body && n !== de) {
      if (cortaCache.has(n)) return cortaCache.get(n);
      const cs = getComputedStyle(n);
      const corta = ['hidden', 'clip'].includes(cs.overflowX) || ['hidden', 'clip'].includes(cs.overflowY);
      if (corta) { cortaCache.set(n, n); return n; }
      n = n.parentElement;
    }
    return null;
  }

  // Palavras partidas, letra miúda, entrelinha e texto que sai da tela ou da caixa.
  const blocos = new Set();
  const intervalo = document.createRange();
  const QUEBRA_OK = /[-‐‑–—\/­_.:@?&=#]/;
  const linhasPorNo = [];
  for (const no of nos) {
    const el = no.parentElement;
    const b = bloco(el);
    blocos.add(b);
    intervalo.selectNodeContents(no);
    const rs = [...intervalo.getClientRects()].filter(q => q.width >= 1 && q.height >= 1);
    if (!fixo(el)) for (const q of rs) linhasPorNo.push({no, q});
    const cs = getComputedStyle(el);
    const px = parseFloat(cs.fontSize);
    // Palavras partidas.
    if (rs.length > 1 || rs.some(q => q.height > px * 1.9)) {
      const re = /\S{2,}/g;
      let m;
      while ((m = re.exec(no.nodeValue))) {
        intervalo.setStart(no, m.index);
        intervalo.setEnd(no, m.index + m[0].length);
        const pr = [...intervalo.getClientRects()].filter(q => q.width >= 1);
        if (pr.length < 2) continue;
        if (linhasDe(pr, px * 0.5) < 2) continue;
        // Acha o ponto da quebra.
        let ponto = -1, ant = null;
        for (let i = 0; i < m[0].length; i++) {
          intervalo.setStart(no, m.index + i);
          intervalo.setEnd(no, m.index + i + 1);
          const q = intervalo.getBoundingClientRect();
          if (q.width < 0.5 && q.height < 0.5) continue;
          const meio = q.top + q.height / 2;
          if (ant !== null && meio - ant > px * 0.5) { ponto = i; break; }
          ant = meio;
        }
        // Sem ponto de quebra para baixo, a palavra só parece ocupar duas linhas, como a letra capitular que desce.
        if (ponto <= 0) continue;
        const antes = m[0][ponto - 1];
        if (QUEBRA_OK.test(antes)) continue;
        // O travessão abre oportunidade de quebra também antes dele.
        if (/[\u2013\u2014]/.test(m[0][ponto])) continue;
        // Letra capitular, que desce ao lado das primeiras linhas, não é palavra partida.
        if (ponto === 1) {
          const cap = getComputedStyle(b, '::first-letter');
          if (cap.float !== 'none' || parseFloat(cap.fontSize) > px * 1.4) continue;
        }
        const ehUrl = /:\/\/|www\.|\.(com|br|org|gov|net|html?)\b|\/\w+\//i.test(m[0]) || /^[\w.-]+@/.test(m[0]);
        const item = {sig: assinatura(el), texto: amostra(m[0]), contexto: amostra(b.textContent), caixa_px: Math.round(b.getBoundingClientRect().width)};
        (ehUrl ? r.url : r.partida).push(item);
      }
    }
    // Letra miúda.
    if (px < 11 && el.textContent.trim().length > 1) r.miudo.push({sig: assinatura(el), texto: amostra(el.textContent), px});
    // Fora da tela.
    const rolo = rolavelX(el);
    if (!rolo) {
      for (const q of rs) {
        if (q.right > vw + 1 && q.left < vw) { r.estouro.push({sig: assinatura(el), texto: amostra(no.nodeValue), excesso: Math.round(q.right - vw)}); break; }
        if (q.left < -1 && q.right > 0) { r.estouro.push({sig: assinatura(el), texto: amostra(no.nodeValue), excesso: Math.round(-q.left)}); break; }
      }
    }
    // Cortado pela caixa.
    const c = cortador(el);
    if (c) {
      const cb = c.getBoundingClientRect();
      if (cb.width > 2 && cb.height > 2) {
        for (const q of rs) {
          const fora = q.right > cb.right + 2 || q.left < cb.left - 2 || q.bottom > cb.bottom + 3 || q.top < cb.top - 3;
          if (fora) { r.cortado.push({sig: assinatura(el), texto: amostra(no.nodeValue), caixa: assinatura(c)}); break; }
        }
      }
    }
  }

  // Blocos espremidos e entrelinha colada.
  for (const b of blocos) {
    if (b === document.body) continue;
    const txt = (b.textContent || '').replace(/\s+/g, ' ').trim();
    if (txt.length < 24) continue;
    const cs = getComputedStyle(b);
    const px = parseFloat(cs.fontSize);
    intervalo.selectNodeContents(b);
    const rs = [...intervalo.getClientRects()];
    const n = linhasDe(rs, px * 0.5);
    if (n < 1) continue;
    const box = b.getBoundingClientRect();
    const porLinha = txt.length / n;
    // A largura conta em corpos de letra, para o título grande não passar por coluna estreita.
    const ems = box.width / px;
    if ((n >= 3 && ems < 9) || (n >= 2 && ems < 5)) r.espremido.push({sig: assinatura(b), texto: amostra(txt), linhas: n, porLinha: Math.round(porLinha), caixa_px: Math.round(box.width), ems: Math.round(ems * 10) / 10});
    const lh = parseFloat(cs.lineHeight);
    if (n >= 2 && !isNaN(lh) && lh < px * 1.0) r.coladas.push({sig: assinatura(b), texto: amostra(txt), entrelinha: Math.round(lh / px * 100) / 100});
  }

  // Sobreposição de textos diferentes. A faixa fixa do modo e o índice lateral, que acompanham a rolagem, ficam fora.
  const faixas = new Map();
  for (const it of linhasPorNo) {
    const ini = Math.floor(it.q.top / 64), fim = Math.floor(it.q.bottom / 64);
    for (let k = ini; k <= fim; k++) { if (!faixas.has(k)) faixas.set(k, []); faixas.get(k).push(it); }
  }
  const pares = new Set();
  for (const lista of faixas.values()) {
    for (let i = 0; i < lista.length; i++) {
      for (let j = i + 1; j < lista.length; j++) {
        const a = lista[i], b = lista[j];
        if (a.no === b.no) continue;
        const ix = Math.min(a.q.right, b.q.right) - Math.max(a.q.left, b.q.left);
        const iy = Math.min(a.q.bottom, b.q.bottom) - Math.max(a.q.top, b.q.top);
        if (ix > 2 && iy > 0.35 * Math.min(a.q.height, b.q.height)) {
          const chave = assinatura(a.no.parentElement) + ' | ' + assinatura(b.no.parentElement);
          if (pares.has(chave)) continue;
          pares.add(chave);
          r.sobreposto.push({sig: chave, texto: amostra(a.no.nodeValue) + ' / ' + amostra(b.no.nodeValue)});
        }
      }
    }
  }
  contraste();
  for (const k of Object.keys(r)) if (r[k].length > MAX) r[k] = r[k].slice(0, MAX);
  return r;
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
        # Endereço antigo que só redireciona não tem leitura a medir.
        if 'http-equiv="refresh"' in arq.read_text(encoding="utf-8", errors="ignore")[:3000]:
            continue
        url = "/" + (rel[:-len("index.html")] if rel.endswith("index.html") else rel)
        # Cada filtro é começo de endereço. Com = na frente, vale só o endereço exato (=/ é a página inicial).
        if filtro and not any((url == "/" + f[1:].lstrip("/")) if f.startswith("=") else url.startswith("/" + f.lstrip("/")) for f in filtro):
            continue
        saida.append(url)
    return saida


class Calado(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def servir(docs):
    manipulador = functools.partial(Calado, directory=str(docs))
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), manipulador)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def trabalhar(args):
    base, urls, larguras, modos, indice = args
    resultado = []
    navegador_exe = shutil.which("google-chrome") or shutil.which("chromium")
    with sync_playwright() as pw:
        nav = pw.chromium.launch(executable_path=navegador_exe, args=["--no-sandbox", "--font-render-hinting=none"]) if navegador_exe else pw.chromium.launch()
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
                        pg.wait_for_timeout(260)
                        minimo = int(pg.evaluate("parseInt(document.body.getAttribute('data-minimo') || '0', 10) || 0"))
                        r = pg.evaluate(DETECTOR, {})
                        pg.evaluate("document.documentElement.dataset.theme = 'dark'")
                        pg.wait_for_timeout(30)
                        escuro = pg.evaluate(DETECTOR, {"so": "contraste"})
                        pg.evaluate("delete document.documentElement.dataset.theme")
                        for item in r["contraste"]:
                            item["tema"] = "claro"
                        for item in escuro["contraste"]:
                            item["tema"] = "escuro"
                        r["contraste"] += escuro["contraste"]
                        resultado.append({"url": url, "largura": largura, "modo": modo, "minimo": minimo, "achados": r})
                    except Exception as e:  # noqa: BLE001
                        resultado.append({"url": url, "largura": largura, "modo": modo, "erro": str(e)[:300]})
                        # Uma aba nova, para o erro de uma página não contaminar a seguinte.
                        try:
                            pg.close()
                        except Exception:  # noqa: BLE001
                            pass
                        pg = ctx.new_page()
                ctx.close()
        nav.close()
    return resultado


NOMES_MODO = {0: "Informação", 1: "Doutrina", 2: "Ciência"}


def resumir(resultados):
    grupos = defaultdict(lambda: {"paginas": set(), "larguras": set(), "modos": set(), "exemplos": [], "n": 0, "extra": set()})
    erros = []
    for res in resultados:
        if "erro" in res:
            erros.append(res)
            continue
        for cat, itens in res["achados"].items():
            for it in itens:
                chave = (cat, it["sig"] + (" [" + it.get("tema", "") + "]" if cat == "contraste" else ""))
                g = grupos[chave]
                g["n"] += 1
                g["paginas"].add(res["url"])
                g["larguras"].add(res["largura"])
                g["modos"].add(res["modo"])
                if cat == "contraste":
                    g["extra"].add(it["razao"])
                if len(g["exemplos"]) < 3 and not any(e["texto"] == it["texto"] for e in g["exemplos"]):
                    g["exemplos"].append({"url": res["url"], "largura": res["largura"], "modo": res["modo"], **{k: v for k, v in it.items() if k != "sig"}})
    return grupos, erros


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("docs", nargs="?", default="docs")
    ap.add_argument("--larguras", default="1280,1000,390")
    ap.add_argument("--modos", default="0,1,2")
    ap.add_argument("--paginas", default="")
    ap.add_argument("--idioma", default="todos")
    ap.add_argument("--processos", type=int, default=2)
    ap.add_argument("--saida", default="/tmp/leitura.json")
    a = ap.parse_args()
    docs = (RAIZ / a.docs).resolve() if not Path(a.docs).is_absolute() else Path(a.docs)
    larguras = [int(x) for x in a.larguras.split(",") if x]
    modos = [int(x) for x in a.modos.split(",") if x]
    filtro = [x for x in a.paginas.split(",") if x]
    urls = paginas(docs, a.idioma, filtro)
    srv = servir(docs)
    base = f"http://127.0.0.1:{srv.server_address[1]}"
    inicio = time.time()
    n = max(1, min(a.processos, len(urls)))
    lotes = [urls[i::n] for i in range(n)]
    with multiprocessing.get_context("spawn").Pool(n) as pool:
        partes = pool.map(trabalhar, [(base, lote, larguras, modos, i) for i, lote in enumerate(lotes)])
    srv.shutdown()
    resultados = [x for p in partes for x in p]
    Path(a.saida).write_text(json.dumps(resultados, ensure_ascii=False), encoding="utf-8")
    grupos, erros = resumir(resultados)
    print(f"{len(urls)} páginas, larguras {larguras}, modos {modos}, {len(resultados)} medições em {time.time() - inicio:.0f}s")
    ordem = ["partida", "espremido", "estouro", "cortado", "sobreposto", "coladas", "miudo", "contraste", "url"]
    for cat in ordem:
        itens = sorted(((k[1], g) for k, g in grupos.items() if k[0] == cat), key=lambda x: -len(x[1]["paginas"]))
        if not itens:
            continue
        print(f"\n== {cat} ({len(itens)} componentes)")
        for sig, g in itens:
            modos_txt = ",".join(NOMES_MODO[m] for m in sorted(g["modos"]))
            extra = f" razão {min(g['extra'])}" if g["extra"] else ""
            print(f"- {sig}\n    {len(g['paginas'])} páginas, larguras {sorted(g['larguras'])}, {modos_txt}{extra}")
            for e in g["exemplos"][:2]:
                det = {k: v for k, v in e.items() if k not in ("url", "largura", "modo", "texto", "contexto")}
                print(f"    ex. {e['url']} @{e['largura']} m{e['modo']} «{e['texto']}» {det if det else ''}")
    if erros:
        print(f"\n{len(erros)} erros de carga")
        for e in erros[:10]:
            print("  ", e["url"], e["largura"], e["modo"], e["erro"][:160])
    print(f"\nRelatório completo em {a.saida}")


if __name__ == "__main__":
    main()
