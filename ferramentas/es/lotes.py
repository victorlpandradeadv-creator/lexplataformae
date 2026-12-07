"""Divide o que falta traduzir para o espanhol em lotes, por página, na ordem do site, com a tese por último.

Uso
    python3 ferramentas/es/gerar_es.py     # refaz traducao/es/faltam.json
    python3 ferramentas/es/lotes.py [limite de palavras] [prefixo]

Lê traducao/es/faltam.json e grava traducao/es/lotes/<prefixo>-site-NN.json e <prefixo>-tese-NN.json.
Feito em 07/12/2026, a partir de ferramentas/en/lotes.py.
"""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "en"))
from marcas import marcar

RAIZ = Path(__file__).resolve().parents[2]
T = RAIZ / "traducao" / "es"
LIMITE = int(sys.argv[1]) if len(sys.argv) > 1 else 15000
PREFIXO = sys.argv[2] if len(sys.argv) > 2 else "es"
(T / "lotes").mkdir(exist_ok=True)
ORDEM = ["index.html", "problemas", "caminho", "siga", "direitos", "como-reclamar", "aviso", "autor", "conceitos", "plataformas",
         "casos", "alem-do-consumo", "saida-responsavel", "do-fato-ao-pedido", "doutrina", "roteiro", "legislacao", "instrumentos",
         "epigrafes", "metodo", "fundamentos", "dogmatica", "objeto-e-instrumentos", "linguagem-geometrica", "autores", "referencias"]


def peso(p):
    top = p.split("/")[0]
    return (ORDEM.index(top) if top in ORDEM else 50, p)


faltam = json.loads((T / "faltam.json").read_text(encoding="utf-8"))
feitos = set()
for arq in (T / "lotes").glob("*.json"):
    feitos |= {x["k"] for x in json.loads(arq.read_text(encoding="utf-8"))}
vistos = set()
for grupo in ("site", "tese"):
    segs = []
    for x in faltam:
        if x["k"] in vistos or x["k"] in feitos:
            continue
        if (grupo == "tese") != x["pagina"].startswith("tese/"):
            continue
        vistos.add(x["k"])
        segs.append(x)
    segs.sort(key=lambda x: peso(x["pagina"]))
    lotes, atual, w = [], [], 0
    for x in segs:
        m = marcar(x["pt"])[0] if x["tipo"] == "html" else x["pt"]
        n = len(re.sub(r"<[^>]+>", " ", m).split())
        if atual and w + n > LIMITE:
            lotes.append(atual); atual, w = [], 0
        atual.append({"k": x["k"], "pagina": x["pagina"], "pt": m}); w += n
    if atual:
        lotes.append(atual)
    for i, l in enumerate(lotes, 1):
        (T / "lotes" / f"{PREFIXO}-{grupo}-{i:02d}.json").write_text(json.dumps(l, ensure_ascii=False, indent=1), encoding="utf-8")
    print(grupo, len(lotes), "lotes", sum(len(l) for l in lotes), "segmentos")
