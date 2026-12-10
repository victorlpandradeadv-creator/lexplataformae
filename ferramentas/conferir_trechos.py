"""Confere as citações diretas da tese contra as passagens do banco conferido pelo autor.

Cada citação literal do texto integral seguida de referência com página é procurada, sem acentos e pontuação, nas
passagens da mesma obra no banco. Relata as que não aparecem e as citações com página que o banco não cobre, para o
autor decidir se o erro é da página ou do banco. Não muda nada. Rodar com python3 ferramentas/conferir_trechos.py.
Feito em 10/12/2026.
"""
import html, json, re, sys, unicodedata
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
sys.argv = sys.argv[:1]
import gerar_site as g

def norm(s):
    s = unicodedata.normalize("NFKD", s.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", " ", s).strip()

def texto(h):
    return html.unescape(re.sub(r"<[^>]+>", "", h))

T = g.trechos_banco()
iguais = divergentes = sem_pagina = 0
relatorio = {"divergentes": [], "sem_pagina": []}
for sec in g.SECOES:
    blocos = [b.get("html", "") for b in sec["blocos"]] + [n.get("html", "") if isinstance(n, dict) else "" for n in sec.get("notas", [])]
    for b in blocos:
        t = re.sub(r"\s+", " ", texto(b))
        for m in re.finditer(r"\(([^()]{3,400})\)", t):
            achados = g.unidades_citacao(m.group(1))
            for a in achados:
                e = a["entrada"]
                if e["id"] not in T or not a["pagina"]:
                    continue
                trechos = g._trechos_para(e, a["pagina"])
                if not trechos:
                    sem_pagina += 1
                    relatorio["sem_pagina"].append({"secao": sec["n"], "citacao": m.group(1)})
                    continue
                antes = t[max(0, m.start() - 600):m.start()]
                q = re.findall(r"[“\"]([^”\"]{30,})[”\"]\s*$", antes.rstrip())
                if not q:
                    continue
                alvo = norm(q[-1])
                pedacos = [p for p in re.split(r"\s*\[\s*\.\.\.\s*\]\s*|\s*\.\.\.\s*", q[-1]) if len(p) > 20]
                base = " ".join(norm(x["texto"]) for x in trechos)
                if all(norm(p) in base for p in pedacos):
                    iguais += 1
                else:
                    divergentes += 1
                    relatorio["divergentes"].append({"secao": sec["n"], "citacao": m.group(1), "tese": q[-1][:300]})
print(f"citações diretas iguais ao banco {iguais}, divergentes {divergentes}, citações com página fora do banco {sem_pagina}")
json.dump(relatorio, open(Path(__file__).parent.parent / "estrutura" / "acervo" / "conferencia-trechos.json", "w"), ensure_ascii=False, indent=1)
