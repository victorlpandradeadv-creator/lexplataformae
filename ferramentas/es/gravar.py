"""Grava traduções espanholas de um lote. Lê do stdin uma tradução por linha, em JSON {"k": ..., "es": ...}.

Uso
    python3 ferramentas/es/gravar.py es-site-03 --faltam 40   # lista o que falta, em ordem
    python3 ferramentas/es/gravar.py es-site-03 < traducoes.jsonl
Confere as marcas numeradas contra o original e recusa a linha que não bate.
Recusa também, na prosa do site (fora de tese/), ponto e vírgula, dois pontos e travessão que o original não tem,
e pergunta sem o sinal de abertura. Feito em 07/12/2026, a partir de ferramentas/en/gravar.py.
"""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "en"))
from marcas import assinatura

RAIZ = Path(__file__).resolve().parents[2]
lote = sys.argv[1]
orig = {x["k"]: x for x in json.loads((RAIZ / "traducao" / "es" / "lotes" / f"{lote}.json").read_text())}
saida = RAIZ / "traducao" / "es" / "saida" / f"{lote}.jsonl"
saida.parent.mkdir(exist_ok=True)
feitos = {}
if saida.exists():
    for l in saida.read_text().splitlines():
        if l.strip():
            d = json.loads(l); feitos[d["k"]] = d["es"]
if "--faltam" in sys.argv:
    i = sys.argv.index("--faltam")
    n = int(sys.argv[i + 1]) if len(sys.argv) > i + 1 else 40
    falta = [x for k, x in orig.items() if k not in feitos]
    print(f"# faltam {len(falta)} de {len(orig)}")
    for x in falta[:n]:
        print(json.dumps({"k": x["k"], "pagina": x["pagina"], "pt": x["pt"]}, ensure_ascii=False))
    sys.exit()


def texto(s):
    return re.sub(r"<[^>]+>", " ", s)


def problema(pt, es, pagina):
    if pagina.startswith("tese/"):
        return None
    tp, te = texto(pt), texto(es)
    for sinal, nome in ((";", "ponto e vírgula"), ("—", "travessão"), ("–", "travessão")):
        if te.count(sinal) > tp.count(sinal):
            return f"{nome} que o original não tem"
    # dois pontos fora de hora (10:30), de endereço e de referência
    dp = lambda t: len(re.findall(r"(?<![0-9]):(?![0-9/])", re.sub(r"[a-z]+://\S+", "", t)))
    if dp(te) > dp(tp):
        return "dois pontos que o original não tem"
    # Datas incertas das referências ([201-?], [202-?]b) e endereços não são perguntas. 07/12/2026.
    sem_ref = re.sub(r"\[[^\]]*\]", "", re.sub(r"https?://\S+", "", te))
    # Pergunta que vem igual do original (título de obra em português, citação em outra língua) não pede ¿.
    tp_sem = re.sub(r"\[[^\]]*\]", "", re.sub(r"https?://\S+", "", tp))
    fecha = sum(1 for m in re.finditer(r"\?(?![^\s<]*[=&])", sem_ref) if sem_ref[max(0, m.start() - 20):m.start() + 1] not in tp_sem)
    abre = te.count("¿") - sum(1 for m in re.finditer("¿", te) if False)
    if fecha > abre:
        return "pergunta sem ¿"
    return None


ok, ruins = 0, []
with saida.open("a") as f:
    for l in sys.stdin:
        l = l.strip()
        if not l:
            continue
        try:
            d = json.loads(l)
        except Exception:
            ruins.append(f"JSON inválido: {l[:80]}"); continue
        k, es = d.get("k"), d.get("es")
        if k not in orig or not isinstance(es, str) or not es.strip():
            ruins.append(f"chave desconhecida ou vazia: {k}"); continue
        if assinatura(es) != assinatura(orig[k]["pt"]):
            ruins.append(f"marcas diferentes em {k}: esperado {assinatura(orig[k]['pt'])}"); continue
        pr = problema(orig[k]["pt"], es, orig[k]["pagina"])
        if pr:
            ruins.append(f"{k}: {pr}"); continue
        f.write(json.dumps({"k": k, "es": es}, ensure_ascii=False) + "\n"); feitos[k] = es; ok += 1
print(f"gravadas {ok}. recusadas {len(ruins)}. faltam {len(orig) - len(feitos)} de {len(orig)}.")
for r in ruins[:20]:
    print(" ", r)
