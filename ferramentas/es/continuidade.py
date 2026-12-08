"""Leitura de continuidade da tese em espanhol, seção a seção, por ordem do autor de 08/12/2026.

A tradução espanhola da tese foi feita em 07/12/2026 por tradutores paralelos, segmento a segmento.
Esta ferramenta põe cada seção em texto corrido, na ordem da página, para a leitura contínua, e grava
as correções numa memória própria de cada revisor, que vence a dos tradutores porque é lida por último.

Uso
    python3 ferramentas/es/continuidade.py lista                  # seções, na ordem do sumário, com palavras
    python3 ferramentas/es/continuidade.py ler <slug> [--pt]      # a seção em espanhol, com a chave de cada segmento
    python3 ferramentas/es/continuidade.py pt <chave>             # o original português (com marcas) de um segmento
    python3 ferramentas/es/continuidade.py gravar <revisor> < correcoes.jsonl
        cada linha {"k": chave, "es": texto corrigido}, com as mesmas marcas numeradas (<1>…</1>) do segmento

As correções vão para traducao/es/saida/zz-continuidade-<revisor>.jsonl. A linha que não bate as marcas é recusada.
Uma correção posterior do mesmo segmento, no mesmo arquivo, vence a anterior.
"""
import json
import re
import sys
from pathlib import Path

from bs4 import BeautifulSoup

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "en"))
from marcas import marcar, assinatura
from segmentos import unidades, interno, html_de, tem_texto, chave

RAIZ = Path(__file__).resolve().parents[2]
TESE = RAIZ / "docs" / "tese"
SAIDA = RAIZ / "traducao" / "es" / "saida"


def memoria():
    mem = {}
    for arq in sorted(SAIDA.glob("*.jsonl")):
        for linha in arq.read_text(encoding="utf-8").splitlines():
            if linha.strip():
                d = json.loads(linha)
                mem[d["k"]] = d["es"]
    return mem


def ordem():
    s = BeautifulSoup((TESE / "index.html").read_text(encoding="utf-8"), "html.parser")
    vistos = []
    for a in s.select("nav.sumario a[href]"):
        slug = a["href"].strip("/").split("/")[-1]
        if (TESE / slug / "index.html").exists() and slug not in vistos:
            vistos.append(slug)
    return vistos


def segmentos(slug):
    """(chave, português marcado) de cada segmento do artigo da seção, na ordem da página."""
    sopa = BeautifulSoup((TESE / slug / "index.html").read_text(encoding="utf-8"), "lxml")
    art = sopa.select_one("article.texto-integral") or sopa.body
    saida, vistos = [], set()
    for el, corrida in unidades(art):
        s = interno(el) if corrida is None else html_de(corrida)
        s = s.strip()
        if not s or not tem_texto(s):
            continue
        k = chave(s)
        if k in vistos:
            continue
        vistos.add(k)
        saida.append((k, marcar(s)[0]))
    return saida


def sem_marcas(s):
    return re.sub(r"</?\d+/?>", "", s)


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "lista"
    if cmd == "lista":
        mem = memoria()
        tot = 0
        for slug in ordem():
            segs = segmentos(slug)
            w = sum(len(sem_marcas(mem.get(k, "")).split()) for k, _ in segs)
            falta = sum(1 for k, _ in segs if k not in mem)
            tot += w
            print(f"{slug}\t{w}\t{len(segs)} segmentos" + (f"\tFALTAM {falta}" if falta else ""))
        print("total", tot)
    elif cmd == "ler":
        mem = memoria()
        slug = sys.argv[2]
        com_pt = "--pt" in sys.argv
        for k, pt in segmentos(slug):
            print(f"[{k}] {mem.get(k, '(SEM TRADUÇÃO) ' + pt)}")
            if com_pt:
                print(f"   PT: {pt}")
            print()
    elif cmd == "pt":
        alvo = sys.argv[2]
        for slug in ordem():
            for k, pt in segmentos(slug):
                if k == alvo:
                    print(pt)
                    return
        print("chave não achada")
    elif cmd == "gravar":
        revisor = re.sub(r"[^a-z0-9-]", "", sys.argv[2].lower())
        orig = {}
        for slug in ordem():
            for k, pt in segmentos(slug):
                orig[k] = pt
        destino = SAIDA / f"zz-continuidade-{revisor}.jsonl"
        ok, ruins = 0, []
        with destino.open("a", encoding="utf-8") as f:
            for l in sys.stdin:
                l = l.strip()
                if not l:
                    continue
                try:
                    d = json.loads(l)
                except Exception:
                    ruins.append(f"JSON inválido: {l[:80]}")
                    continue
                k, es = d.get("k"), d.get("es")
                if k not in orig or not isinstance(es, str) or not es.strip():
                    ruins.append(f"chave desconhecida ou texto vazio: {k}")
                    continue
                if assinatura(es) != assinatura(orig[k]):
                    ruins.append(f"marcas diferentes em {k}: esperado {assinatura(orig[k])}")
                    continue
                f.write(json.dumps({"k": k, "es": es}, ensure_ascii=False) + "\n")
                ok += 1
        print(f"gravadas {ok}. recusadas {len(ruins)}.")
        for r in ruins[:30]:
            print(" ", r)
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
