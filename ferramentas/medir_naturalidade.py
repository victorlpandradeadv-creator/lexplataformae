"""Mede os sinais de texto pouco natural na prosa leiga, pela revisão de linguagem de 10/12/2026.

Uso
    python3 ferramentas/medir_naturalidade.py            # relatório
    python3 ferramentas/medir_naturalidade.py --frases   # lista as frases com vocabulário de bancada

Lê os arquivos de origem da Informação, sem as citações (linhas que começam por >) e sem cabeçalhos de formato.
Não falha por si. Serve para comparar uma rodada com a anterior e achar onde reler com ouvido humano.
"""
import collections
import re
import sys
from pathlib import Path

ARQUIVOS = ["problemas.md", "camada-externa.md", "percurso.md", "direitos.md", "siga.md",
            "como-reclamar.md", "alem-do-consumo.md", "saida-responsavel.md", "aviso.md"]
# Palavras que a tese usa como conceito e que na prosa leiga viram metáfora vaga.
BANCADA = re.compile(r"\b(operar|portão|peças?|régua|chão|gramática|fruição|governança|governad[oa]s?|regime|"
                     r"arquitetura|saliência|mobilizad[oa]s?|lugar|caminho|desenho|ambiente|sinais)\b", re.I)
IMPERATIVO_DIDATICO = re.compile(r"\b(Pense|Imagine|Repare|Veja|Olhe|Suponha|Perceba|Considere)\b")


def frases_e_titulos(raiz):
    frases, titulos = [], []
    for nome in ARQUIVOS:
        arq = raiz / "conteudo" / nome
        if not arq.exists():
            continue
        for n, linha in enumerate(arq.read_text(encoding="utf-8").splitlines(), 1):
            l = linha.strip()
            if l.startswith("### ") and "?" in l:
                titulos.append((nome, n, l[4:].split(" ", 1)[-1]))
                continue
            if not l or l.startswith((">", "#", "|", "-", "`", "<", "!", "fonte:")):
                continue
            l = re.sub(r"^\d ", "", l)
            for f in re.split(r"(?<=[.?!])\s+", l):
                if len(f.split()) >= 3:
                    frases.append((nome, n, f))
    return frases, titulos


def main():
    raiz = Path(__file__).resolve().parent.parent
    frases, titulos = frases_e_titulos(raiz)
    tam = [len(f.split()) for _, _, f in frases]
    print(f"frases {len(frases)}, média {sum(tam) / len(tam):.1f} palavras")
    print(f"títulos de campo em pergunta {len(titulos)}")
    perg = sum(f.endswith("?") for _, _, f in frases)
    print(f"frases em pergunta {perg} ({100 * perg / len(frases):.1f}%)")
    banc = [(a, n, f) for a, n, f in frases if BANCADA.search(f)]
    print(f"frases com vocabulário de bancada {len(banc)} ({100 * len(banc) / len(frases):.1f}%)")
    cont = collections.Counter(m.group(0).lower() for _, _, f in frases for m in BANCADA.finditer(f))
    print("  ", ", ".join(f"{p} {c}" for p, c in cont.most_common(15)))
    imp = [(a, n, f) for a, n, f in frases if IMPERATIVO_DIDATICO.search(f)]
    print(f"imperativo didático {len(imp)}")
    for a, n, f in imp:
        print(f"   {a}:{n} {f[:100]}")
    pode = sum(bool(re.search(r"\bpode(m)?\b", f)) for _, _, f in frases)
    print(f"frases com pode ou podem {pode} ({100 * pode / len(frases):.1f}%)")
    mas = sum(", mas " in f for _, _, f in frases)
    print(f"contraste com , mas {mas} ({100 * mas / len(frases):.1f}%)")
    aberturas = collections.Counter(" ".join(f.split()[:3]) for _, _, f in frases)
    print("aberturas repetidas", ", ".join(f"{a} ({c})" for a, c in aberturas.most_common(12) if c >= 8))
    if "--frases" in sys.argv:
        for a, n, f in banc:
            print(f"{a}:{n} {f}")


if __name__ == "__main__":
    main()
