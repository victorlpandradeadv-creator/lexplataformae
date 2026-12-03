"""Mede, no navegador, as ligações dos esquemas didáticos de docs/, por página, modo e largura.

Uso
    python3 ferramentas/medir_linhas.py [docs] [--larguras 1440,1280,1000,900,800,761,760,700,601,600,480,390,360]
        [--modos 0,1,2] [--idioma pt|en|todos]

Acusa dois defeitos, medidos na página desenhada, e não no HTML.
    ponta solta  ponta de traço que não encosta numa caixa, num número, numa resposta, no portão nem em outro traço
    seta solta   seta cuja ponta visível não encosta na caixa a que aponta

Os traços são os pseudo-elementos de posição absoluta com até 2,5px de espessura e os elementos de fundo com essa
espessura. As setas são os triângulos feitos de borda. A ponta visível da seta é a borda interna da borda colorida,
e não a borda da caixa do triângulo. Sai com erro se achar alguma coisa. Feito em 03/12/2026, depois que o autor viu em
Como reclamar os traços da constelação parando no vão, longe do centro.
"""
import argparse
import functools
import http.server
import re
import shutil
import sys
import threading
from collections import defaultdict
from pathlib import Path

from playwright.sync_api import sync_playwright

RAIZ = Path(__file__).resolve().parent.parent

DETECTOR = r"""
() => {
  const TOL = 2.5;
  const achados = [];
  const px = v => parseFloat(v) || 0;
  const TRANSPARENTE = 'rgba(0, 0, 0, 0)';
  function contencao(el) {
    let n = el;
    while (n && n !== document.body) {
      if (getComputedStyle(n).position !== 'static') return n;
      n = n.parentElement;
    }
    return document.body;
  }
  function caixaPseudo(el, qual) {
    const cs = getComputedStyle(el, qual);
    if (!cs || cs.content === 'none' || cs.content === 'normal' || cs.display === 'none' || cs.position !== 'absolute') return null;
    const c = contencao(el), r = c.getBoundingClientRect(), ccs = getComputedStyle(c);
    const x0 = r.left + px(ccs.borderLeftWidth), y0 = r.top + px(ccs.borderTopWidth);
    const w = px(cs.width) + px(cs.borderLeftWidth) + px(cs.borderRightWidth) + px(cs.paddingLeft) + px(cs.paddingRight);
    const h = px(cs.height) + px(cs.borderTopWidth) + px(cs.borderBottomWidth) + px(cs.paddingTop) + px(cs.paddingBottom);
    const left = x0 + px(cs.left), top = y0 + px(cs.top);
    return {left, top, right: left + w, bottom: top + h, w, h, cs};
  }
  function ehSeta(b) {
    return b.w <= 14 && b.h <= 14 && px(b.cs.width) === 0 && px(b.cs.height) === 0;
  }
  function pontaSeta(b) {
    const cs = b.cs;
    const cor = lado => cs['border' + lado + 'Color'] !== TRANSPARENTE && px(cs['border' + lado + 'Width']) > 0;
    if (cor('Top') && !cor('Bottom')) return {x: (b.left + b.right) / 2, y: b.top + px(cs.borderTopWidth), dir: 'baixo'};
    if (cor('Left') && !cor('Right')) return {x: b.left + px(cs.borderLeftWidth), y: (b.top + b.bottom) / 2, dir: 'direita'};
    if (cor('Bottom') && !cor('Top')) return {x: (b.left + b.right) / 2, y: b.bottom - px(cs.borderBottomWidth), dir: 'cima'};
    if (cor('Right') && !cor('Left')) return {x: b.right - px(cs.borderRightWidth), y: (b.top + b.bottom) / 2, dir: 'esquerda'};
    return null;
  }
  function distancia(p, r) {
    const dx = Math.max(r.left - p.x, 0, p.x - r.right), dy = Math.max(r.top - p.y, 0, p.y - r.bottom);
    return Math.hypot(dx, dy);
  }
  function nome(el, qual) {
    const cls = [...el.classList].slice(0, 2).join('.');
    const k = el.parentElement ? ':' + ([...el.parentElement.children].indexOf(el) + 1) : '';
    return el.tagName.toLowerCase() + (cls ? '.' + cls : '') + k + (qual || '');
  }
  for (const fig of document.querySelectorAll('figure.esquema')) {
    if (!fig.checkVisibility()) continue;
    const id = fig.id.replace('esquema-', '');
    const tracos = [], setas = [];
    const alvos = [...fig.querySelectorAll('.esq-caixa, .esq-etapa-num, .esq-chip, ol.esq-portao')]
      .filter(e => e.checkVisibility()).map(e => e.getBoundingClientRect());
    for (const el of fig.querySelectorAll('*')) {
      if (!el.checkVisibility()) continue;
      for (const qual of ['::before', '::after']) {
        const b = caixaPseudo(el, qual);
        if (!b || (b.w < 0.5 && b.h < 0.5)) continue;
        if (ehSeta(b)) {
          const p = pontaSeta(b);
          if (p) setas.push({b, p, nome: nome(el, qual)});
          continue;
        }
        if (b.w <= 2.5 && b.h > 3) tracos.push({b, vertical: true, nome: nome(el, qual)});
        else if (b.h <= 2.5 && b.w > 3) tracos.push({b, vertical: false, nome: nome(el, qual)});
      }
      const r = el.getBoundingClientRect(), cs = getComputedStyle(el);
      if (cs.backgroundColor !== TRANSPARENTE) {
        const b = {left: r.left, right: r.right, top: r.top, bottom: r.bottom};
        if (r.height <= 2.5 && r.width > 3) tracos.push({b, vertical: false, nome: nome(el)});
        if (r.width <= 2.5 && r.height > 3) tracos.push({b, vertical: true, nome: nome(el)});
      }
    }
    for (const t of tracos) {
      const b = t.b, meioX = (b.left + b.right) / 2, meioY = (b.top + b.bottom) / 2;
      const pontas = t.vertical ? [{x: meioX, y: b.top, lado: 'cima'}, {x: meioX, y: b.bottom, lado: 'baixo'}]
                                : [{x: b.left, y: meioY, lado: 'esquerda'}, {x: b.right, y: meioY, lado: 'direita'}];
      for (const p of pontas) {
        if (alvos.some(r => distancia(p, r) <= TOL)) continue;
        if (tracos.some(o => o !== t && distancia(p, o.b) <= TOL)) continue;
        if (setas.some(s => distancia(p, s.b) <= TOL)) continue;
        const perto = Math.min(Infinity, ...alvos.map(r => distancia(p, r)), ...tracos.filter(o => o !== t).map(o => distancia(p, o.b)));
        achados.push({id, tipo: 'ponta solta', onde: t.nome + ' ' + p.lado, falta: Math.round(perto)});
      }
    }
    for (const s of setas) {
      const d = Math.min(Infinity, ...alvos.map(r => distancia(s.p, r)));
      if (d > TOL) achados.push({id, tipo: 'seta solta', onde: s.nome + ' ' + s.p.dir, falta: Math.round(d)});
    }
  }
  return achados;
}
"""


