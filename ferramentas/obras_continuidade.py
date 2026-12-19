"""Leitura de continuidade das obras anteriores (monografia e dissertação), em inglês ou espanhol, por ordem do autor de 18/12/2026.

Uso
    python3 ferramentas/obras_continuidade.py <en|es> lista
    python3 ferramentas/obras_continuidade.py <en|es> ler <obra>/<slug> [--pt]   # ex.: monografia/2-1, dissertacao/indice, dissertacao/referencias
    python3 ferramentas/obras_continuidade.py <en|es> gravar <revisor> < correcoes.jsonl
        cada linha {"k": chave, "en"|"es": texto corrigido}, com as mesmas marcas numeradas do segmento

As correções vão para traducao/[es/]saida/zz-obras-<revisor>.jsonl, lida por último.
"""
import json, re, sys
from pathlib import Path
from bs4 import BeautifulSoup
sys.path.insert(0, str(Path(__file__).resolve().parent / "en"))
from marcas import marcar, assinatura
from segmentos import unidades, interno, html_de, tem_texto, chave

RAIZ = Path(__file__).resolve().parents[1]
DOCS = RAIZ / "docs"
OBRAS = ["monografia", "dissertacao"]

def saida(lang):
    return RAIZ / "traducao" / ("saida" if lang == "en" else "es/saida")

def memoria(lang):
    mem = {}
    for arq in sorted(saida(lang).glob("*.jsonl")):
        for l in arq.read_text(encoding="utf-8").splitlines():
            if l.strip():
                d = json.loads(l)
                if lang in d:
                    mem[d["k"]] = d[lang]
    return mem

def ordem():
    out = []
    for obra in OBRAS:
        out.append(f"{obra}/indice")
        s = BeautifulSoup((DOCS / obra / "index.html").read_text(encoding="utf-8"), "html.parser")
        for a in s.select("nav.sumario a[href]"):
            slug = a["href"].split("#")[0].strip("/").split("/")[-1]
            p = f"{obra}/{slug}"
            if slug != obra and (DOCS / obra / slug / "index.html").exists() and p not in out:
                out.append(p)
        for d in sorted((DOCS / obra).iterdir()):
            p = f"{obra}/{d.name}"
            if d.is_dir() and (d / "index.html").exists() and p not in out:
                out.append(p)
    return out

def arquivo(p):
    obra, slug = p.split("/")
    return DOCS / obra / "index.html" if slug == "indice" else DOCS / obra / slug / "index.html"

def segmentos(p):
    sopa = BeautifulSoup(arquivo(p).read_text(encoding="utf-8"), "lxml")
    raiz = sopa.select_one("main") or sopa.body
    res, vistos = [], set()
    for el, corrida in unidades(raiz):
        s = (interno(el) if corrida is None else html_de(corrida)).strip()
        if not s or not tem_texto(s):
            continue
        k = chave(s)
        if k in vistos:
            continue
        vistos.add(k)
        res.append((k, marcar(s)[0]))
    return res

def sem(s):
    return re.sub(r"</?\d+/?>", "", s)

def main():
    lang, cmd = sys.argv[1], sys.argv[2]
    if cmd == "lista":
        mem = memoria(lang); tot = 0
        for p in ordem():
            segs = segmentos(p)
            w = sum(len(sem(mem.get(k, "")).split()) for k, _ in segs); tot += w
            falta = sum(1 for k, _ in segs if k not in mem)
            print(f"{p}\t{w}\t{len(segs)}" + (f"\tFALTAM {falta}" if falta else ""))
        print("total", tot)
    elif cmd == "ler":
        mem = memoria(lang)
        for k, pt in segmentos(sys.argv[3]):
            print(f"[{k}] {mem.get(k, '(SEM TRADUÇÃO) ' + pt)}")
            if "--pt" in sys.argv:
                print(f"   PT: {pt}")
            print()
    elif cmd == "gravar":
        rev = re.sub(r"[^a-z0-9-]", "", sys.argv[3].lower())
        orig = {k: pt for p in ordem() for k, pt in segmentos(p)}
        dest = saida(lang) / f"zz-obras-{rev}.jsonl"
        ok, ruins = 0, []
        with dest.open("a", encoding="utf-8") as f:
            for l in sys.stdin:
                l = l.strip()
                if not l: continue
                try: d = json.loads(l)
                except Exception: ruins.append("JSON inválido " + l[:60]); continue
                k, t = d.get("k"), d.get(lang)
                if k not in orig or not isinstance(t, str) or not t.strip():
                    ruins.append(f"chave desconhecida ou vazia {k}"); continue
                if assinatura(t) != assinatura(orig[k]):
                    ruins.append(f"marcas diferentes em {k}: {assinatura(orig[k])}"); continue
                f.write(json.dumps({"k": k, lang: t}, ensure_ascii=False) + "\n"); ok += 1
        print(f"gravadas {ok}. recusadas {len(ruins)}.")
        for r in ruins[:30]: print(" ", r)

if __name__ == "__main__":
    main()
