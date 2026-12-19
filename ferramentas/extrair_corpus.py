"""Extrai a tese em seções citáveis e grava dados/corpus.json.

Uso
    python3 ferramentas/extrair_corpus.py

Lê o PDF com PyMuPDF (pip install pymupdf). Separa corpo, citações longas e
notas de rodapé pelo tamanho da fonte e pela margem de cada página. Divide o
texto pelas entradas do sumário. Marca o início de cada página impressa, para
que toda referência do site possa apontar para o trecho exato.

As páginas de epígrafe não são transcritas. As letras das canções ficam fora
do site e aparecem apenas como referência, com remissão ao PDF.
"""
import html
import json
import re
import subprocess
import unicodedata
from pathlib import Path

import pymupdf

RAIZ = Path(__file__).resolve().parent.parent
PDF = RAIZ / "tese" / "andrade-2026-tese-oic-lex-plataformae.pdf"
SAIDA = RAIZ / "dados" / "corpus.json"
EPIGRAFES = json.loads((RAIZ / "dados" / "epigrafes.json").read_text(encoding="utf-8"))
DESLOCAMENTO = 2          # página impressa = página do PDF - 2
PRIMEIRA, ULTIMA = 21, 829  # páginas impressas do texto, da introdução ao fim das referências
SUMARIO_PDF = range(16, 21)  # páginas do PDF que trazem o sumário


def norm(t):
    t = unicodedata.normalize("NFC", t).replace("­", "")
    return re.sub(r"\s+", " ", t).strip()


def chave(t):
    """Forma reduzida para comparar títulos do sumário com títulos do texto."""
    t = unicodedata.normalize("NFKD", t.lower())
    t = "".join(ch for ch in t if ch.isalnum())
    return t


def ler_sumario(doc):
    # O sumário é lido com o pdftotext, que preserva melhor os espaços das linhas pontilhadas.
    paginas = subprocess.run(["pdftotext", "-layout", "-f", str(SUMARIO_PDF.start), "-l", str(SUMARIO_PDF.stop - 1), str(PDF), "-"],
                             capture_output=True, text=True, check=True).stdout
    texto = paginas
    a = texto.index("SUMÁRIO")
    b = texto.index("REFERÊNCIAS", a)
    s = norm(texto[a + 7:b])
    s = re.sub(r"(?<=[A-Za-zÀ-ú])- (?=[A-Za-zÀ-ú])", "-", s)
    ents = re.findall(r"(\d+(?:\.\d+)*) (.+?)\s*(?:\.+\s*|(?<=[a-zà-ú]))(\d{2,3})(?= \d+(?:\.\d+)* [A-ZÀ-Ú]| ?$)", s)
    toc = [{"n": n, "titulo": t.strip().rstrip(".").strip(), "pagina": int(p)} for n, t, p in ents]
    toc.append({"n": "", "titulo": "REFERÊNCIAS", "pagina": 803})
    for i in range(len(toc) - 1):
        assert toc[i]["pagina"] <= toc[i + 1]["pagina"], f"sumário fora de ordem em {toc[i]['n']}"
    for t in toc:
        t["slug"] = t["n"].replace(".", "-") if t["n"] else "referencias"
    return toc


def estilo(span):
    f = span["font"]
    return ("Bold" in f, "Italic" in f)


def html_spans(spans, limite):
    """Converte spans em HTML mínimo. Números em corpo menor que o limite viram chamadas de nota."""
    saida = []
    for s in spans:
        t = s["text"]
        if not t:
            continue
        if s["size"] < limite and t.strip().isdigit():
            n = t.strip()
            saida.append(f'<sup class="nota-ref"><a href="#n{n}" id="r{n}">{n}</a></sup>')
            continue
        negrito, italico = estilo(s)
        trecho = html.escape(t, quote=False)
        if italico:
            trecho = f"<em>{trecho}</em>"
        if negrito:
            trecho = f"<strong>{trecho}</strong>"
        saida.append(trecho)
    h = "".join(saida)
    return h.replace("</em><em>", "").replace("</strong><strong>", "")


