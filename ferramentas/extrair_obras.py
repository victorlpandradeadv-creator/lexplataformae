"""Extrai a monografia (2018) e a dissertação (2021) em seções citáveis.

Uso
    python3 ferramentas/extrair_obras.py <pdf da monografia> <pdf da dissertação>

Os PDFs não ficam no repositório. As versões integrais estão no repositório
institucional da UNESP, e é para lá que o site aponta. Grava
dados/corpus-monografia.json e dados/corpus-dissertacao.json no mesmo formato
de dados/corpus.json, reaproveitando o extrator da tese.

Expansão de 18/12/2026, por ordem do autor.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import extrair_corpus as ec  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent

OBRAS = {
    "monografia": {
        "sumario_pdf": range(13, 15),
        "deslocamento": 2,
        "primeira": 13,
        "ultima": 139,
        "extras": [{"n": "", "titulo": "REFERÊNCIAS", "pagina": 116, "slug": "referencias"},
                   {"n": "", "titulo": "APÊNDICE A – Depoimentos", "pagina": 130, "slug": "apendice-a"}],
    },
    "dissertacao": {
        "sumario_pdf": range(12, 13),
        "deslocamento": 2,
        "primeira": 11,
        "ultima": 252,
        "extras": [{"n": "", "titulo": "REFERÊNCIAS", "pagina": 181, "slug": "referencias"}],
    },
}


def sumario(pdf, cfg):
    texto = subprocess.run(["pdftotext", "-layout", "-f", str(cfg["sumario_pdf"].start),
                            "-l", str(cfg["sumario_pdf"].stop - 1), str(pdf), "-"],
                           capture_output=True, text=True, check=True).stdout
    a = texto.index("SUMÁRIO")
    b = re.search(r"\n\s*REFERÊNCIAS", texto[a:]).start() + a
    toc = []
    for linha in re.sub(r"-\n\s+", "-", texto[a + 7:b]).split("\n"):
        pass
    s = ec.norm(texto[a + 7:b])
    ents = re.findall(r"(\d+(?:\.\d+)*) (.+?)\s*\.{2,}\s*(\d{1,3})(?= \d+(?:\.\d+)* |$| [A-ZÀ-Ú])", s)
    toc = [{"n": n, "titulo": t.strip().rstrip(".").strip(), "pagina": int(p)} for n, t, p in ents]
    for t in toc:
        t["slug"] = t["n"].replace(".", "-")
    toc += [dict(e) for e in cfg["extras"]]
    for i in range(len(toc) - 1):
        assert toc[i]["pagina"] <= toc[i + 1]["pagina"], f"sumário fora de ordem em {toc[i]}"
    return toc


def extrair(nome, pdf):
    cfg = OBRAS[nome]
    ec.PDF = Path(pdf)
    ec.SAIDA = RAIZ / "dados" / f"corpus-{nome}.json"
    ec.DESLOCAMENTO = cfg["deslocamento"]
    ec.PRIMEIRA, ec.ULTIMA = cfg["primeira"], cfg["ultima"]
    ec.EPIGRAFES = {"epigrafes": []}
    ec.ler_sumario = lambda doc: sumario(pdf, cfg)
    ec.ler_resumo = lambda doc: ler_resumo(doc)
    ec.main()
    dados = json.loads(ec.SAIDA.read_text(encoding="utf-8"))
    dados["fonte"] = nome
    ec.SAIDA.write_text(json.dumps(dados, ensure_ascii=False), encoding="utf-8")


def ler_resumo(doc):
    for i in range(4, 14):
        texto = doc[i].get_text()
        if "RESUMO" in texto and "Palavras-chave" in texto:
            corpo = texto[texto.index("RESUMO") + 6:texto.index("Palavras-chave")]
            chaves = texto[texto.index("Palavras-chave") + 14:].lstrip(": ").split("\n\n")[0]
            return {"pagina_pdf": i + 1, "texto": ec.norm(corpo),
                    "palavras_chave": [ec.norm(k).rstrip(".") for k in re.split(r"[.;]\s", ec.norm(chaves)) if k.strip()]}
    return None


if __name__ == "__main__":
    extrair("monografia", sys.argv[1])
    extrair("dissertacao", sys.argv[2])