class Calado(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def paginas_com_esquema(docs, idioma):
    saida = []
    for f in sorted(docs.rglob("index.html")):
        rel = f.parent.relative_to(docs).as_posix()
        ingles = rel == "en" or rel.startswith("en/")
        if (idioma == "pt" and ingles) or (idioma == "en" and not ingles):
            continue
        if 'class="esquema esquema-' in f.read_text(encoding="utf-8"):
            saida.append("" if rel == "." else rel + "/")
    return saida


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("docs", nargs="?", default=str(RAIZ / "docs"))
    ap.add_argument("--larguras", default="1440,1280,1000,900,800,761,760,700,601,600,480,390,360")
    ap.add_argument("--modos", default="0,1,2")
    ap.add_argument("--idioma", default="todos", choices=["pt", "en", "todos"])
    a = ap.parse_args()
    docs = Path(a.docs)
    paginas = paginas_com_esquema(docs, a.idioma)
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Calado, directory=str(docs)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{srv.server_address[1]}/"
    exe = shutil.which("google-chrome") or shutil.which("chromium")
    grupos = defaultdict(lambda: {"larguras": set(), "modos": set(), "paginas": set(), "falta": set()})
    medicoes = 0
    with sync_playwright() as pw:
        nav = pw.chromium.launch(executable_path=exe, args=["--no-sandbox", "--font-render-hinting=none"]) if exe else pw.chromium.launch()
        for largura in [int(x) for x in a.larguras.split(",")]:
            celular = largura < 700
            for modo in a.modos.split(","):
                ctx = nav.new_context(viewport={"width": largura, "height": 900}, device_scale_factor=1, is_mobile=celular,
                                      has_touch=celular, reduced_motion="reduce", color_scheme="light")
                ctx.add_init_script(f"try{{localStorage.setItem('lexp-nivel','{modo}');localStorage.removeItem('lexp-tema')}}catch(e){{}}")
                ctx.route(re.compile(r"^https?://(?!127\.0\.0\.1)"), lambda rota: rota.abort())
                pg = ctx.new_page()
                for url in paginas:
                    pg.goto(base + url, wait_until="load")
                    pg.evaluate("document.fonts.ready.then(() => true)")
                    pg.wait_for_timeout(120)
                    medicoes += 1
                    for ach in pg.evaluate(DETECTOR):
                        g = grupos[(ach["tipo"], ach["id"], ach["onde"])]
                        g["larguras"].add(largura)
                        g["modos"].add(modo)
                        g["paginas"].add(url)
                        g["falta"].add(ach["falta"])
                ctx.close()
        nav.close()
    srv.shutdown()
    print(f"{len(paginas)} páginas com esquema, {medicoes} medições, {len(grupos)} grupos de achados")
    for (tipo, ident, onde), g in sorted(grupos.items()):
        print(f"- {tipo} em {ident}, {onde}")
        print(f"    larguras {sorted(g['larguras'], reverse=True)}, modos {sorted(g['modos'])}, "
              f"distância até o alvo {sorted(g['falta'])[:6]} px, {len(g['paginas'])} página(s), ex. /{sorted(g['paginas'])[0]}")
    return 1 if grupos else 0


if __name__ == "__main__":
    sys.exit(main())