def tabela_html(tabela, pagina, marca=None):
    """Quadro da tese em HTML, com a marca da página antes dele quando ela ainda não foi posta."""
    def celula(caixa, tag):
        # Linha a linha, com o itálico e o negrito da tese (dark patterns, p. 600, 22/11/2026).
        if not caixa:
            return f"<{tag}></{tag}>"
        h = ""
        for b in pagina.get_text("dict", clip=caixa)["blocks"]:
            for l in b.get("lines", []):
                sp = [s for s in l["spans"] if s["text"]]
                if sp:
                    h = juntar(h, html_spans(sp, 0))
        h = re.sub(r"\s+", " ", unicodedata.normalize("NFC", h).replace("­", "")).strip()
        h = re.sub(r"\s+(</(?:em|strong)>)", r"\1", h)
        return f"<{tag}>{h}</{tag}>"
    corpo = ""
    for i, linha in enumerate(tabela.rows):
        corpo += "<tr>" + "".join(celula(c, "th" if i == 0 else "td") for c in linha.cells) + "</tr>"
    return (marca or "") + f"<table>{corpo}</table>"


_MARCA = re.compile(r'<span class="pg-marca"[^>]*>[^<]*</span>')


def juntar_tabelas(anterior, seguinte):
    """Junta à tabela anterior a continuação dela na página seguinte, quando o cabeçalho se repete.
    Devolve None quando as duas tabelas não são o mesmo quadro."""
    marca = _MARCA.match(seguinte)
    marca_html = marca.group(0) if marca else ""
    corpo = seguinte[marca.end():] if marca else seguinte
    linhas_a = re.findall(r"<tr>(.*?)</tr>", anterior, re.S)
    linhas_b = re.findall(r"<tr>(.*?)</tr>", corpo, re.S)
    if not linhas_a or not linhas_b or linhas_a[0] != linhas_b[0]:
        return None
    celulas = lambda linha: re.findall(r"<(t[hd])>(.*?)</\1>", linha, re.S)
    novas = linhas_b[1:]
    if novas:
        cont = celulas(novas[0])
        ultima = celulas(linhas_a[-1])
        if cont and len(cont) == len(ultima) and not cont[0][1].strip() and len(linhas_a) > 1:
            # A primeira linha da página nova continua a última da página anterior, célula a célula.
            juntas = []
            for (tag, antes), (_, depois) in zip(ultima, cont):
                if depois.strip():
                    meio = (" " + marca_html + " ") if marca_html else " "
                    antes = antes.rstrip() + meio + depois.lstrip()
                    marca_html = ""
                juntas.append(f"<{tag}>{antes}</{tag}>")
            linhas_a[-1] = "".join(juntas)
            novas = novas[1:]
    if marca_html and novas:
        # Sem linha partida, a marca abre a primeira célula da página nova.
        novas[0] = re.sub(r"^<(t[hd])>", lambda m: f"<{m.group(1)}>{marca_html} ", novas[0], count=1)
        marca_html = ""
    if marca_html:
        return None
    prefixo = anterior[:anterior.find("<table>")]
    return prefixo + "<table>" + "".join(f"<tr>{l}</tr>" for l in linhas_a + novas) + "</table>"


# Começo de entrada da lista de referências, com o sobrenome ou o nome da entidade em caixa alta.
# Na virada de página a entrada nova não tem linha vazia antes dela, e sem isso colava na anterior (22/11/2026).
INICIO_ENTRADA = re.compile(r"^\s*(?:<strong>)?[A-Z0-9ÁÉÍÓÚÂÊÔÃÕÇÜ][A-Z0-9ÁÉÍÓÚÂÊÔÃÕÇÜ'’&\-\. ]*?[A-Z0-9ÁÉÍÓÚÂÊÔÃÕÇÜ…\.](?:</strong>)?[,.]")


def juntar(atual, novo):
    if not atual:
        return novo.lstrip()
    # A marca de página não conta como texto ao decidir a junção (watch-<marca>party, 22/11/2026).
    cru = re.sub(r"<[^>]+>", "", _MARCA.sub("", atual))
    limpo = cru.rstrip()
    seguinte = re.sub(r"<[^>]+>", "", _MARCA.sub("", novo)).lstrip()
    if not limpo:
        return atual.rstrip() + " " + novo.lstrip()
    if limpo.endswith("-") and len(limpo) > 1:
        # Palavra composta ou intervalo partido no fim da linha (vale-tudo, 15-16, [202-?], 2007-2009).
        # O espaço depois do hífen, quando a própria linha o traz, fica (produzir- tal, nota 328).
        if (limpo[-2].isalpha() or limpo[-2].isdigit()) and cru == limpo:
            return atual.rstrip() + novo.lstrip()
    if limpo.endswith("–") and len(limpo) > 1 and limpo[-2].isdigit() and seguinte[:1].isdigit():
        return atual.rstrip() + novo.lstrip()
    # Endereço da web partido na linha. Só se cola quando o endereço ainda não fechou com ponto.
    ultimo = limpo.split(" ")[-1]
    if re.match(r"\(?(?:https?://|www\.)", ultimo) and not ultimo.endswith("."):
        return atual.rstrip() + novo.lstrip()
    return atual.rstrip() + " " + novo.lstrip()


