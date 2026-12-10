"""Extrai do banco de notas e referências conferido pelo autor os trechos integrais das obras citadas.

Uso: python3 ferramentas/extrair_banco.py <banco.pdf> [saida.json]

O banco do capítulo 6 traz, para cada obra, o modelo da citação usada na tese e as passagens conferidas, cada uma
com a página. Só as passagens entram na saída. Interpretações, funções, buscas e notas de elaboração ficam de fora,
porque são bastidor e não texto de terceiro conferido. A obra é a do modelo da citação, com o ano da lista de
referências da tese, por ordem do autor de 10/12/2026. Passagem que cita outra obra (o autor citado dentro da obra)
fica com a própria citação. Feito em 10/12/2026.
"""
import json, re, subprocess, sys, unicodedata

def norm(s):
    s = unicodedata.normalize("NFKD", s.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", " ", s).strip()

def texto_do_pdf(caminho):
    t = subprocess.run(["pdftotext", caminho, "-"], capture_output=True, text=True, check=True).stdout
    t = t.replace("\x0c", "\n").replace("￼", "")
    linhas = [l.rstrip() for l in t.split("\n")]
    out = ""
    for l in linhas:
        if not out:
            out = l
        elif out.endswith("-") and re.search(r"[a-zà-ú]-$", out) and l[:1].islower():
            out += l
        elif l == "":
            out += "\n\n"
        else:
            out += ("" if out.endswith("\n") else " ") + l
    return out

MODELO = re.compile(r"\[(?:MODELO DE )?CITAÇ(?:ÃO|ÕES):\s*\(([^()]*?)\)\]")
# A passagem não atravessa interpretação, outra passagem nem nota de elaboração.
_SEM = r"(?!Interpreta|Citação\s*\d|\[NE |\]\s*\[|SUBSTRATO|FUNÇÃO)"
_REF = r"\s*\(([^()]*?\d{4}[^()]*?)\)"
# Aspas curvas primeiro, porque a passagem pode ter aspas retas dentro. As retas só valem fora das curvas.
CITA_CURVA = re.compile(r"“((?:" + _SEM + r"[^”]){25,}?)”" + _REF)
CITA_RETA = re.compile(r"\"((?:" + _SEM + r"[^\"“”]){25,}?)\"" + _REF)


class _Cita:
    @staticmethod
    def finditer(t):
        curvas = list(CITA_CURVA.finditer(t))
        ocupado = [(m.start(), m.end()) for m in curvas]
        retas = [m for m in CITA_RETA.finditer(t) if not any(a <= m.start() < b or a < m.end() <= b for a, b in ocupado)]
        return sorted(curvas + retas, key=lambda m: m.start())


CITA = _Cita

def partes_cita(c):
    m = re.match(r"\s*(.+?),\s*(\[?\d{4}\??\]?[a-z]?)(?:,\s*(.*))?$", c.strip())
    if not m:
        return None
    return m.group(1).strip(), m.group(2), (m.group(3) or "").strip()

def paginas(txt):
    ps = []
    for a, b in re.findall(r"(\d+)(?:\s*[-–]\s*(\d+))?", txt):
        a = int(a); b = int(b) if b else a
        if b < a and len(str(b)) < len(str(a)):
            b = int(str(a)[: len(str(a)) - len(str(b))] + str(b))
        ps.extend(range(a, min(b, a + 30) + 1))
    return ps

def extrair(caminho):
    t = texto_do_pdf(caminho)
    marcas = list(MODELO.finditer(t))
    saida, vistos = [], {}
    for i, m in enumerate(marcas):
        regiao = t[m.end(): marcas[i + 1].start() if i + 1 < len(marcas) else len(t)]
        modelo = partes_cita(m.group(1))
        modelo_cita = m.group(1)
        if not modelo or modelo_cita.startswith("Brasil"):
            continue
        aut_mod = norm(modelo_cita.split(",")[0].split(";")[0]).split()[0]
        ano_mod = re.search(r"\[?\d{4}\??\]?[a-z]?", modelo_cita).group(0)
        # As notas de elaboração (NE) trazem só fragmentos das passagens, já cobertos pelo levantamento, e ficam de fora.
        fim_ne = re.compile(r"\[NE |\[SUBSTRATO|\[CITAÇÃO A BUSCAR|\[6\.\d|Função:|\[FUNÇÃO")
        nes = []
        for n in re.finditer(r"\[NE ", regiao):
            f = fim_ne.search(regiao, n.start() + 4)
            nes.append((n.start(), f.start() if f else len(regiao)))
        for q in CITA.finditer(regiao):
            if any(a <= q.start() < b for a, b in nes):
                continue
            texto = re.sub(r"\s+", " ", q.group(1)).strip()
            # Aspas retas da interpretação podem abrir a captura antes da passagem. A passagem começa nas últimas aspas curvas.
            if re.search(r"Citação \d|Interpretação", texto) or re.match(r"[.,;:]", texto):
                if "“" not in texto:
                    continue
                texto = texto.rsplit("“", 1)[1].strip()
                if len(texto) < 25:
                    continue
            pc = partes_cita(q.group(2))
            if not pc or not re.search(r"\d", pc[2]):
                continue
            aut_q = norm(pc[0].split(";")[0]).split()[0]
            if aut_q == aut_mod:
                autores, ano = modelo_cita.rsplit(",", 2)[0] if modelo_cita.count(",") >= 2 else modelo_cita.split(",")[0], ano_mod
            else:
                autores, ano = pc[0], pc[1]
            autores = re.sub(r"\bJunior\b", "Jr.", autores)
            # Hífen de quebra de linha que sobrou da cópia da obra para o banco.
            texto = texto.replace("medi-da", "medida")
            pag = pc[2]
            reg = {"autores": autores.strip(), "ano": ano, "pagina": pag, "paginas": paginas(pag), "texto": texto}
            chave = (norm(autores), ano.strip("[]"), norm(texto))
            # A mesma passagem aparece no levantamento e nas notas. Fica a forma mais longa.
            repetida = None
            for k, j in vistos.items():
                if k[0] == chave[0] and k[1] == chave[1] and (chave[2] in k[2] or k[2] in chave[2]):
                    repetida = (k, j); break
            if repetida:
                k, j = repetida
                if len(texto) > len(saida[j]["texto"]):
                    saida[j] = reg; del vistos[k]; vistos[chave] = j
                continue
            vistos[chave] = len(saida)
            saida.append(reg)
    return saida

if __name__ == "__main__":
    dados = extrair(sys.argv[1])
    destino = sys.argv[2] if len(sys.argv) > 2 else "estrutura/acervo/trechos-banco.json"
    json.dump({"fonte": "Banco de notas e referências do capítulo 6, conferido pelo autor", "data": "2026-12-10", "trechos": dados},
              open(destino, "w"), ensure_ascii=False, indent=1)
    print(len(dados), "trechos")