def ler_resumo(doc):
    """Resumo e palavras-chave em português, transcritos da folha de resumo."""
    for i in range(8, 20):
        texto = doc[i].get_text()
        if "RESUMO" in texto and "Palavras-chave" in texto:
            corpo = texto[texto.index("RESUMO") + len("RESUMO"):texto.index("Palavras-chave")]
            chaves = texto[texto.index("Palavras-chave") + len("Palavras-chave"):].lstrip(": ")
            juntar_linhas = lambda t: norm(re.sub(r"(?<=[A-Za-zÀ-ú])-\s*\n\s*(?=[a-zà-ú])", "-", t))
            return {"pagina_pdf": i + 1, "texto": juntar_linhas(corpo),
                    "palavras_chave": [norm(k).rstrip(".") for k in juntar_linhas(chaves).split(";")]}
    return None


def main():
    doc = pymupdf.open(PDF)
    toc = ler_sumario(doc)
    paginas_epigrafe = {e["pagina_pdf"]: e for e in EPIGRAFES["epigrafes"]}

    secoes = []
    for t in toc:
        secoes.append({**t, "blocos": [], "pagina_inicio": t["pagina"], "pagina_fim": t["pagina"]})
    proxima = 0          # índice da próxima seção a abrir
    atual = None         # seção corrente
    bloco = None         # bloco de texto aberto
    marca_pendente = None
    notas = {}
    ultima_nota = None
    nota_x = -999  # recuo da linha que abre a nota, para achar a continuação na página das obras (18/12/2026)
    titulo_em_curso = None
    epigrafe_pendente = []

    def fechar_bloco():
        nonlocal bloco
        if bloco and bloco["html"].strip() and atual is not None:
            atual["blocos"].append(bloco)
        bloco = None

    def abrir_bloco(tipo):
        nonlocal bloco, marca_pendente
        fechar_bloco()
        bloco = {"tipo": tipo, "html": ""}
        if marca_pendente:
            bloco["html"] = marca_pendente
            marca_pendente = None

    def acrescentar(texto):
        nonlocal marca_pendente
        if marca_pendente:
            bloco["html"] = juntar(bloco["html"], marca_pendente)
            marca_pendente = None
        bloco["html"] = juntar(bloco["html"], texto)

    for pdf_n in range(PRIMEIRA + DESLOCAMENTO, ULTIMA + DESLOCAMENTO + 1):
        impressa = pdf_n - DESLOCAMENTO
        if pdf_n in paginas_epigrafe:
            epigrafe_pendente.append(paginas_epigrafe[pdf_n])
            continue
        pagina = doc[pdf_n - 1]
        linhas = []
        for b in pagina.get_text("dict")["blocks"]:
            for l in b.get("lines", []):
                spans = [s for s in l["spans"] if s["text"] != ""]
                if spans:
                    linhas.append((round(l["bbox"][1], 1), l["bbox"][0], spans))
        # Quadros da tese viram bloco próprio, e as linhas deles saem do fluxo do texto.
        tabelas = pagina.find_tables().tables
        caixas = [t.bbox for t in tabelas]
        if caixas:
            linhas = [(y, x, sp) for y, x, sp in linhas if not any(c[0] - 2 <= x <= c[2] and c[1] - 4 <= y <= c[3] for c in caixas)]
        linhas.sort(key=lambda x: (x[0], x[1]))
        # Linha justificada que o PDF parte em pedaços na mesma altura volta a ser uma linha só.
        unidas = []
        for y, x, sp in linhas:
            if unidas and abs(unidas[-1][0] - y) < 1.5 and x > unidas[-1][1] and abs(sp[0]["size"] - unidas[-1][2][0]["size"]) < 0.3:
                # Pedaço em branco na margem não dá a posição da linha. Vale o recuo do texto (p. 45 e 618, 22/11/2026).
                x0 = unidas[-1][1] if any(s["text"].strip() for s in unidas[-1][2]) else x
                unidas[-1] = (unidas[-1][0], x0, unidas[-1][2] + sp)
            else:
                unidas.append((y, x, sp))
        linhas = unidas
        tabelas_pendentes = [(t.bbox[1], t) for t in tabelas]
        corpo12 = [round(x) for y, x, sp in linhas if y > 60 and any(abs(s["size"] - 12) < 0.3 and s["text"].strip() for s in sp)]
        margem_par = 57 if impressa % 2 == 0 else 85  # a margem espelha nas páginas pares, e a página de quase só notas não tem corpo para medir
        margem = min((x for x in set(corpo12) if corpo12.count(x) > 3), default=margem_par) if corpo12 else margem_par
        marca_pendente = f'<span class="pg-marca" id="p{impressa}">p. {impressa}</span>'
        em_notas = False
        vazio_pendente = False

        for y, x, spans in linhas:
            if y < 60:
                continue
            if tabelas_pendentes and y > tabelas_pendentes[0][0] and atual is not None:
                fechar_bloco()
                atual["blocos"].append({"tipo": "tabela", "html": tabela_html(tabelas_pendentes.pop(0)[1], pagina, marca_pendente)})
                marca_pendente = None
            visiveis = [s for s in spans if s["text"].strip()]
            texto = norm("".join(s["text"] for s in spans))
            primeiro = visiveis[0] if visiveis else spans[0]

            # Nota de rodapé que começa nesta linha.
            if visiveis and primeiro["size"] < 7.2 and primeiro["text"].strip().isdigit():
                em_notas = True
                n = primeiro["text"].strip()
                resto = spans[spans.index(primeiro) + 1:]
                notas[n] = {"n": n, "html": html_spans(resto, 0).lstrip(), "pagina": impressa}
                ultima_nota = n
                nota_x = x
                continue
            # Continuação de nota, nesta página ou vinda da anterior. A linha sem número na posição do número
            # também continua a nota, como o segundo parágrafo da nota 277 (p. 256, 22/11/2026).
            if visiveis and abs(primeiro["size"] - 10.1) < 0.3 and (abs(x - margem) < 4 or (em_notas and ultima_nota and -17 < x - margem < -11)
                                                                  or (em_notas and ultima_nota and 3 < x - nota_x < 11)):
                if ultima_nota:
                    notas[ultima_nota]["html"] = juntar(notas[ultima_nota]["html"], html_spans(spans, 0).lstrip())
                em_notas = True
                continue
            if em_notas:
                continue
            if not visiveis:
                # A linha vazia só fecha o parágrafo se vier texto do corpo depois dela na mesma página.
                # A linha vazia antes das notas de rodapé não fecha nada, e o parágrafo que atravessa
                # a virada de página continua no mesmo bloco, com a marca da página no meio.
                if titulo_em_curso is None:
                    vazio_pendente = True
                continue

            # Título de seção, conferido contra o sumário.
            if proxima < len(secoes):
                alvo = secoes[proxima]
                rotulo = (alvo["n"] + " " + alvo["titulo"]) if alvo["n"] else alvo["titulo"]
                if titulo_em_curso is None and abs(impressa - alvo["pagina"]) <= 1 and chave(rotulo).startswith(chave(texto)[:12]) and chave(texto)[:6] == chave(rotulo)[:6]:
                    fechar_bloco()
                    atual = alvo
                    atual["pagina_inicio"] = impressa
                    proxima += 1
                    titulo_em_curso = chave(texto)
                    atual["titulo_html"] = html_spans(spans, 8.5).strip()
                    if epigrafe_pendente:
                        atual["epigrafes"] = epigrafe_pendente
                        epigrafe_pendente = []
                    if marca_pendente:
                        atual["blocos"].append({"tipo": "marca", "html": marca_pendente})
                        marca_pendente = None
                    else:
                        # A seção começa no meio da página. Repete a marca para que a página tenha âncora aqui também.
                        atual["blocos"].append({"tipo": "marca", "html": f'<span class="pg-marca" id="p{impressa}" title="Esta seção começa no meio da página {impressa}">p. {impressa}</span>'})
                    if len(titulo_em_curso) >= len(chave(rotulo)) - 2:
                        titulo_em_curso = None
                    continue
                if titulo_em_curso is not None:
                    titulo_em_curso += chave(texto)
                    atual["titulo_html"] = juntar(atual["titulo_html"], html_spans(spans, 8.5).strip())
                    if len(titulo_em_curso) >= len(chave(rotulo if proxima == 0 else (secoes[proxima - 1]["n"] + " " + secoes[proxima - 1]["titulo"]))) - 2:
                        titulo_em_curso = None
                    continue
            if atual is None:
                continue
            atual["pagina_fim"] = impressa
            if vazio_pendente:
                fechar_bloco()
                vazio_pendente = False

            h = html_spans(spans, 8.5)
            tamanho = primeiro["size"]
            if abs(tamanho - 10.1) < 0.3 and x >= margem + 40:
                if not bloco or bloco["tipo"] != "citacao":
                    abrir_bloco("citacao")
                acrescentar(h)
            elif abs(x - margem) < 4 and bloco and bloco["tipo"] == "p" and not (
                    atual["slug"] == "referencias" and marca_pendente and re.sub(r"<[^>]+>", "", bloco["html"]).rstrip().endswith(".")
                    and INICIO_ENTRADA.match(h)):
                acrescentar(h)
            else:
                abrir_bloco("p")
                acrescentar(h)
        if not em_notas and marca_pendente and atual is not None:
            # Página sem texto do corpo. A marca fica solta, para que a página tenha âncora.
            fechar_bloco()
            atual["blocos"].append({"tipo": "marca", "html": marca_pendente})
            marca_pendente = None
    fechar_bloco()

    for nota in notas.values():
        nota["html"] = nota["html"].strip()
    # Duas chamadas de nota coladas pelo PDF, como 108109 na monografia, viram duas chamadas. 18/12/2026.
    def separar(m):
        n = m.group(1)
        if n in notas:
            return m.group(0)
        for k in range(1, len(n)):
            if n[:k] in notas and n[k:] in notas:
                return "".join(f'<sup class="nota-ref"><a href="#n{x}" id="r{x}">{x}</a></sup>' for x in (n[:k], n[k:]))
        return m.group(0)
    for s in secoes:
        for b in s["blocos"]:
            b["html"] = re.sub(r'<sup class="nota-ref"><a href="#n(\d+)" id="r\d+">\d+</a></sup>', separar, b["html"])
    # Cada seção recebe as notas que chama.
    for s in secoes:
        chamadas = re.findall(r'id="r(\d+)"', s.get("titulo_html", ""))
        for b in s["blocos"]:
            chamadas += re.findall(r'id="r(\d+)"', b["html"])
        s["notas"] = [notas[n] for n in dict.fromkeys(chamadas) if n in notas]
        s["paginas"] = sorted({int(p) for b in s["blocos"] for p in re.findall(r'id="p(\d+)"', b["html"])})
    faltando = [s["n"] or s["titulo"] for s in secoes if not s["blocos"]]
    dados = {"fonte": PDF.name, "deslocamento": DESLOCAMENTO, "secoes": secoes, "resumo": ler_resumo(doc),
             "epigrafe_abertura": [e for e in EPIGRAFES["epigrafes"] if e["pagina_pdf"] < PRIMEIRA + DESLOCAMENTO]}
    # Parágrafo que começa por pontuação continua o anterior, partido pelo itálico no fim da linha (6.2.4.3.1, p. 610). 12/11/2026.
    for sec in secoes:
        novos = []
        for b in sec["blocos"]:
            if novos and b["tipo"] == "p" and novos[-1]["tipo"] == "p" and re.match(r"^[.,;:]", b["html"]):
                novos[-1]["html"] = re.sub(r"\s+(</em>)?$", r"\1", novos[-1]["html"]) + b["html"]
            else:
                novos.append(b)
        sec["blocos"] = novos
    # Quadro que atravessa a virada de página fica numa tabela só, como o parágrafo, com a marca da página no meio.
    # O PDF repete o cabeçalho na página nova e começa pela linha que continua a última da página anterior,
    # com a primeira célula vazia. Revisão de legibilidade de 02/12/2026, no quadro das p. 599-600.
    for sec in secoes:
        novos = []
        for b in sec["blocos"]:
            if novos and b["tipo"] == "tabela" and novos[-1]["tipo"] == "tabela":
                juntada = juntar_tabelas(novos[-1]["html"], b["html"])
                if juntada:
                    novos[-1]["html"] = juntada
                    continue
            novos.append(b)
        sec["blocos"] = novos
    SAIDA.write_text(json.dumps(dados, ensure_ascii=False), encoding="utf-8")
    total_notas = sum(len(s["notas"]) for s in secoes)
    print(f"{len(secoes)} seções, {total_notas} notas, {len(notas)} notas lidas. Seções vazias {faltando}")


if __name__ == "__main__":
    main()
