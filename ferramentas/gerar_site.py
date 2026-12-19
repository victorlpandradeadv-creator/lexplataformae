"""Gera o site publicável em docs/, servido pelo GitHub Pages.

Uso
    python3 ferramentas/gerar_dados.py   # primeiro, para atualizar dados/atlas.json
    python3 ferramentas/gerar_site.py

Todo o conteúdo vem de dados/atlas.json, que vem das fichas conferidas.
Cada página sai com o texto completo no HTML, legível sem JavaScript, para
pessoas, buscadores e robôs de IA. O script só acrescenta interação.
"""
import html
import json
import re
import shutil
import unicodedata
from pathlib import Path
import os
import sys

import disposicao
import esquemas
import simbolo
import solidos
import gerar_projeto
import gerar_ciencia
import gerar_para_levar
import gerar_demonstracao
import gerar_observatorio
import gerar_colunas
import gerar_obras

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "docs"
BASE = "https://lexplataformae.com.br"
REPO = "https://github.com/victorlpandradeadv-creator/lexplataformae"
VERSAO = "0.30"
# Histórico das versões. Desde 25/11/2026, por ordem do autor, é registro interno do projeto e não vai mais ao site. Serve à data da citação sugerida.
VERSOES = [
    ("0.3", "26/10/2026", "Primeira versão publicada, em construção, com o texto integral dividido em seções citáveis e uma página por conceito."),
    ("0.4", "27/10/2026", "Entram as situações do quadro de enquadramento e as famílias de plataforma."),
    ("0.5", "27/10/2026", "O site passa a se ler em três modos, e o nome do autor fica por último."),
    ("0.6", "27/10/2026", "Entram o caminho da skin e o seletor com três modos de leitura."),
    ("0.7", "27/10/2026", "Entram a paleta, o seletor de modo com Informação, Doutrina e Ciência, o menu por modo e o bloco do texto integral."),
    ("0.8", "03/11/2026", "Os capítulos 5 e 6 chegam completos à Informação e à Doutrina, com as páginas por problema e a auditoria de design."),
    ("0.9", "05/11/2026", "Revisão da disposição das páginas e da voz do site."),
    ("0.10", "09/11/2026", "Adequação dos modos, com a Doutrina em quinze capítulos, os 24 problemas da Informação e a página Como reclamar."),
    ("0.11", "10/11/2026", "Menu unificado, capa narrativa, identidade editorial, o Caminho, a citação sugerida em cada página e este histórico de versões."),
    ("0.12", "10/11/2026", "Entra a versão inglesa do site inteiro, com o texto integral da tese em tradução por máquina e os trechos literais com o original à mão."),
    ("0.13", "12/11/2026", "Revisão de leitor. Saem as notas de bastidor e os rótulos que faziam a tese falar, cada citação aparece uma vez por página, e a marca de página deixa de partir nomes próprios."),
    ("0.14", "13/11/2026", "Revisão de leitor, segunda parte. A Doutrina ganha nomes próprios e capa, os problemas se agrupam em famílias, Situações e Seus direitos passam a ter uma página por situação e os dois capítulos mais longos se leem em duas partes."),
    ("0.15", "15/11/2026", "Primeira grande adição posterior à defesa. A capa abre por uma pergunta e cinco portas pela perda, e entra a página do Objeto Imaterial de Fruição Governada, para quem depende de plataforma sem ser consumidor."),
    ("0.16", "15/11/2026", "Entram os esquemas didáticos dos lotes 2 e 3, quinze peças nos três modos. A capa da Informação passa a abrir só pelas portas, e o financiamento da CAPES aparece na página do autor."),
    ("0.17", "15/11/2026", "As ilustrações ganham versão própria para o tema escuro, e a revisão estética corrige o aviso de trecho já citado, a página de problemas, o título na Ciência e o menu no celular."),
    ("0.18", "21/11/2026", "A capa passa a perguntar O que a plataforma tomou de você?, cada modo ganha capa própria, sete histórias deixam o leitor começar pelo que aconteceu, as gravuras voltam como linha única das ilustrações, com as portas e os direitos ilustrados, e cada página nova ganha imagem própria de compartilhamento."),
    ("0.19", "22/11/2026", "O texto integral passa a conferir palavra por palavra com o PDF da tese, com a frase que faltava na nota 277, os intervalos de páginas e os endereços da web sem espaço partido, as entradas da lista de referências separadas na virada de página e as referências entre parênteses sempre à vista. A tese ganha os metadados do Google Acadêmico e um PDF com autoria declarada."),
    ("0.20", "24/11/2026", "Cada referência da web, na lista da tese e nas fontes dos casos, passa a trazer o link da cópia arquivada no Internet Archive, a mais próxima da data de acesso, e as páginas que ainda não tinham cópia foram arquivadas."),
    ("0.21", "24/11/2026", "Segunda grande adição posterior à defesa. A página Se a plataforma vai embora, quanto tempo ela deve dar? traz a autometria, a régua das escolhas do fornecedor, com a vinculação contratual e a vinculação material do encerramento, e as marcas de acréscimo passam a ser só a data, com a explicação ao passar o mouse."),
    ("0.22", "25/11/2026", "Entra a seção Casos comentados, notícias sobre plataformas lidas pelo direito brasileiro, com o fato confirmado separado da versão que circula. O primeiro caso é o da impressora da HP que recusa cartuchos depois de atualizada."),
    ("0.23", "29/11/2026", "Terceira grande adição posterior à defesa. A página Isso já vale na Justiça? diz que a teoria é tese de doutorado recém-defendida e ainda não aplicada plenamente pelos tribunais, explica os requisitos de incidência e a preferência pela tutela coletiva e mostra o papel do Procon e do Ministério Público. Uma faixa de aviso leva a ela de todas as páginas."),
    ("0.24", "02/12/2026", "Entra a porta Confiei no que a plataforma me mostrou, com dois problemas novos, o perfil enganoso e a criança num serviço só para adultos. O segundo caso comentado trata da conferência de idade num aplicativo de encontros, e a Legislação e a página Como reclamar ganham o Estatuto Digital e os canais de proteção de crianças e adolescentes."),
    ("0.25", "03/12/2026", "Entra a história Siga o selo, sobre o perfil com selo de verificado que não era quem dizia ser, e a porta Confiei no que a plataforma me mostrou ganha a sua gravura."),
    ("0.26", "04/12/2026", "Na Informação, a lista dos problemas passa a se chamar Aconteceu comigo. A lista de referências passa a trazer a dissertação de mestrado do autor, que é a obra que a tese cita, e a versão inglesa traduz o texto das leis da página de Legislação."),
    ("0.27", "04/12/2026", "A lista dos problemas abre por O que aconteceu com você?. A Doutrina ganha Do fato ao pedido, que leva cada problema às situações e aos capítulos, e sete esquemas novos, com três esquemas reaproveitados em outras páginas."),
    ("0.28", "07/12/2026", "Os problemas e as histórias ganham gravura de abertura, e são refeitas a gravura da lei, no Caminho, e a da lei da plataforma, no Vocabulário."),
    ("0.29", "08/12/2026", "Correções da auditoria da versão inglesa, com o nome do OIC em inglês, a política das traduções, os prazos de reclamação e a grafia americana."),
    ("0.30", "08/12/2026", "Correções da auditoria da versão hispânica, com a nota de jurisdição, os títulos dos problemas, o vocabulário e as referências, e, nas três línguas, a distinção entre vício e defeito e as custas do Juizado em Como reclamar."),
]
DATA_VERSAO = VERSOES[-1][1]
PDF_NOME = "andrade-2026-tese-oic-lex-plataformae.pdf"
# Como citar no padrão ABNT (NBR 6023): "Disponível em:" e "Acesso em:". A data de acesso vem em vermelho,
# com a da versão como reserva, e o atlas.js troca pela data do dia de quem lê. 09/12/2026, por ordem do autor.
_MESES_ABNT = ["jan.", "fev.", "mar.", "abr.", "maio", "jun.", "jul.", "ago.", "set.", "out.", "nov.", "dez."]
_d, _m, _a = DATA_VERSAO.split("/")
ACESSO_HTML = (f'Acesso em: <span class="acesso-data" title="Data de acesso. Confira antes de citar.">'
               f'{int(_d)} {_MESES_ABNT[int(_m) - 1]} {_a}</span>.')
# O PDF da tese em português é o do Repositório Institucional da UNESP, e é lá que se baixa. 08/12/2026, por ordem do autor.
# O arquivo do repositório é idêntico ao de tese/ (mesmo MD5), então as páginas (#page=) coincidem.
# Os PDFs das traduções inglesa e espanhola são versões originais do site e continuam servidos aqui.
REPOSITORIO_TESE = "https://hdl.handle.net/11449/325020"
PDF_REPOSITORIO = "https://repositorio.unesp.br/server/api/core/bitstreams/7e8ceb0c-1025-4ba6-8a76-bef944888d36/content"

# Marca de versão do estilo e do script, para que o navegador do leitor busque a versão nova logo depois de cada publicação.
import hashlib as _hashlib
VERSAO_ASSETS = _hashlib.sha1(b"".join((RAIZ / f).read_bytes() for f in (
    "site/extra.css", "site/cores.css", "site/atlas.js", "site/ilustracoes.css", "site/ilustracoes.js", "prototipo/modelo.html") if (RAIZ / f).exists())).hexdigest()[:10]

D = json.loads((RAIZ / "dados" / "atlas.json").read_text(encoding="utf-8"))
_corpus = RAIZ / "dados" / "corpus.json"
C = json.loads(_corpus.read_text(encoding="utf-8")) if _corpus.exists() else {"secoes": []}
SECOES = C["secoes"]
# Erros de digitação do texto da tese, achados na revisão do inglês e corrigidos por ordem do autor de 10/11/2026.
# A correção aparece marcada, com o que a tese registra no title, e o PDF continua sendo a fonte.
DATA_CORRECOES_TEXTO = "10/11/2026"
CORRECOES_TEXTO = [
    ("compreender experiências interativas estruturadas por controle técnico. Em A autora", "Em A autora", "A autora"),
    ("mecanismos tão automatizados quanto de recomposição", "mecanismos tão automatizados quanto de recomposição", "mecanismos de recomposição tão automatizados quanto a alteração"),
    ("Wada (20216)", "20216", "2016"),
    ("Filomeno tratar a vulnerabilidade", "Filomeno tratar", "Filomeno trata"),
    ("não configura ornamento se aproxima", "não configura ornamento se aproxima", "não configura ornamento e se aproxima"),
    ("Cédric Duran em", "Cédric Duran em", "Cédric Durand em"),
    ("A epígrafe abre o a seção", "abre o a seção", "abre a seção", "12/11/2026"),
    # Achado pela conferência das citações diretas contra o banco de notas e referências conferido pelo autor (Warat, 1984, p. 15).
    ("“production social dos sentidos”", "production", "produção", "10/12/2026"),
    # Ano de Warat, 1984 pela lista de referências, confirmado pelo autor em 14/12/2026.
    ("(Warat, 1995, p. 18)", "1995", "1984", "14/12/2026"),
    ("(Warat, 1995, p. 68)", "1995", "1984", "14/12/2026"),
    ("(Warat, 1995, p. 110)", "1995", "1984", "14/12/2026"),
]


def _corrige(v):
    if isinstance(v, str):
        for ctx, errado, certo, *data in CORRECOES_TEXTO:
            if ctx in v:
                marca = (f'<ins class="correcao" title="Correção posterior de {data[0] if data else DATA_CORRECOES_TEXTO}. '
                         f'A tese registra: {errado}">{certo}</ins>').replace(": ", " ")
                v = v.replace(ctx, ctx.replace(errado, marca, 1))
        return v
    if isinstance(v, list):
        return [_corrige(x) for x in v]
    if isinstance(v, dict):
        return {k: _corrige(x) for k, x in v.items()}
    return v


# A marca de página que o PDF põe no meio de um nome próprio recua para antes do nome. Revisão de leitor de 12/11/2026.
# Vale quando a palavra seguinte começa em maiúscula (ou é Jr.) e as anteriores formam um nome, até quatro palavras.
_MARCA_PG = re.compile(r'\s*(<span class="pg-marca"[^>]*>[^<]*</span>)\s*(?=(?:<[^>/][^>]*>)*(?:[A-ZÀ-Ý]|Jr\b))')
_PALAVRA_NOME = r'(?:[A-ZÀ-Ý][\wÀ-ÿ.\-]*|of|the|de|da|do|dos|das|van|von|del)'
_CAUDA_NOME = re.compile(r'(?:(?:<[^>/][^>]*>)*' + _PALAVRA_NOME + r'\s*(?:</[^>]+>)*\s+){1,4}$')


def marca_fora_do_nome(h):
    if not isinstance(h, str) or "pg-marca" not in h:
        return h
    saida, pos = [], 0
    for m in _MARCA_PG.finditer(h):
        antes = h[pos:m.start()] + " "
        c = _CAUDA_NOME.search(antes)
        inicio = None
        if c:
            # A corrida começa na primeira palavra em maiúscula, e conectivos soltos no começo ficam fora.
            for w in re.finditer(r'(?:<[^>]+>)*(' + _PALAVRA_NOME + r')', c.group(0)):
                if w.group(1)[0].isupper():
                    inicio = c.start() + w.start()
                    break
        if inicio is not None:
            corte = pos + inicio
            saida.append(h[pos:corte] + m.group(1) + " " + h[corte:m.start()].rstrip() + " ")
        else:
            saida.append(h[pos:m.end()])
        pos = m.end()
    saida.append(h[pos:])
    return "".join(saida)


def _marcas(v):
    if isinstance(v, list):
        return [_marcas(x) for x in v]
    if isinstance(v, dict):
        return {k: _marcas(x) for k, x in v.items()}
    return marca_fora_do_nome(v)


SECOES = _marcas(_corrige(SECOES))
POR_NUMERO = {s["n"]: s for s in SECOES if s["n"]}
POR_SLUG = {s["slug"]: s for s in SECOES}
PAG2SLUG = {}
for _s in SECOES:
    for _p in _s.get("paginas", []):
        PAG2SLUG.setdefault(_p, _s["slug"])
POR_ID = {c["id"]: c for c in D["conceitos"]}
EIXO = next(c for c in D["conceitos"] if c.get("eixo"))

# Os títulos de capítulo vêm do PDF em caixa alta, que é a convenção de impressão da tese. Na tela, a caixa alta grita no meio
# da trilha, dos links e da prosa, e o site mostra o mesmo título em caixa normal. Revisão de rótulos de 05/11/2026.
CAIXA_NORMAL = {
    "INTRODUÇÃO": "Introdução",
    "DO DESENHO METODOLÓGICO E DO PROTOCOLO DE OBSERVAÇÃO": "Do desenho metodológico e do protocolo de observação",
    "TECNOLOGIA, PLATAFORMAS E A ORDEM ECONÔMICA TECNO-MIDIÁTICA DO CONSUMO DIGITAL": "Tecnologia, plataformas e a ordem econômica tecno-midiática do consumo digital",
    "SEMIÓTICA E GOVERNANÇA DE FRUIÇÃO NO CONSUMO IMATERIAL CONTÍNUO": "Semiótica e governança de fruição no consumo imaterial contínuo",
    "DO REGIME JURÍDICO DO OBJETO IMATERIAL DE CONSUMO (OIC) SOB A LEX PLATAFORMAE": "Do regime jurídico do Objeto Imaterial de Consumo (OIC) sob a Lex Plataformae",
    "DA TUTELA DA VULNERABILIDADE SEMIÓTICA DO CONSUMIDOR À LUZ DA ORDEM CONSTITUCIONAL E ECONÔMICA DO BRASIL":
        "Da tutela da vulnerabilidade semiótica do consumidor à luz da ordem constitucional e econômica do Brasil",
    "DA TIPOLOGIA DOS MODELOS DE INCIDÊNCIA DO OBJETO IMATERIAL DE CONSUMO EM DIFERENTES CATEGORIAS FUNCIONAIS DE PLATAFORMA":
        "Da tipologia dos modelos de incidência do Objeto Imaterial de Consumo em diferentes categorias funcionais de plataforma",
    "CONCLUSÃO": "Conclusão",
    "REFERÊNCIAS": "Referências",
}
for _s in SECOES:
    if _s["titulo"] in CAIXA_NORMAL:
        _s["titulo"] = CAIXA_NORMAL[_s["titulo"]]
        _s["titulo_html"] = html.escape(f'{_s["n"]} {_s["titulo"]}'.strip())

TITULO_TESE = ("Do regime jurídico do Objeto Imaterial de Consumo (OIC) sob a Lex Plataformae: "
               "a tutela da vulnerabilidade semiótica do consumidor à luz da ordem constitucional e econômica do Brasil")


# A referência da tese como ela própria a registra nas folhas de resumo (p. 10 a 12 do PDF). No texto integral,
# o rodapé da Ciência cita a tese, e não a página do site. 22/11/2026.
REFERENCIA_TESE = ("ANDRADE, Victor Luiz Pereira de. <b>Do regime jurídico do Objeto Imaterial de Consumo (OIC) sob a Lex Plataformae</b>: "
                   "a tutela da vulnerabilidade semiótica do consumidor à luz da ordem constitucional e econômica do Brasil. 2026. 829p. "
                   "Tese (Doutorado em Direito) - Universidade Estadual Paulista “Júlio de Mesquita Filho”, Faculdade de Ciências Humanas e Sociais, Franca, 2026.")


def esc(t):
    return html.escape(str(t), quote=True)


def _plano(h):
    h = re.sub(r'<sup class="nota-ref">.*?</sup>', "", h)
    h = re.sub(r'<span class="pg-marca"[^>]*>.*?</span>', " ", h)
    t = html.unescape(re.sub(r"<[^>]+>", "", h)).replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", t)


TEXTO_SECAO = {s["slug"]: _plano(" ".join(b["html"] for b in s["blocos"])) for s in SECOES}
NOTAS_SECAO = {s["slug"]: [(n["n"], n["pagina"], _plano(n["html"])) for n in s["notas"]] for s in SECOES}
SECOES_DA_PAGINA = {}
for _s in SECOES:
    for _p in _s.get("paginas", []):
        SECOES_DA_PAGINA.setdefault(_p, []).append(_s["slug"])


def destino_pagina(ref, prefixo, texto=None):
    """Endereço do trecho da tese a que a referência aponta.

    Quando a referência acompanha uma citação, procura a seção que contém o
    trecho, porque uma mesma página pode abrigar o fim de uma seção e o
    começo de outra.
    """
    if ref == "Resumo":
        return f"{prefixo}tese/#resumo"
    m = re.match(r"p\. (\d+)", ref)
    if not m or int(m.group(1)) not in PAG2SLUG:
        return None
    n = int(m.group(1))
    slug = PAG2SLUG[n]
    if texto:
        pedaco = re.sub(r"\s+", " ", max(texto.split("[...]"), key=len).strip(" .,").replace("“", '"').replace("”", '"'))[:60]
        for candidato in SECOES_DA_PAGINA.get(n, []):
            if pedaco and pedaco in TEXTO_SECAO[candidato]:
                return f"{prefixo}tese/{candidato}/#p{n}"
        # O trecho pode estar numa nota de rodapé da página.
        for slug_nota, notas in NOTAS_SECAO.items():
            for num, pagina_nota, texto_nota in notas:
                if pagina_nota == n and pedaco and pedaco in texto_nota:
                    return f"{prefixo}tese/{slug_nota}/#n{num}"
    return f"{prefixo}tese/{slug}/#p{n}"


def pg(ref, prefixo=None, texto=None):
    alvo = destino_pagina(ref, prefixo, texto) if prefixo is not None else None
    if alvo:
        return f'<a class="pg" href="{alvo}" data-arq="âncora · leva ao trecho exato da tese">{esc(ref)}</a>'
    return f'<span class="pg" data-arq="âncora · página da tese">{esc(ref)}</span>'


def com_ancoras(texto, prefixo=None):
    # O espaço antes da referência vai junto com ela, para que nada sobre antes do ponto quando a página fica oculta.
    return re.sub(r"\s*\((p\. [\d\-]+|Resumo)\)", lambda m: pg(m.group(1), prefixo), esc(texto))


def secao_de_lugar(lugar):
    """Encontra a seção da tese citada num item de 'Onde vive'."""
    m = re.match(r"(\d+(?:\.\d+)*)", lugar)
    if m and m.group(1) in POR_NUMERO:
        return POR_NUMERO[m.group(1)]
    if lugar.startswith("Introdução"):
        return POR_NUMERO.get("1")
    if lugar.startswith("Conclusão"):
        return POR_NUMERO.get("8")
    return None


def campo(c, rotulo):
    return next((f for f in c["campos"] if f["rotulo"] == rotulo), None)


def primeira_frase(texto):
    m = re.match(r"^(.*?[^p]\.)(?:\s|$)", texto or "")
    return m.group(1) if m else (texto or "")


def em_ordem(lista):
    return sorted(lista, key=lambda c: c["nome"].casefold())


def canonica(c):
    f = campo(c, "Definição canônica proposta")
    return f["citacoes"][0] if f and f["citacoes"] else None


def resumo(texto, limite=158):
    texto = re.sub(r"\s+", " ", texto).strip()
    if len(texto) <= limite:
        return texto
    corte = texto[:limite].rsplit(" ", 1)[0].rstrip(",;:")
    return corte + "…"


# Nome em português dos conceitos, para as telas Informação e Doutrina. A tese usa o nome em latim, que segue em Ciência
# e no nome do site. Decisão do autor de 27/10/2026, acréscimo posterior à tese.
NOME_COMUM = {"lex-plataformae": "lei da plataforma"}
DATA_NOME_COMUM = "27/10/2026"


def nome_comum(c, maiuscula=True):
    comum = NOME_COMUM.get(c["id"])
    if not comum:
        return c["nome"]
    return comum[0].upper() + comum[1:] if maiuscula else comum


def nome_html(c, maiuscula=True):
    """O nome do conceito como o leitor vê em cada modo. Só muda onde há nome em português."""
    if c["id"] not in NOME_COMUM:
        return esc(c["nome"])
    return (f'<span class="em-modo modo-0 modo-1">{esc(nome_comum(c, maiuscula))}</span>'
            f'<span class="em-modo modo-2">{esc(c["nome"])}</span>')


CAMPOS_SO_CIENCIA = {"Situação", "Lastro na tese"}  # inteiros na Ciência, com as citações
# O rótulo de cada campo da ficha como o técnico lê. Na Ciência fica o nome de trabalho, que diz como o site escolheu o trecho.
ROTULO_FICHA = {"Definição canônica proposta": "Definição", "Formulações concorrentes": "Outras formulações",
                "Formulação para o nível introdutório": "Em uma frase", "Formulação curta": "Em uma frase"}
PADRAO_META = re.compile(r"\btese\b|\b\d+\.\d+(?:\.\d+)*\b|decisão do autor", re.I)


def nome_titulo(c):
    """O nome para o título da aba e para os buscadores."""
    return f'{nome_comum(c)} ({c["nome"]})' if c["id"] in NOME_COMUM else c["nome"]


def url_conceito(cid):
    return f"{BASE}/conceitos/{cid}/"


def conceitos_do_atlas():
    return [c for c in D["conceitos"] if c["tipo"] == "conceito"]


LEGENDA = {
    "mista": ("Para ver o que é cada trecho e de onde ele vem, passe o mouse sobre ele, toque nele ou chegue até ele pelo teclado. "
              "As caixas com números de página levam ao trecho exato do texto integral."),
    "interna": "Para ver o que é cada trecho e de onde ele vem, passe o mouse sobre ele, toque nele ou chegue até ele pelo teclado.",
}

# A chave se chama Modo e tem três posições, com os nomes indicados pelo autor em 27/10/2026.
# Informação fala com o leigo que consome e quer saber seus direitos. Doutrina fala com o técnico que vai advogar.
# Ciência fala com o expert que quer testar a teoria e saber de onde saiu cada coisa, e só ela mostra a estrutura inteira.
DEGRAUS = ("Informação", "Doutrina", "Ciência")
# O nível mínimo de cada tipo de página. Escolher um modo abaixo dele leva à página de superfície indicada.
NIVEL_MINIMO = {"mista": 0, "externa": 0, "interna": 1, "ciencia": 2}


def selo_autor(prefixo, caminho):
    """O símbolo do autor no canto esquerdo da faixa do Modo, em todas as páginas, levando à página Sobre.
    O nome não aparece no selo nem no rótulo, porque o nome do autor fica por último, na página Sobre.
    Na própria página Sobre o selo fica sem link. Acréscimo de 03/12/2026, por ordem do autor."""
    if caminho == "autor/":
        return f'<span class="selo-autor">{simbolo.svg(24)}</span>'
    return f'<a class="selo-autor" href="{prefixo}autor/" aria-label="Sobre o autor" title="Sobre o autor">{simbolo.svg(24)}</a>'


def chave_mestra(nivel, prefixo="", caminho=""):
    radios = "".join(
        f'<input type="radio" name="nivel" id="nivel-{i}" value="{i}"{" checked" if i == nivel else ""}>'
        f'<label for="nivel-{i}">{nome}</label>'
        for i, nome in enumerate(DEGRAUS))
    # O seletor continua sendo o grupo de opções. O selo do autor fica ao lado dele, dentro da mesma faixa, e recolhe com ela.
    return (f'<div class="chave-mestra">{selo_autor(prefixo, caminho)}'
            f'<div class="seletor-modo" role="radiogroup" aria-labelledby="chave-nome">'
            f'<span class="chave-nome" id="chave-nome">Modo</span><span class="degraus">{radios}</span></div></div>')


# O menu de cada modo. Rascunho de 27/10/2026, a pedido do autor, que critica depois.
# Cada item tem o endereço e os modos em que aparece. Em Ciência os itens dos outros modos aparecem numa segunda linha.
# Desde 04/12/2026, por ordem do autor, a Informação chama a lista dos problemas de Aconteceu comigo. A Doutrina e a segunda
# linha da Ciência continuam com Problemas, porque o leitor delas não é quem viveu o problema.
MENU = [
    ("Aconteceu comigo", "problemas/", (0,)), ("Do fato ao pedido", "do-fato-ao-pedido/", (1,)),
    ("Direitos", "direitos/", (0,)), ("Situações", "roteiro/", (1,)),
    ("Caminho", "caminho/", (0,)), ("Doutrina", "doutrina/", (1,)),
    ("Vocabulário", "conceitos/", (0, 1)), ("Plataformas", "plataformas/", (0, 1)), ("Legislação", "legislacao/", (1,)),
    ("Casos", "casos/", (0, 1)),
    ("Método", "metodo/", (2,)), ("Fundamentos", "fundamentos/", (2,)), ("Dogmática", "dogmatica/", (2,)),
    ("Objeto e instrumentos", "objeto-e-instrumentos/", (2,)), ("Autores", "autores/", (2,)), ("Referências", "referencias/", (2,)), ("Obras", "obras/", (2,)),
]
# Menu unificado, decisão do autor de 10/11/2026. Desde 13/11/2026, por decisão do autor, a Doutrina tem nomes próprios, Situações e Doutrina.
MENU_SEGUNDA = [("Do fato ao pedido", "do-fato-ao-pedido/"), ("Situações", "roteiro/"), ("Doutrina", "doutrina/"), ("Vocabulário", "conceitos/"),
                ("Plataformas", "plataformas/"), ("Legislação", "legislacao/"), ("Casos", "casos/")]


LICENCA_URL = "https://creativecommons.org/licenses/by/4.0/"
EMAIL_PROJETO = "contato@lexplataformae.com.br"
# Endereço do serviço do mural (servicos/mural/), no Cloudflare Workers. Vazio enquanto o serviço não está no ar,
# e então os formulários dão lugar ao e-mail do projeto. Etapa 2 do plano de 09/12/2026.
INDEXNOW_CHAVE = "420d6179950fba0294b61e6599a4155c"
MURAL_API = os.environ.get("MURAL_API", "https://lexplataformae-mural.lexplataformae.workers.dev").rstrip("/")


def gerar_busca():
    """Busca do site inteiro, pelo Pagefind, que roda depois da geração das três línguas e grava o índice em docs/pagefind/.
    O índice se divide pela língua de cada página, e a busca da página em uso só procura na língua dela. Etapa 1 do plano de 09/12/2026."""
    prefixo = "../"
    corpo = ('<article class="folha busca-pagina">'
             '<header class="folha-cabeca ext-cabeca"><h1>Buscar no site</h1></header>'
             '<section class="ext abertura-problema"><p>Procure uma palavra, um problema, um conceito ou um artigo de lei em todas as páginas do site, inclusive no texto integral.</p></section>'
             '<div id="busca" class="busca-caixa"></div>'
             '<noscript><p>A busca precisa de JavaScript. Sem ele, o menu e a lista de problemas levam a todas as páginas.</p></noscript>'
             '</article>')
    extra = ('<meta name="robots" content="noindex">\n'
             '<script src="/pagefind/pagefind-ui.js"></script>\n'
             # O estilo do Pagefind entra pelo script, para não ser a primeira folha de estilo, que os geradores das traduções usam de referência.
             '<script>(function(){var l=document.createElement("link");l.rel="stylesheet";l.href="/pagefind/pagefind-ui.css";document.head.appendChild(l)})();'
             'window.addEventListener("DOMContentLoaded",function(){if(window.PagefindUI){new PagefindUI({element:"#busca",showSubResults:true,showImages:false,resetStyles:false});}});</script>\n')
    destino = SAIDA / "busca"
    destino.mkdir(parents=True, exist_ok=True)
    (destino / "index.html").write_text(
        pagina("Buscar no site · Lex Plataformae", "Busca em todas as páginas do site.", corpo, prefixo, "busca/", camada="externa", meta_extra=extra),
        encoding="utf-8")


def gerar_feed_casos():
    """Feed RSS dos casos comentados, para quem quer acompanhar o site. Etapa 1 do plano de 09/12/2026."""
    if not CASOS_CAPA:
        return
    from email.utils import format_datetime
    from datetime import datetime, timezone, timedelta
    def data_rss(iso):
        return format_datetime(datetime.fromisoformat(iso).replace(hour=12, tzinfo=timezone(timedelta(hours=-3))))
    itens = sorted(CASOS, key=lambda c: c["meta"]["data"], reverse=True)
    corpo = "".join(
        f'<item><title>{esc(c["titulo"])}</title><link>{BASE}/casos/{c["meta"]["slug"]}/</link>'
        f'<guid isPermaLink="true">{BASE}/casos/{c["meta"]["slug"]}/</guid><pubDate>{data_rss(c["meta"]["data"])}</pubDate>'
        f'<description>{esc(c["meta"].get("resumo") or c["abertura"][0])}</description></item>\n'
        for c in itens)
    (SAIDA / "casos" / "feed.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel>\n'
        f'<title>Lex Plataformae · {esc(CASOS_CAPA["titulo"])}</title><link>{BASE}/casos/</link>\n'
        '<description>Notícias sobre plataformas lidas pelo direito do consumidor brasileiro.</description><language>pt-BR</language>\n'
        + corpo + '</channel></rss>\n', encoding="utf-8")


def menu_html(prefixo, atual=""):
    def existe(caminho):
        return caminho.startswith("#") or caminho in PAGINAS_PRONTAS
    def corrente(caminho):
        if atual == caminho:
            return ' aria-current="page"'
        return ' aria-current="location"' if atual.startswith(caminho) else ''
    itens = "".join(f'<li class="em-modo {" ".join(f"modo-{m}" for m in modos)}"><a href="{prefixo}{caminho}"{corrente(caminho)}>{esc(rotulo)}</a></li>'
                    for rotulo, caminho, modos in MENU if existe(caminho))
    segunda = "".join(f'<li><a href="{prefixo}{caminho}"{corrente(caminho)}>{esc(rotulo)}</a></li>' for rotulo, caminho in MENU_SEGUNDA if existe(caminho))
    return (f'<nav class="menu-modo" aria-label="Seções"><ul>{itens}</ul>'
            f'<ul class="em-modo modo-2 menu-segunda" aria-label="Os outros modos">{segunda}</ul></nav>')


# Páginas que o gerador escreve. O menu só mostra endereço que existe.
PAGINAS_PRONTAS = {"caminho/", "direitos/", "plataformas/", "roteiro/", "roteiro/diretrizes/", "metodo/", "fundamentos/", "dogmatica/", "legislacao/",
                   "autores/", "referencias/", "objeto-e-instrumentos/", "problemas/", "como-reclamar/", "doutrina/", "conceitos/", "casos/",
                   "do-fato-ao-pedido/"}


_BQ = re.compile(r'<blockquote class="citacao(?: nao-e)?"><p>(.*?)(?=<a class="pg"|<span class="pg"|</p>)', re.S)


def _chave_bq(t):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", t))).strip().lower()


def sem_citacao_repetida(corpo):
    """A mesma citação não aparece duas vezes na mesma tela. Na Doutrina, a repetida fica só na Ciência.

    Numa página de conceito, a ficha guarda o texto literal, e o trecho que se repete debaixo de um bloco simples sai da Doutrina.
    Nas demais páginas, a segunda ocorrência sai da Doutrina. Em Ciência tudo aparece, para o rastreio de cada bloco.
    """
    corte = corpo.find('<div class="interno arquitetura"')
    depois = {_chave_bq(m.group(1)) for m in _BQ.finditer(corpo, corte)} if corte >= 0 else set()
    vistos = set()
    # O texto literal corrido da tela, para que o fragmento que ele já traz por inteiro não apareça duas vezes.
    corrido = _chave_bq(" ".join(re.findall(r'<div class="texto">(.*?)</div>', corpo, re.S)))
    corrido = re.sub(r"[“”]", '"', corrido)

    def no_corrido(chave):
        partes = [x.strip(" .,") for x in re.sub(r"[“”]", '"', chave).split("[...]")]
        maior = max(partes, key=len)
        return len(maior) > 40 and maior in corrido

    def troca(m):
        chave = _chave_bq(m.group(1))
        na_ficha = corte >= 0 and m.start() < corte and any(chave in d for d in depois)
        # A citação que já apareceu inteira dentro de outra maior, na mesma tela, também conta como repetida.
        contida = len(chave) > 40 and any(chave in v for v in vistos if len(v) > len(chave))
        repetida = na_ficha or chave in vistos or contida or no_corrido(chave)
        if not na_ficha:
            vistos.add(chave)
        if not repetida or len(chave) <= 40:
            return m.group(0)
        return re.sub(r'<blockquote class="(citacao(?: nao-e)?)">', r'<blockquote class="\1 ciencia">', m.group(0), count=1)
    return _BQ.sub(troca, corpo)


_BQ_INTEIRO = re.compile(r'<blockquote class="(citacao(?: nao-e)?)((?: [a-z0-9-]+)*)"><p>(.*?)</p></blockquote>', re.S)


def _modos_por_posicao(corpo):
    """Em que modos cada abertura de blockquote fica à vista, pela soma das classes dos ancestrais.
    em-modo modo-N limita aos modos citados, ciencia a {2} e interno a {1, 2}. Correção de 15/11/2026."""
    pilha, saida = [], {}
    vazios = {"br", "img", "input", "meta", "link", "hr", "source", "wbr"}
    for m in re.finditer(r"<(/?)([a-zA-Z0-9]+)([^>]*)>", corpo):
        fecha, tag, attrs = m.group(1), m.group(2).lower(), m.group(3)
        if fecha:
            while pilha and pilha[-1][0] != tag:
                pilha.pop()
            if pilha:
                pilha.pop()
            continue
        cl = re.search(r'class="([^"]*)"', attrs)
        classes = set(cl.group(1).split()) if cl else set()
        modos = {0, 1, 2}
        if "em-modo" in classes:
            modos &= {int(c[5:]) for c in classes if re.fullmatch(r"modo-\d", c)}
        if "ciencia" in classes:
            modos &= {2}
        if "interno" in classes:
            modos &= {1, 2}
        atual = (pilha[-1][1] if pilha else {0, 1, 2}) & modos
        if tag == "blockquote":
            saida[m.start()] = atual
        if tag not in vazios and not attrs.rstrip().endswith("/"):
            pilha.append((tag, atual))
    return saida


def citacao_uma_vez(corpo):
    """Cada citação aparece uma vez por página, em qualquer modo. Revisão de leitor de 12/11/2026.

    A ocorrência seguinte fica só com a página, que leva à primeira. Só se troca quando a primeira está à vista em todo modo
    em que a seguinte aparece, para que o link nunca leve a um trecho escondido. Desde 15/11/2026 o modo vem dos ancestrais,
    e não só da própria citação.
    """
    vistos = []  # (chave, id, modos em que está à vista)
    contador = [0]
    modos_de = _modos_por_posicao(corpo)

    def troca(m):
        classe, extra, miolo = m.group(1), m.group(2), m.group(3)
        texto = miolo.split('<a class="pg"')[0].split('<span class="pg"')[0]
        chave = _chave_bq(texto).rstrip(" .")
        modos = modos_de.get(m.start(), {0, 1, 2})
        if " ciencia" in f"{extra} ":
            modos = modos & {2}
        if len(chave) > 40:
            for k, ident, onde in vistos:
                if (chave == k or chave in k) and modos <= onde:
                    pgs = "".join(re.findall(r'<a class="pg".*?</a>|<span class="pg".*?</span>', miolo, re.S))
                    return ""  # Por ordem do autor de 19/12/2026, a repetição some inteira, sem aviso de já citado.
        contador[0] += 1
        ident = f"cit-{contador[0]}"
        vistos.append((chave, ident, modos))
        return f'<blockquote class="{classe}{extra}" id="{ident}"><p>{miolo}</p></blockquote>'
    return _BQ_INTEIRO.sub(troca, corpo)


# Rótulos de dado que se repetem item a item numa lista. O primeiro fica à vista e funciona como cabeçalho. Os demais ficam
# só para leitor de tela. Revisão de rótulos de 05/11/2026.
ROTULOS_DE_DADO = ("No site", "Cita", "Nos conceitos", "Nos parâmetros", "Bens protegidos", "Dispositivos", "Onde aparece no texto integral", "Conceitos que o trecho nomeia")


def rotulos_uma_vez(corpo):
    """Cada anúncio de voz e cada etiqueta da arquitetura aparece uma vez por página.

    De onde vem anuncia a primeira troca de voz da página, e a letra serifada com o filete carrega as seguintes. Quando a
    primeira expansão só aparece na Ciência, a primeira da Doutrina ganha o seu próprio rótulo. Em texto literal vale do mesmo
    jeito. Os rótulos repetidos não somem para o leitor de tela. Na Ciência, cada etiqueta igual aparece só na primeira peça,
    e as demais guardam o contorno tracejado.
    """
    oculto = 'class="rotulo-fonte so-leitor"'
    for rotulo in (ROTULO_FONTE, ROTULO_LITERAL):
        vistos = {"interno": False, "ciencia": False}
        pedacos = corpo.split(rotulo)
        saida = pedacos[0]
        for antes, depois in zip(pedacos[:-1], pedacos[1:]):
            abertura = re.findall(r'<(?:div|section|header|article)\b[^>]*class="([^"]*)"', saida[-600:])
            modo = "ciencia" if abertura and re.search(r"\bciencia\b|modo-2", abertura[-1]) else "interno"
            # A expansão cujos trechos todos ficaram só na Ciência some fora dela, e o rótulo dela não conta para a Doutrina.
            trecho = depois[:depois.find("</div>")] if "</div>" in depois else depois[:2000]
            classes = re.findall(r'<blockquote class="([^"]*)"', trecho)
            if classes and all(re.search(r"\bciencia\b", c) for c in classes):
                modo = "ciencia"
            if vistos["interno"] or (modo == "ciencia" and vistos["ciencia"]):
                saida += rotulo.replace('class="rotulo-fonte"', oculto)
            else:
                saida += rotulo
                vistos[modo] = True
            saida += depois
        corpo = saida
    for rotulo in ROTULOS_DE_DADO:
        marca = f'<span class="sobrelinha">{rotulo}</span>'
        primeiro = corpo.find(marca)
        if primeiro >= 0:
            corpo = corpo[:primeiro + len(marca)] + corpo[primeiro + len(marca):].replace(marca, f'<span class="sobrelinha so-leitor">{rotulo}</span>')
        marca_p = f'<p class="sobrelinha">{rotulo}</p>'
        primeiro = corpo.find(marca_p)
        if primeiro >= 0:
            corpo = corpo[:primeiro + len(marca_p)] + corpo[primeiro + len(marca_p):].replace(marca_p, f'<p class="sobrelinha so-leitor">{rotulo}</p>')
    vistas = set()

    def arq(m):
        valor = m.group(1)
        if valor.startswith("âncora") or valor not in vistas:
            vistas.add(valor)
            return m.group(0)
        return f'data-arq-mesmo="{valor}"'
    return re.sub(r'data-arq="([^"]*)"', arq, corpo)


def metas_highwire(resumo):
    """Metadados que o Google Acadêmico lê na página da tese (Highwire Press). 22/11/2026.

    Só a página de entrada do texto integral os traz, para que o buscador veja uma obra só, e não 117."""
    pares = [("citation_title", TITULO_TESE), ("citation_author", "Andrade, Victor Luiz Pereira de"),
             ("citation_publication_date", "2026"), ("citation_dissertation_institution", "Universidade Estadual Paulista (UNESP)"),
             ("citation_language", "pt"), ("citation_pdf_url", f"{BASE}/tese/{PDF_NOME}"),
             ("citation_abstract_html_url", f"{BASE}/tese/"), ("citation_fulltext_html_url", f"{BASE}/tese/1/")]
    if resumo:
        pares.append(("citation_keywords", "; ".join(resumo["palavras_chave"])))
    return "".join(f'<meta name="{n}" content="{esc(v)}">\n' for n, v in pares)


def publicar_pdf_tese(destino):
    """O PDF servido é o da tese, com o texto e as páginas intactos, os metadados de autoria preenchidos
    e a compressão sem perda refeita, para ficar abaixo do limite de 5 MB do Google Acadêmico. 22/11/2026.
    O original em tese/ continua sendo a fonte de verdade e não muda."""
    import pymupdf
    doc = pymupdf.open(RAIZ / "tese" / PDF_NOME)
    doc.set_metadata({**doc.metadata, "title": TITULO_TESE, "author": "Victor Luiz Pereira de Andrade",
                      "subject": "Tese de doutorado em Direito. Universidade Estadual Paulista (UNESP), Faculdade de Ciências Humanas e Sociais, Franca, 2026.",
                      "keywords": "objeto imaterial de consumo; feixe de fruição governada; vulnerabilidade semiótica; Lex Plataformae; direito do consumidor"})
    doc.save(destino, garbage=4, deflate=True, deflate_images=False, deflate_fonts=True, clean=True)


def texto_autoral(caminho):
    """As páginas que se leem como texto assinado e recebem o sinal de fim. Os capítulos da Doutrina, cada caso comentado
    e as páginas das ampliações. O capítulo em duas partes só leva o sinal no fim da segunda. As partes do Caminho já
    fecham com a fermata e ficam como estão."""
    m = re.fullmatch(r"doutrina/([\w-]+)/(2/)?", caminho)
    if m:
        return bool(m.group(2)) or m.group(1) not in CURSO_EM_DUAS
    return bool(re.fullmatch(r"casos/[\w-]+/", caminho)) or caminho in ("alem-do-consumo/", "saida-responsavel/")


def com_sinal_de_fim(corpo, caminho, prefixo):
    """O símbolo do autor fecha o texto, como o sinal de fim das revistas, e leva à página Sobre. Acréscimo de 03/12/2026,
    por ordem do autor. Fica antes das saídas, ou no fim do artigo quando a página não tem saídas."""
    if not texto_autoral(caminho):
        return corpo
    sinal = (f'<div class="sinal-fim"><a href="{prefixo}autor/" aria-label="Sobre o autor" title="Sobre o autor">'
             f'{simbolo.svg(26)}</a></div>')
    i = corpo.find('<nav class="ext saidas"')
    if i < 0:
        i = corpo.rfind("</article>")
    return corpo[:i] + sinal + corpo[i:] if i >= 0 else corpo + sinal


def pagina(titulo, descricao, corpo, prefixo, caminho, jsonld=None, camada="interna", superficie=None, imagem=None, lei=True, irmas=None, meta_extra=""):
    """Monta a página.

    camada 'mista' abre em Informação e ganha conteúdo em Doutrina e estrutura em Ciência.
    camada 'interna' é página do técnico, que abre no mínimo em Doutrina. Escolher Informação leva à superfície.
    camada 'ciencia' é página do expert, que só existe em Ciência. Escolher outro modo leva à superfície.
    camada 'externa' não tem arquitetura própria a mostrar.
    """
    # O sinal de fim dos textos autorais, de 03/12/2026. Entra logo depois do texto, antes do Leia também e das saídas.
    corpo = com_sinal_de_fim(corpo, caminho, prefixo)
    # Ampliações ligadas, de 24/11/2026. Entram antes das saídas da página, ou no fim do artigo.
    _amp = ampliacoes_da_pagina(caminho, prefixo)
    if _amp:
        if '<nav class="ext saidas"' in corpo:
            corpo = corpo.replace('<nav class="ext saidas"', _amp + '<nav class="ext saidas"', 1)
        elif "</article>" in corpo:
            _i = corpo.rfind("</article>")
            corpo = corpo[:_i] + _amp + corpo[_i:]
        else:
            corpo = corpo + _amp
    # 17/11/2026, por decisão do autor. Saíram as vinhetas dos direitos e os SVG dos problemas e das páginas avulsas.
    # Essas páginas ficam sem ilustração até as gravuras novas do roteiro de 17/11/2026.
    ident_il = ILUSTRACAO_PAGINA.get(caminho)
    if ident_il and "</header>" in corpo:
        corpo = corpo.replace("</header>", "</header>" + figura(ident_il, prefixo), 1)
    # Lote 2 do roteiro de 17/11/2026. Cada direito abre com a sua gravura, na largura da coluna de texto.
    m_dir = re.fullmatch(r"direitos/([a-k])/", caminho)
    if m_dir and "</header>" in corpo and "figura-direito" not in corpo:
        corpo = corpo.replace("</header>", "</header>" + figura(f"direito-{m_dir.group(1)}", prefixo, classe="figura-direito"), 1)
    # Plano de 04/12/2026, remessas de 07/12/2026. Cada problema e cada história abre com a sua gravura, logo depois do
    # título e na largura da coluna de texto, como os direitos. A página sem peça no plano fica só com o texto.
    m_ab = re.fullmatch(r"(problemas|siga)/([a-z0-9-]+)/", caminho)
    if m_ab and "</header>" in corpo and "figura-abertura" not in corpo:
        ident_ab = ("problema-" if m_ab.group(1) == "problemas" else "siga-") + m_ab.group(2)
        if ident_ab in ILUSTRACOES:
            corpo = corpo.replace("</header>", "</header>" + figura(ident_ab, prefixo, classe="figura-abertura"), 1)
    # Casos comentados com gravura, por ordem do autor de 09/12/2026, exceção ao plano de 04/12/2026. A de abertura vem
    # logo depois do título. A segunda, quando houver, entra antes da seção que o plano indica, só na Informação.
    m_caso = re.fullmatch(r"casos/([a-z0-9-]+)/", caminho)
    if m_caso and m_caso.group(1) in GRAVURAS_CASOS and "</header>" in corpo and "figura-abertura" not in corpo:
        abertura_caso, segunda_caso = GRAVURAS_CASOS[m_caso.group(1)]
        corpo = corpo.replace("</header>", "</header>" + figura(abertura_caso, prefixo, classe="figura-abertura"), 1)
        if segunda_caso:
            ident2, campo2 = segunda_caso
            alvo = re.search(r'<section class="ext em-modo [^"]*caso-' + campo2 + r'[ "]', corpo)
            if alvo:
                corpo = corpo[:alvo.start()] + '<div class="em-modo modo-0">' + figura(ident2, prefixo, classe="figura-abertura") + "</div>" + corpo[alvo.start():]
    # Situações e Seus direitos têm uma página por situação desde 13/11/2026. Os links antigos para a âncora
    # da letra passam a levar à página dela.
    corpo = re.sub(r'((?:roteiro|direitos)/)#([a-k])"', r'\1\2/"', corpo)
    corpo = esquemas.inserir(corpo, caminho, prefixo, esc, pg, expansao)
    corpo = solidos.inserir(corpo, caminho, prefixo)
    canonico = BASE + "/" + caminho
    descricao = resumo(descricao)
    # A coluna lateral sai dos títulos da própria página e das páginas irmãs. O índice nasce antes dos balões, com o texto limpo.
    corpo, indice = disposicao.ancorar_titulos(corpo)
    # O subtítulo em forma de pergunta que entra no índice é título também para leitor de tela e buscador. Revisão de leitor de 12/11/2026.
    # Vira h2 quando nenhum h2 veio antes, para a ordem dos títulos não pular nível.
    corpo = re.sub(r'<p class="(rotulo-ext[^"]*)" id="([^"]+)">(.*?)</p>',
                   lambda m: (lambda h: f'<{h} class="{m.group(1)}" id="{m.group(2)}">{m.group(3)}</{h}>')("h3" if "<h2" in corpo[:m.start()] else "h2"),
                   corpo, flags=re.S)
    # Cada artigo citado com o nome da lei ganha o texto integral em rodapé. O texto integral da tese fica como está.
    # Cada citação de autor ou fonte da lista de referências vira balão. Vale também para o texto integral.
    corpo = sem_citacao_repetida(corpo)
    corpo = citacao_uma_vez(corpo)
    corpo = rotulos_uma_vez(corpo)
    corpo = com_autores(corpo, prefixo)
    if lei:
        PAGINA_ATUAL[0] = (caminho, titulo.split(" · ")[0].replace("Lex Plataformae", "Lei da plataforma"), camada)
        corpo = com_lei(corpo, prefixo)
        PAGINA_ATUAL[0] = None
    if 'id="leis-titulo"' in corpo:
        indice = indice + [{"id": "leis-titulo", "rotulo": "A lei citada nesta página", "nivel": 1, "classes": {"interno"}, "modos": {1, 2}}]
    corpo = disposicao.montar(corpo, indice, irmas)
    ld = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>' if jsonld else ""
    minimo = NIVEL_MINIMO[camada]
    interna = minimo > 0
    inicio = prefixo or "./"
    sup = superficie if superficie is not None else inicio
    # Antes da primeira pintura, a página assume o modo que o leitor escolheu, nunca abaixo do mínimo da página.
    lembrar = ("<script>(function(){var n=0;try{n=parseInt(localStorage.getItem('lexp-nivel'),10)||0}catch(e){}"
               f"if(n<{minimo})n={minimo};if(n>2)n=2;var r=document.getElementById('nivel-'+n);if(r)r.checked=true;"
               "document.body.classList.toggle('aberto',n>0);document.body.classList.toggle('desnudo',n>1)})()</script>")
    legenda = LEGENDA["interna" if interna else "mista"]
    cartao = imagem if imagem and (RAIZ / "site" / "cartoes" / f"{imagem}.png").exists() else "inicio"
    # Na página do autor o percurso termina no LinkedIn, e a assinatura do rodapé não se repete.
    # Rodapé com Como reclamar ao lado de Sobre o autor, sem o PDF, que fica na Ciência. Revisão de leitor aprovada em 13/11/2026.
    reclamar = f'<a href="{prefixo}como-reclamar/">Como reclamar</a>' if COMO_RECLAMAR and caminho != "como-reclamar/" else ""
    autor = "" if caminho == "autor/" else f'<a href="{prefixo}autor/">Sobre</a>'
    # O aviso do estado da teoria fica também no rodapé, para continuar ao alcance de quem fechou a faixa. 29/11/2026.
    aviso = f'<a href="{prefixo}aviso/">Aviso</a>' if AVISO and caminho not in ("aviso/", "404.html") else ""
    # A licença do conteúdo, CC BY 4.0, por decisão do autor de 09/12/2026. Fica à vista em todos os modos.
    licenca = f'<a rel="license" href="{LICENCA_URL}">Licença CC BY 4.0</a>'
    # O canal com o projeto, para erros, críticas e manifestações, por ordem do autor de 09/12/2026.
    contato = f'<a href="mailto:{EMAIL_PROJETO}">Contato</a>'
    # O projeto, o mural e a privacidade, Etapa 2 do plano de 09/12/2026.
    conte = "" if caminho.startswith("conte/") else f'<a href="{prefixo}conte/">Compartilhe sua experiência</a>'
    projeto = "" if caminho == "o-projeto/" else f'<a href="{prefixo}o-projeto/">O projeto</a>'
    # Instrumentos para levar, Etapa 5 do plano de 09/12/2026.
    levar = "" if caminho == "para-levar/" else f'<a href="{prefixo}para-levar/">Para levar</a>'
    privacidade = "" if caminho == "privacidade/" else f'<a href="{prefixo}privacidade/">Privacidade</a>'
    assinatura = f'<p class="assinatura">{" ".join(x for x in (conte, reclamar, levar, aviso, projeto, autor, licenca, privacidade, contato) if x)}</p>'
    # Compartilhar e buscar, Etapa 1 do plano de 09/12/2026. O botão de compartilhar usa o do aparelho e, sem ele, copia o endereço.
    # O WhatsApp monta a mensagem pelo script, com o título e o endereço da página na língua em uso. Sem script, nada aparece.
    compartilhar = ("" if caminho in ("404.html", "busca/", "aviso/") else
                    '<aside class="compartilhar-pagina" aria-label="Compartilhar esta página">'
                    '<a class="botao whatsapp-link" href="https://api.whatsapp.com/send" hidden>Enviar pelo WhatsApp</a>'
                    '<button type="button" class="botao compartilhar-botao" hidden>Compartilhar esta página</button>'
                    '<span class="compartilhar-status" role="status" aria-live="polite"></span></aside>')
    indexar = "" if caminho in ("404.html", "busca/") else " data-pagefind-body"
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<script>document.documentElement.classList.add('js');try{{var t=localStorage.getItem('lexp-tema');if(t==='claro'||t==='escuro')document.documentElement.dataset.theme=t==='escuro'?'dark':'light'}}catch(e){{}}</script>
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(titulo)}</title>
<meta name="description" content="{esc(descricao)}">
<meta name="author" content="Victor L. P. Andrade">
{meta_extra}<link rel="canonical" href="{esc(canonico)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Lex Plataformae">
<meta property="og:title" content="{esc(titulo)}">
<meta property="og:description" content="{esc(descricao)}">
<meta property="og:url" content="{esc(canonico)}">
<meta property="og:locale" content="pt_BR">
<meta property="og:image" content="{BASE}/assets/cartoes/{cartao}.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(titulo)}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{prefixo}favicon.ico" sizes="32x32">
<link rel="icon" href="{prefixo}favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{prefixo}apple-touch-icon.png">
<link rel="stylesheet" href="{prefixo}assets/estilo.css?v={VERSAO_ASSETS}">
<link rel="alternate" type="application/json" href="{prefixo}dados/atlas.json" title="Dados do Atlas">
<link rel="alternate" type="application/rss+xml" href="{prefixo}casos/feed.xml" title="Casos comentados">
<link rel="license" href="{LICENCA_URL}">
<script data-goatcounter="https://lexplataformae.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>
{ld}
</head>
<body class="{'aberto' if interna else ''}{' desnudo' if minimo > 1 else ''}" data-camada="{camada}" data-minimo="{minimo}" data-superficie="{esc(sup)}">
<a class="pular-conteudo" href="#conteudo-principal">Ir para o conteúdo</a>
{chave_mestra(minimo, prefixo, caminho)}
{lembrar}
<div class="moldura">
  <div class="faixa arq" data-arq="versão · a versão em vigor, que a citação sugerida repete">
    <span>Versão {VERSAO} · em construção</span>
  </div>
  <header class="topo">
    <a class="topo-marca" href="{inicio}"><span class="topo-projeto">Projeto</span><span class="topo-nome">Lex Plataformae</span></a>
    {menu_html(prefixo, caminho)}
    <a class="integral ciencia" href="{prefixo}{_integral_de(caminho)}">Texto integral</a>
    <button type="button" class="tema" aria-pressed="false" aria-label="Modo escuro" title="Modo escuro"><svg aria-hidden="true" viewBox="0 0 20 20" width="16" height="16"><circle cx="10" cy="10" r="7.5" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M10 2.5a7.5 7.5 0 0 1 0 15z" fill="currentColor"/></svg></button>
    <a class="busca-link" href="{prefixo}busca/" aria-label="Buscar no site" title="Buscar no site"><svg aria-hidden="true" viewBox="0 0 20 20" width="16" height="16"><circle cx="8.5" cy="8.5" r="5.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M12.6 12.6l4.6 4.6" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></a>
  </header>
  {faixa_aviso(prefixo, caminho)}
  <div class="legenda-desnudo" role="note"><p>{esc(legenda)}</p><label for="arq-tudo"><input type="checkbox" id="arq-tudo"> Mostrar toda a arquitetura</label></div>
  <main id="conteudo-principal" tabindex="-1"{indexar}>
{corpo}
  </main>
  {compartilhar}
  <footer class="rodape">
    <div class="ciencia rodape-citar" data-arq="como citar · referência pronta desta página na versão atual">
      <p class="rotulo-citar">{"Como citar a tese" if caminho.startswith("tese/") else "Como citar esta página"}</p>
      <p class="referencia citar-pagina">{REFERENCIA_TESE + " Disponível em: " + esc(canonico) + ". " + ACESSO_HTML if caminho.startswith("tese/") else f'ANDRADE, Victor L. P. {esc(titulo.split(" · ")[0])}{"" if titulo.split(" · ")[0].rstrip()[-1:] in "?!." else "."} <i>Lex Plataformae</i>, versão {VERSAO}, {DATA_VERSAO}. Disponível em: {esc(canonico)}. {ACESSO_HTML}'}</p>
    </div>
    <div class="ciencia rodape-estudo">
      <p><a href="{prefixo}tese/{PDF_NOME}">Texto integral em PDF</a>. Todo texto entre aspas é transcrição literal, com a página indicada. Acréscimos posteriores aparecem marcados e datados. Pesquisa realizada com apoio da Coordenação de Aperfeiçoamento de Pessoal de Nível Superior - Brasil (CAPES) - Código de Financiamento 001. O texto do site está sob a licença Creative Commons Atribuição 4.0 Internacional (CC BY 4.0), e os trechos de terceiros, os textos de lei e as imagens de outras fontes seguem o regime próprio de cada um.</p>
    </div>
    {assinatura}
  </footer>
</div>
<script src="{prefixo}assets/atlas.js?v={VERSAO_ASSETS}" defer></script>
</body>
</html>
"""


# Camada externa. Texto simples da primeira vista, em conteudo/camada-externa.md, com os trechos que cada bloco condensa.
def carregar_externa():
    arq = RAIZ / "conteudo" / "camada-externa.md"
    dados, pag, campo_ = {}, None, None
    if not arq.exists():
        return dados
    for linha in arq.read_text(encoding="utf-8").splitlines():
        if linha.startswith("## "):
            pag, campo_ = linha[3:].strip(), None
            dados.setdefault(pag, {})
            continue
        if linha.startswith("### ") and pag:
            campo_, _, pergunta = linha[4:].strip().partition(" ")
            dados[pag][campo_] = {"paragrafos": [], "citacoes": [], "pergunta": pergunta.strip()}
            continue
        if not (pag and campo_):
            continue
        m = re.match(r"^> (.+?) \((p\. [\d\-]+|Resumo)\)\s*$", linha)
        if m:
            dados[pag][campo_]["citacoes"].append({"texto": m.group(1), "ref": m.group(2)})
        elif linha.strip():
            dados[pag][campo_]["paragrafos"].append(linha.strip())
    return dados


EXTERNA = carregar_externa()


# Doutrina. A prosa para quem vai operar, em conteudo/doutrina.md. Os trechos que a sustentam só ficam à vista na Ciência,
# e a citação de impacto, marcada com >!, aparece também na Doutrina. Revisão de voz de 05/11/2026.
def carregar_doutrina():
    arq = RAIZ / "conteudo" / "doutrina.md"
    dados, pag, sec = {}, None, None
    if not arq.exists():
        return dados
    for linha in arq.read_text(encoding="utf-8").splitlines():
        if linha.startswith("## "):
            pag, sec = linha[3:].strip(), None
            dados[pag] = []
            continue
        if linha.startswith("### ") and pag:
            sec = {"titulo": linha[4:].strip(), "paragrafos": [], "ancoras": [], "impacto": []}
            dados[pag].append(sec)
            continue
        if not sec:
            continue
        m = re.match(r"^>(!?) (.+?) \((p\. [\d\-]+|Resumo)\)\s*$", linha)
        if m:
            sec["impacto" if m.group(1) else "ancoras"].append({"texto": m.group(2), "ref": m.group(3)})
        elif linha.strip():
            sec["paragrafos"].append(linha.strip())
    return dados


DOUTRINA = carregar_doutrina()


def trechos_da_doutrina(chave):
    """Os trechos que a prosa da Doutrina já traz, para a ficha não repetir na Ciência."""
    return {q["texto"] for s in DOUTRINA.get(chave, []) for q in s["ancoras"] + s["impacto"]}


def doutrina_html(chave, prefixo, nivel="h2"):
    """As seções da Doutrina. Aparecem na Doutrina e na Ciência, e na Ciência trazem os trechos em que se apoiam."""
    secoes = []
    for s in DOUTRINA.get(chave, []):
        impacto = "".join(f'<blockquote class="citacao impacto"><p>{esc(q["texto"])}{pg(q["ref"], prefixo, q["texto"])}</p></blockquote>' for q in s["impacto"])
        cabeca = "" if s["titulo"] == "Texto" else f'<{nivel} class="rotulo-ext">{esc(s["titulo"])}</{nivel}>'
        secoes.append(f'<section class="ext bloco-doutrina">{cabeca}'
                      + "".join(f"<p>{esc(t)}</p>" for t in s["paragrafos"]) + impacto + expansao(s["ancoras"], prefixo, "ciencia") + "</section>")
    return "".join(secoes)


# Curso. A Doutrina como doutrina didática para juristas, em conteudo/doutrina/, um arquivo por capítulo. Adequação das camadas de 05/11/2026.
def carregar_curso():
    capitulos = []
    for arq in sorted((RAIZ / "conteudo" / "curso").glob("*.md")):
        cap = {"slug": arq.stem.split("-", 1)[1], "titulo": "", "abertura": "", "secoes_tese": [], "secoes": []}
        sec, par = None, None
        for linha in arq.read_text(encoding="utf-8").splitlines():
            if linha.startswith("# "):
                cap["titulo"] = linha[2:].strip()
            elif linha.startswith("abertura: "):
                cap["abertura"] = linha[10:].strip()
            elif linha.startswith("secoes: "):
                cap["secoes_tese"] = [x.strip() for x in linha[8:].split(",")]
            elif linha.startswith("## "):
                titulo = linha[3:].strip()
                caso = titulo.startswith("caso ")
                sec = {"titulo": titulo[5:] if caso else titulo, "caso": caso, "paragrafos": []}
                cap["secoes"].append(sec)
                par = None
            elif sec is not None and linha.strip():
                m = re.match(r"^>(!?) (.+?) \((p\. [\d\-]+|Resumo)\)\s*$", linha)
                if m:
                    if par is None:
                        raise SystemExit(f"Curso, {arq.name}. Trecho sem parágrafo antes, {linha[:60]}")
                    par["impacto" if m.group(1) else "ancoras"].append({"texto": m.group(2), "ref": m.group(3)})
                else:
                    par = {"texto": linha.strip(), "ancoras": [], "impacto": []}
                    sec["paragrafos"].append(par)
        capitulos.append(cap)
    return capitulos


CURSO = carregar_curso()

# O capítulo do curso de cada página da Doutrina, para que Situações, Parâmetros, Diretrizes, Limites, fichas e plataformas
# apontem para onde o tema se estuda a fundo. Adequação das camadas, etapa 4, 08/11/2026.
CURSO_CONCEITO = {
    "oic": "objeto", "feixe-de-fruicao-governada": "objeto", "lex-plataformae": "lei-da-plataforma",
    "vulnerabilidade-semiotica": "vulnerabilidade", "antecipacao-hipercuratorial": "informacao",
    "auditabilidade-aberta": "auditabilidade", "equivalencia-de-valor-funcional": "equivalencia",
    "teleologia-abusiva": "ilicito", "ilicito-de-arquitetura": "ilicito", "funcao-social-da-pi": "propriedade-intelectual",
    "recomposicao-funcional": "remedios", "cativeiro-identitario": "vulnerabilidade", "consentimento-viciado-por-sentido": "vulnerabilidade",
    "consumidor-cidadao": "lei-da-plataforma", "continuidade-biografica": "bens-protegidos", "integridade-pessoal": "bens-protegidos",
    "publicidade-enganosa-por-arquitetura": "vulnerabilidade", "transparencia-performatica": "vulnerabilidade",
    "teleologia-arquitetural": "economia", "dano-arquitetura": "ilicito",
}
# A situação g não tem enunciado próprio no 7.1.1. A sanção privada se estuda no capítulo sobre a lei da plataforma.
CURSO_SITUACAO = {"g": "lei-da-plataforma"}


def capitulo_curso(num=None, slug=None):
    for c in CURSO:
        if (slug and c["slug"] == slug) or (num and not slug and num in c["secoes_tese"]):
            return c
    return None


def link_curso(c, prefixo):
    return f'<a href="{prefixo}doutrina/{c["slug"]}/">{esc(c["titulo"])}, no caminho do jurista</a>' if c else ""


def no_curso_html(c, prefixo):
    """O caminho de uma página da Doutrina até o capítulo do curso que trata do mesmo tema."""
    if not c:
        return ""
    return (f'<section class="bloco no-curso"><h2>Onde estudar a fundo?</h2>'
            f'<p>No capítulo <a href="{prefixo}doutrina/{c["slug"]}/">{esc(c["titulo"])}</a>, no caminho do jurista.</p></section>')


def curso_paragrafo(par, prefixo):
    """Um parágrafo do curso. Na Doutrina, os trechos que o sustentam abrem no sinal ao lado dele, com a referência no balão.
    Na Ciência, ficam à vista. A citação de impacto aparece nos dois modos."""
    trechos = par["ancoras"] + par["impacto"]
    def citas(lista):
        return "".join(f'<blockquote class="citacao"><p>{esc(q["texto"])}{pg(q["ref"], prefixo, q["texto"])}</p></blockquote>' for q in lista)
    # Na Doutrina o texto corre sem sinal ao lado de cada parágrafo. Os trechos que o sustentam ficam na Ciência,
    # e a citação de impacto vira caixa de destaque, como nos portais jurídicos. Crítica do autor de 09/11/2026.
    impacto = "".join(f'<aside class="caixa-citacao"><blockquote class="citacao impacto"><p>{esc(q["texto"])}{pg(q["ref"], prefixo, q["texto"])}</p></blockquote></aside>' for q in par["impacto"])
    return f'<div class="par-curso"><p>{esc(par["texto"])}</p></div>' + impacto + expansao(par["ancoras"], prefixo, "ciencia")


def irmas_curso(atual, prefixo):
    return ("Caminho do jurista", [(esc(c["titulo"]), f'{prefixo}doutrina/{c["slug"]}/', c["slug"] == atual) for c in CURSO])


CURSO_EM_DUAS = {"ordem-constitucional", "tecnica"}


def gerar_curso():
    if not CURSO:
        return
    raiz = SAIDA / "doutrina"
    raiz.mkdir(parents=True, exist_ok=True)
    for i, c in enumerate(CURSO):
        # Os dois capítulos mais longos se leem em duas páginas, cortadas entre seções no meio do texto. Revisão de
        # leitor aprovada pelo autor em 13/11/2026. A primeira parte fica no endereço do capítulo, e a segunda em 2/.
        grupos = [c["secoes"]]
        if c["slug"] in CURSO_EM_DUAS and len(c["secoes"]) > 1:
            tam = [sum(len(p["texto"]) for p in s_["paragrafos"]) for s_ in c["secoes"]]
            meio, acum, corte = sum(tam) / 2, 0, 1
            for k, t in enumerate(tam):
                acum += t
                if acum >= meio:
                    corte = max(1, min(len(tam) - 1, k + 1 if acum - meio < t / 2 else k))
                    break
            grupos = [c["secoes"][:corte], c["secoes"][corte:]]
        for g, secoes_g in enumerate(grupos):
            prefixo = "../../" if g == 0 else "../../../"
            partes = []
            for s_ in secoes_g:
                corpo_sec = "".join(curso_paragrafo(p, prefixo) for p in s_["paragrafos"])
                classe = "ext bloco-curso bloco-curso-caso" if s_["caso"] else "ext bloco-curso"
                partes.append(f'<section class="{classe}"><h2 class="rotulo-ext">{esc(s_["titulo"])}</h2>{corpo_sec}</section>')
            saidas = []
            if g + 1 < len(grupos):
                saidas.append((f'Continua na segunda parte, {grupos[g + 1][0]["titulo"]}', f'{prefixo}doutrina/{c["slug"]}/2/'))
            elif i + 1 < len(CURSO):
                saidas.append((f'A seguir, {CURSO[i + 1]["titulo"]}', f'{prefixo}doutrina/{CURSO[i + 1]["slug"]}/'))
            saidas += [("O caminho do jurista inteiro", f"{prefixo}doutrina/"), ("As situações, para consulta", f"{prefixo}roteiro/"), ("A legislação", f"{prefixo}legislacao/")]
            origem = " · ".join(f'<a href="{prefixo}tese/{POR_NUMERO[n]["slug"]}/">{esc(n)}</a>' for n in c["secoes_tese"] if n in POR_NUMERO)
            if len(grupos) > 1:
                sobre = f'<p class="sobrelinha-ext">{"Primeira" if g == 0 else "Segunda"} parte de duas</p>'
                volta = (f'<p class="ver-ideia"><a href="{prefixo}doutrina/{c["slug"]}/2/">Ir à segunda parte</a></p>' if g == 0
                         else f'<p class="ver-ideia"><a href="../">Voltar à primeira parte</a></p>')
            else:
                sobre, volta = "", ""
            trilha = '<a href="../">Caminho do jurista</a>' if g == 0 else f'<a href="../../">Caminho do jurista</a> · <a href="../">{esc(c["titulo"])}</a>'
            corpo = (f'<article class="folha curso-capitulo"><nav class="trilha" aria-label="Você está em">{trilha}</nav>'
                     f'<header class="folha-cabeca">{sobre}<h1>{esc(c["titulo"])}</h1><p class="folha-lema">{esc(c["abertura"])}</p></header>'
                     + (volta if g == 1 else "") + "".join(partes) + saidas_html(saidas)
                     + f'<p class="ciencia nota-camada" data-arq="fonte · as seções da tese que o capítulo reescreve">As seções da tese reescritas aqui são {origem}.</p></article>')
            url_rel = f'doutrina/{c["slug"]}/' + ("2/" if g else "")
            jsonld = {"@context": "https://schema.org", "@type": "Article", "headline": c["titulo"], "inLanguage": "pt-BR", "url": f'{BASE}/{url_rel}',
                      "isBasedOn": BASE + "/#tese", "author": {"@type": "Person", "name": "Victor Luiz Pereira de Andrade"}}
            destino = SAIDA / url_rel
            destino.mkdir(parents=True, exist_ok=True)
            titulo_pag = f'{c["titulo"]}{" · segunda parte" if g else ""} · Caminho do jurista · Lex Plataformae'
            (destino / "index.html").write_text(
                pagina(titulo_pag, c["abertura"], corpo, prefixo, url_rel, jsonld,
                       camada="interna", superficie=prefixo, irmas=irmas_curso(c["slug"], prefixo)), encoding="utf-8")
    # O mesmo componente do índice do Caminho, número, título e resumo numa faixa só. Revisão de disposição de 12/11/2026.
    itens = "".join(f'<li><a href="{c["slug"]}/"><span class="parte-num">{k}</span><span class="parte-titulo">{esc(c["titulo"])}</span>'
                    f'<span class="parte-resumo">{esc(c["abertura"])}</span></a></li>' for k, c in enumerate(CURSO, 1))
    aplicacoes = "".join(f'<li><a href="../plataformas/{s}/">{esc(ext_texto(s, "titulo") or t)}</a></li>' for s, t in APLICACOES_CURSO)
    corpo = ('<article class="folha curso-indice"><header class="folha-cabeca"><h1>O caminho do jurista</h1>'
             '<p class="folha-lema">Este caminho reconstrói, para advogados, magistrados, membros do Ministério Público e estudantes, o regime jurídico do OIC. '
             'Cada capítulo parte de um problema, mostra por que a leitura comum não basta e chega ao que se pode demonstrar e pedir.</p></header>'
             f'<section class="ext"><h2 class="rotulo-ext">Quais são os capítulos?</h2><ol class="partes curso-lista">{itens}</ol></section>'
             f'<section class="ext"><h2 class="rotulo-ext">Como o regime se aplica a outras plataformas?</h2><ul class="partes-curtas">{aplicacoes}</ul></section>'
             + saidas_html([("As situações, para consulta", "../roteiro/"), ("A legislação", "../legislacao/"), ("Os conceitos", "../conceitos/")]) + "</article>")
    jsonld = {"@context": "https://schema.org", "@type": "CreativeWork", "name": "O caminho do jurista", "inLanguage": "pt-BR", "url": f"{BASE}/doutrina/",
              "isBasedOn": BASE + "/#tese", "author": {"@type": "Person", "name": "Victor Luiz Pereira de Andrade"}}
    (raiz / "index.html").write_text(
        pagina("Caminho do jurista pelo regime do consumo digital · Lex Plataformae", "O regime do OIC para juristas, do problema à prova e aos remédios, em quinze capítulos.",
               corpo, "../", "doutrina/", jsonld, camada="interna", superficie="../"), encoding="utf-8")


APLICACOES_CURSO = [("funcionalidade-cognitiva", "Assistentes de inteligência artificial"), ("infraestrutura-e-intermediacao", "Lojas virtuais e redes sociais"),
                    ("produtividade-gig-economy", "Trabalho por aplicativo"), ("administracao-de-confianca", "A administração da confiança"),
                    ("concorrencia", "A concorrência"), ("tutela-coletiva", "A tutela coletiva"), ("consumidor-equiparado", "O consumidor equiparado")]


# Percurso. A superfície conta a tese inteira a partir da compra de uma skin, em conteudo/percurso.md.
def carregar_percurso():
    arq = RAIZ / "conteudo" / "percurso.md"
    partes, atual, bloco = [], None, None
    if not arq.exists():
        return partes
    for linha in arq.read_text(encoding="utf-8").splitlines():
        if linha.startswith("## "):
            atual = {"slug": linha[3:].strip(), "titulo": "", "resumo": "", "pergunta": "", "blocos": []}
            partes.append(atual)
            bloco = None
            continue
        if linha.startswith("### ") and atual is not None:
            tipo, _, arg = linha[4:].strip().partition(" ")
            bloco = {"tipo": tipo, "arg": arg.strip(), "paragrafos": [], "citacoes": []}
            if tipo not in ("titulo", "resumo", "pergunta"):
                atual["blocos"].append(bloco)
            continue
        if not (atual and bloco) or not linha.strip():
            continue
        m = re.match(r"^> (.+?) \((p\. [\d\-]+|Resumo)\)\s*$", linha)
        if m:
            bloco["citacoes"].append({"texto": m.group(1), "ref": m.group(2)})
        elif bloco["tipo"] in ("titulo", "resumo", "pergunta"):
            atual[bloco["tipo"]] = (atual[bloco["tipo"]] + " " + linha.strip()).strip()
        else:
            bloco["paragrafos"].append(linha.strip())
    return partes


PERCURSO = carregar_percurso()


# Direitos. O que a plataforma deve e o que o leitor pode pedir, em conteudo/direitos.md, uma situação do quadro por bloco.
# Os campos de cada direito, na ordem em que aparecem, com o rótulo que o leitor vê.
CAMPOS_DIREITO = {"quando": "Como reconhecer esta situação?", "deve": "O que a plataforma deve assegurar neste caso?",
                  "mostrar": "Como demonstrar o que aconteceu?", "pedir": "Que solução pode caber neste caso?",
                  "limite": "Quais são os limites dessa proteção?"}

# Cada campo de cada direito tem pergunta própria, tirada do que o campo responde. As perguntas genéricas de CAMPOS_DIREITO
# só valem para direito novo que ainda não tenha as suas. Perguntas orientadoras, por escolha do autor de 28/10/2026.
# Revisão de rótulos de 05/11/2026, que trocou as três perguntas repetidas nos onze cartões por perguntas de cada situação.
PERGUNTAS_DIREITO = {
    "a": {"quando": "Quando o que você comprou depende da plataforma?", "deve": "O que a plataforma deve preservar?",
          "mostrar": "Como mostrar que o que você usa depende da plataforma?", "pedir": "E se a empresa disser que é só serviço ou licença?",
          "limite": "Reconhecer o produto já resolve o caso?"},
    "b": {"quando": "Quando os sinais da tela pesam contra você?", "deve": "Como a plataforma deve montar a experiência?",
          "mostrar": "Como mostrar o caminho que levou à sua decisão?", "pedir": "O que pedir quando a culpa é do ambiente?",
          "limite": "Todo jogo complicado viola direitos?"},
    "c": {"quando": "Quando a informação existe, mas não orienta?", "deve": "Que informação a plataforma deve dar?",
          "mostrar": "Como mostrar o que foi informado e o que faltou?", "pedir": "O que pedir quando a informação falhou?",
          "limite": "A questão é se você leu o contrato?"},
    "d": {"quando": "Quando a propaganda passa a fazer parte da oferta?", "deve": "O que o anúncio obriga a plataforma a entregar?",
          "mostrar": "Como comparar a promessa com o que foi entregue?", "pedir": "O que pedir quando a promessa não se cumpre?",
          "limite": "Propaganda insistente já é problema?"},
    "e": {"quando": "Quando uma mudança precisa deixar rastro?", "deve": "Que rastro a plataforma deve guardar?",
          "mostrar": "Que registros permitem entender a mudança ou a punição?", "pedir": "O que pedir para reconstituir a mudança?",
          "limite": "Todo ajuste pequeno exige registro?"},
    "f": {"quando": "Quando a atualização tira a função do que você comprou?", "deve": "O que a plataforma deve preservar no item?",
          "mostrar": "Como mostrar o que mudou na utilidade do item?", "pedir": "Que solução pode recompor a utilidade perdida?",
          "limite": "O jogo fica proibido de mudar?"},
    "g": {"quando": "Quando a punição passa do ponto?", "deve": "O que a plataforma deve fazer antes de punir?",
          "mostrar": "Como documentar a punição e a tentativa de contestar?", "pedir": "Que revisão pode ser pedida para a punição?",
          "limite": "Então a plataforma não pode punir?"},
    "h": {"quando": "Quando a perda vira rotina do serviço?", "deve": "O que o desenho do serviço não pode buscar?",
          "mostrar": "Como mostrar que o problema forma um padrão?", "pedir": "Dá para pedir mais do que o conserto de um caso?",
          "limite": "Toda forma de vender e convencer é abusiva?"},
    "i": {"quando": "Quando a prova fica toda com a plataforma?", "deve": "O que a plataforma deve fazer com os registros?",
          "mostrar": "O que você pode mostrar e o que está com a plataforma?", "pedir": "O que pedir quando os registros estão com a plataforma?",
          "limite": "Você fica dispensado de contar o que aconteceu?"},
    "j": {"quando": "Quando os direitos sobre o jogo viram escudo?", "deve": "Como a empresa deve usar a exclusividade?",
          "mostrar": "Como mostrar se a restrição protege o jogo ou só blinda a empresa?", "pedir": "O que pedir quando a empresa invoca a obra?",
          "limite": "A empresa perde os direitos sobre o jogo?"},
    "k": {"quando": "Quando a perda pede mais do que dinheiro?", "deve": "Que resposta a plataforma deve dar?",
          "mostrar": "Como ligar a perda ao que a plataforma fez?", "pedir": "Que solução pode restaurar o que foi perdido?",
          "limite": "E a indenização em dinheiro?"},
}


def carregar_direitos():
    arq = RAIZ / "conteudo" / "direitos.md"
    dados, atual, campo_ = {}, None, None
    if not arq.exists():
        return dados
    for linha in arq.read_text(encoding="utf-8").splitlines():
        if linha.startswith("## "):
            atual = dados.setdefault(linha[3:].strip(), {"titulo": "", "paragrafos": [], "citacoes": [], "partes": [], "ideias": [],
                                                          **{k: [] for k in CAMPOS_DIREITO}})
            campo_ = None
            continue
        if linha.startswith("### ") and atual is not None:
            campo_ = linha[4:].strip()
            continue
        if atual is None or not campo_ or not linha.strip():
            continue
        m = re.match(r"^> (.+?) \((p\. [\d\-]+)\)\s*$", linha)
        if m:
            atual["citacoes"].append({"texto": m.group(1), "ref": m.group(2)})
        elif campo_ == "titulo":
            atual["titulo"] = (atual["titulo"] + " " + linha.strip()).strip()
        elif campo_ in ("partes", "ideias"):
            atual[campo_] += [x.strip() for x in linha.split(",") if x.strip()]
        elif campo_ in CAMPOS_DIREITO:
            atual[campo_].append(linha.strip())
        else:
            atual["paragrafos"].append(linha.strip())
    return dados


DIREITOS = carregar_direitos()
LETRAS_DIREITOS = [k for k in DIREITOS if len(k) == 1]


def direito_html(letra, prefixo, nivel="h3", ancora=False, sem_titulo=False):
    """Um direito, com o título, o texto simples e os trechos que ele condensa. Em Doutrina, o caminho até a situação inteira."""
    d = DIREITOS[letra]
    ident = f' id="{letra}"' if ancora else ""
    partes = "".join(f'<div class="direito-parte parte-{k}"><dt>{esc(PERGUNTAS_DIREITO.get(letra, {}).get(k, rotulo))}</dt><dd>' + "".join(f"<p>{esc(t)}</p>" for t in d[k]) + "</dd></div>"
                     for k, rotulo in CAMPOS_DIREITO.items() if d[k])
    # Na Doutrina, o próprio título leva à situação inteira, para quem vai operar. Revisão de rótulos de 05/11/2026.
    titulo = (f'<span class="em-modo modo-0">{esc(d["titulo"])}</span>'
              f'<a class="em-modo modo-1 modo-2" href="{prefixo}roteiro/#{letra}" title="A situação inteira, para quem vai operar">{esc(d["titulo"])}</a>')
    if sem_titulo:
        return titulo
    return (f'<section class="ext direito"{ident}><{nivel} class="direito-titulo">{titulo}</{nivel}>'
            + "".join(f"<p>{esc(t)}</p>" for t in d["paragrafos"])
            + (f'<dl class="direito-partes">{partes}</dl>' if partes else "")
            + expansao(d["citacoes"], prefixo) + "</section>")


ROTULO_EXIGIR = "O que você pode exigir?"
ORDINAIS_N = {7: "sete", 8: "oito", 9: "nove", 10: "dez"}


def secao_direitos(letras, prefixo):
    """O fecho de direitos de uma página do percurso ou de uma ideia."""
    if not letras:
        return (f'<section class="ext direitos-curto"><p class="rotulo-ext">{ROTULO_EXIGIR}</p>'
                f'<p class="ver-direitos"><a href="{prefixo}direitos/">Os seus direitos, um por um</a></p></section>')
    return (f'<section class="direitos" aria-label="{ROTULO_EXIGIR}"><p class="rotulo-ext">{ROTULO_EXIGIR}</p>'
            + "".join(direito_html(l, prefixo) for l in letras)
            + f'<p class="ver-direitos"><a href="{prefixo}direitos/">Todos os seus direitos, e até onde eles vão</a></p></section>')


# Para operar. O guia da Doutrina para cada situação do Roteiro, em conteudo/operar.md.
CAMPOS_OPERAR = {"fatos": "Quais fatos precisam ser examinados?", "demonstrar": "Como demonstrar o problema?",
                 "fundamento": "Qual é o fundamento jurídico?", "cuidados": "Quais pressupostos e limites precisam ser conferidos?",
                 "caso": "Como isso aparece em um caso concreto?"}


# Perguntas próprias para o guia de cada situação. Revisão de rótulos de 05/11/2026.
PERGUNTAS_OPERAR = {
    "a": {"fatos": "Que fatos indicam um produto que depende do ambiente?", "demonstrar": "Como demonstrar a dependência do ambiente?",
          "fundamento": "Em que norma o produto imaterial se apoia?", "cuidados": "O que fica fora do regime?"},
    "b": {"fatos": "Que fatos mostram o sentido governado pelo fornecedor?", "demonstrar": "Como reconstruir a jornada do consumidor?",
          "fundamento": "Que normas tratam a vulnerabilidade e a informação?", "cuidados": "A vulnerabilidade semiótica se presume?"},
    "c": {"fatos": "Que fatos mostram informação que existe, mas não orienta?", "demonstrar": "Como demonstrar que o sentido não era cognoscível?",
          "fundamento": "Que normas exigem informação clara e ostensiva?", "cuidados": "Basta provar que o texto estava lá?"},
    "d": {"fatos": "Que fatos mostram a publicidade dentro da oferta?", "demonstrar": "Como ligar a promessa à fruição posterior?",
          "fundamento": "Que normas tornam a oferta vinculante?", "cuidados": "A insistência da propaganda basta?"},
    "e": {"fatos": "Que fatos mostram alteração sem rastro?", "demonstrar": "Que registros pedir para reconstruir a alteração?",
          "fundamento": "De onde vem o dever de deixar rastro?", "cuidados": "Como evitar a pescaria processual?",
          "caso": "Até onde a governança chegou no caso Vanguard?"},
    "f": {"fatos": "Que fatos mostram a utilidade esvaziada?", "demonstrar": "Como comparar o antes e o depois da alteração?",
          "fundamento": "Que normas controlam a modificação unilateral?", "cuidados": "Toda mutação é ilícita?"},
    "g": {"fatos": "Que fatos mostram sanção opaca ou reversão assimétrica?", "demonstrar": "Que registros da sanção pedir?",
          "fundamento": "Que normas controlam a sanção sem motivo?", "cuidados": "A existência do poder de sancionar basta?",
          "caso": "O que o caso dos presentes irregulares mostra?"},
    "h": {"fatos": "Que fatos mostram mecanismos operando juntos?", "demonstrar": "Como demonstrar o padrão, e não só o episódio?",
          "fundamento": "Que normas alcançam o arranjo inteiro?", "cuidados": "Quais requisitos precisam estar presentes juntos?"},
    "i": {"fatos": "Que fatos mostram a prova concentrada na plataforma?", "demonstrar": "O que cabe a cada parte mostrar?",
          "fundamento": "Que normas redistribuem o ônus da prova?", "cuidados": "A redistribuição dispensa a verossimilhança?"},
    "j": {"fatos": "Que fatos mostram a exclusividade usada como escudo?", "demonstrar": "Como separar a proteção do ativo da imunização da governança?",
          "fundamento": "Que normas ligam a exclusividade ao interesse social?", "cuidados": "A propriedade intelectual é veto geral ao CDC?"},
    "k": {"fatos": "Que perdas pedem recomposição?", "demonstrar": "Que decisão da plataforma causou a perda?",
          "fundamento": "Que normas sustentam a tutela específica?", "cuidados": "A indenização sai de cena?"},
}


def carregar_operar():
    arq = RAIZ / "conteudo" / "operar.md"
    dados, atual, campo_ = {}, None, None
    if not arq.exists():
        return dados
    for linha in arq.read_text(encoding="utf-8").splitlines():
        if linha.startswith("## "):
            atual = dados.setdefault(linha[3:].strip(), {"texto": [], "citacoes": [], **{k: [] for k in CAMPOS_OPERAR}})
            campo_ = None
            continue
        if linha.startswith("### ") and atual is not None:
            campo_ = linha[4:].strip()
            continue
        if atual is None or not campo_ or not linha.strip():
            continue
        m = re.match(r"^> (.+?) \((p\. [\d\-]+)\)\s*$", linha)
        if m:
            atual["citacoes"].append({"texto": m.group(1), "ref": m.group(2)})
        elif campo_ in atual:
            atual[campo_].append(linha.strip())
    return dados


OPERAR = carregar_operar()


def operar_html(letra, prefixo):
    """O guia para operar uma situação. Os trechos que ele condensa ficam à vista só na Ciência."""
    o = OPERAR.get(letra)
    if not o:
        return ""
    partes = "".join(f'<div class="operar-parte parte-{k}"><dt>{esc(PERGUNTAS_OPERAR.get(letra, {}).get(k, rotulo))}</dt><dd>' + "".join(f"<p>{esc(t)}</p>" for t in o[k]) + "</dd></div>"
                     for k, rotulo in CAMPOS_OPERAR.items() if o[k])
    return (f'<section class="operar" aria-label="Guia para operar">'
            f'<dl class="operar-partes">{partes}</dl>' + expansao(o["citacoes"], prefixo, "ciencia") + "</section>")


def direitos_da_parte(slug):
    return [l for l in LETRAS_DIREITOS if slug in DIREITOS[l]["partes"]]


def direitos_da_ideia(cid):
    return [l for l in LETRAS_DIREITOS if cid in DIREITOS[l]["ideias"]]


# Por problema. Páginas para quem chega com um problema concreto, em conteudo/problemas.md. Rascunho de 03/11/2026.
# Cada página junta blocos que já estão no percurso e os direitos que se aplicam. Só o título e a abertura são novos.
# Os campos de texto próprio de cada problema, na ordem da página. Cada um traz no cabeçalho a sua pergunta, como em
# `### guardar O que vale a pena guardar antes de reclamar?`. Adequação das camadas, etapa 5, 08/11/2026. A Informação
# responde ao que a pessoa vive, diz se é o caso dela, o que guardar, o que pedir, a quem recorrer e onde a proteção para.
CAMPOS_PROBLEMA = ("caso", "guardar", "pedir", "quem", "limite")


# Como reclamar. Os caminhos fora da plataforma, em conteudo/como-reclamar.md, com os textos oficiais em
# estrutura/canais-reclamacao.json. Acréscimo posterior à tese, de 08/11/2026, por ordem do autor de 05/11/2026.
def carregar_como_reclamar():
    arq = RAIZ / "conteudo" / "como-reclamar.md"
    canais_arq = RAIZ / "estrutura" / "canais-reclamacao.json"
    if not arq.exists() or not canais_arq.exists():
        return {}
    canais = json.loads(canais_arq.read_text(encoding="utf-8"))
    d = {"titulo": "", "abertura": [], "secoes": [], "acesso": canais["acesso"], "ampliado": canais.get("ampliado"),
         "leis": {x["id"]: x for x in canais["dispositivos"]}, "servicos": {x["id"]: x for x in canais["servicos"]}}
    atual = None
    for linha in arq.read_text(encoding="utf-8").splitlines():
        if linha.startswith("### "):
            campo_, _, pergunta = linha[4:].strip().partition(" ")
            if campo_ in ("titulo", "abertura"):
                atual = campo_
            else:
                d["secoes"].append({"campo": campo_, "pergunta": pergunta.strip(), "paragrafos": [], "citacoes": [], "lei": []})
                atual = "secao"
            continue
        if not atual or not linha.strip():
            continue
        m = re.match(r"^> (.+?) \((p\. [\d\-]+)\)\s*$", linha)
        if atual == "titulo":
            d["titulo"] = linha.strip()
        elif atual == "abertura":
            d["abertura"].append(linha.strip())
        elif m:
            d["secoes"][-1]["citacoes"].append({"texto": m.group(1), "ref": m.group(2)})
        elif linha.startswith("lei:"):
            ids = [x.strip() for x in linha[4:].split(",") if x.strip()]
            faltam = [x for x in ids if x not in d["leis"] and x not in d["servicos"]]
            if faltam:
                raise SystemExit(f"Como reclamar, fonte oficial que não existe em canais-reclamacao.json: {faltam}")
            d["secoes"][-1]["lei"] += ids
        else:
            d["secoes"][-1]["paragrafos"].append(linha.strip())
    return d


COMO_RECLAMAR = carregar_como_reclamar()


def carregar_problemas():
    arq = RAIZ / "conteudo" / "problemas.md"
    dados, atual, campo_ = {}, None, None
    if not arq.exists():
        return dados
    for linha in arq.read_text(encoding="utf-8").splitlines():
        if linha.startswith("## "):
            slug = linha[3:].strip()
            atual = dados.setdefault(slug, {"slug": slug, "titulo": "", "abertura": [], "citacoes": [], "blocos": [], "direitos": [], "relacionados": [],
                                            "percurso": [], "campos": {}})
            campo_ = None
            continue
        if linha.startswith("### ") and atual is not None:
            campo_, _, pergunta = linha[4:].strip().partition(" ")
            if campo_ in CAMPOS_PROBLEMA:
                atual["campos"][campo_] = {"pergunta": pergunta.strip(), "paragrafos": [], "citacoes": []}
            continue
        if atual is None or not campo_ or not linha.strip():
            continue
        m = re.match(r"^> (.+?) \((p\. [\d\-]+)\)\s*$", linha)
        if m:
            alvo = atual["campos"][campo_]["citacoes"] if campo_ in CAMPOS_PROBLEMA else atual["citacoes"]
            alvo.append({"texto": m.group(1), "ref": m.group(2)})
        elif campo_ in CAMPOS_PROBLEMA:
            atual["campos"][campo_]["paragrafos"].append(linha.strip())
        elif campo_ == "titulo":
            atual["titulo"] = (atual["titulo"] + " " + linha.strip()).strip()
        elif campo_ == "abertura":
            atual["abertura"].append(linha.strip())
        elif campo_ == "blocos":
            parte, _, inicio = linha.partition("|")
            atual["blocos"].append((parte.strip(), inicio.strip()))
        elif campo_ in ("direitos", "relacionados", "percurso"):
            atual[campo_] += [x.strip() for x in linha.split(",") if x.strip()]
    return dados


PROBLEMAS = carregar_problemas()


def bloco_do_percurso(slug, inicio):
    """O bloco do percurso cuja primeira frase começa com o texto indicado, e o número da parte."""
    for i, parte in enumerate(PERCURSO, 1):
        if parte["slug"] != slug:
            continue
        for b in parte["blocos"]:
            if b["paragrafos"] and b["paragrafos"][0].startswith(inicio):
                return i, parte, b
    raise SystemExit(f"Problema com bloco que não existe no percurso  {slug}  {inicio}")


def cuidado_html(prefixo):
    """O aviso de Seus direitos de que nada é fórmula pronta nem garantia de resultado, com os trechos que o sustentam."""
    intro = DIREITOS.get("intro", {"paragrafos": [], "citacoes": []})
    texto = next((t for t in intro["paragrafos"] if t.startswith("Leia com um cuidado")), "")
    if not texto:
        return ""
    cits = [q for q in intro["citacoes"] if q["ref"] in ("p. 748", "p. 788")]
    return f'<section class="ext nota-cuidado" aria-label="O que isto não garante"><p>{esc(texto)}</p>{expansao(cits, prefixo)}</section>'


def lista_problemas(slugs, prefixo, classe="partes-curtas"):
    return (f'<ul class="{classe}">' + "".join(f'<li><a href="{prefixo}problemas/{s}/">{esc(PROBLEMAS[s]["titulo"])}</a></li>' for s in slugs) + "</ul>")


# Os problemas em famílias, pela revisão de leitor aprovada pelo autor em 13/11/2026. Eram 24 em cinco famílias, e desde
# 02/12/2026 são 26 em sete, com a porta Confiei no que a plataforma me mostrou.
# As portas da capa, pela perda que a pessoa viveu, e a saída comum de provar e reclamar.
# Mapeamento de 15/11/2026, por ordem do autor, que revê o agrupamento de 13/11/2026. O id de cada família é a âncora em problemas/.
FAMILIAS_PROBLEMAS = [
    ("Perdi o acesso", ["conta-bloqueada", "presente-retirado", "jogo-encerrado"]),
    ("O que comprei mudou", ["item-alterado", "servico-piorou", "so-licenca", "exclusivo-voltou", "moeda", "promessa", "programa-no-aparelho"]),
    ("Fui pressionado a comprar", ["sorteio", "pressa", "regras-escondidas", "crianca"]),
    ("Quero sair e levar o que é meu", ["sair", "historia-perdida"]),
    ("A plataforma decide sobre mim sem explicar", ["rede-social", "assistente", "trabalho-por-app", "vendo-na-plataforma"]),
    # Porta acrescentada em 02/12/2026, por ordem do autor, para os sinais de confiança que a plataforma produz e diz conferir.
    # A loja virtual veio de Fui empurrado a pagar, porque o problema dela é a vitrine em que se confia.
    ("Confiei no que a plataforma me mostrou", ["perfil-falso", "servico-adulto", "loja-virtual"]),
    ("Provar e reclamar", ["prova", "reclamacao-some", "muita-gente"]),
]
FAMILIA_ID = ["acesso", "mudou", "empurrado", "sair", "decide", "confiei", "comum"]
# Título da lista dos problemas. Desde 04/12/2026, por decisão do autor, que achou o título anterior com cara de afronta,
# a página responde ao menu Aconteceu comigo. O mesmo texto serve de botão e de saída nas outras páginas.
TITULO_PROBLEMAS = "O que aconteceu com você?"
# Problemas escritos depois da adequação das camadas. A página leva a marca de acréscimo na sobrelinha.
PROBLEMAS_ACRESCIMO = {
    "perfil-falso": ("02/12/2026", "Acréscimo posterior, de 2 de dezembro de 2026."),
    "servico-adulto": ("02/12/2026", "Acréscimo posterior, de 2 de dezembro de 2026."),
}


def familia_do_problema(p):
    """A lateral da página de problema traz só a família dele e o caminho para todos. Revisão de leitor de 13/11/2026."""
    for nome, slugs in FAMILIAS_PROBLEMAS:
        if p["slug"] in slugs:
            itens = [(esc(PROBLEMAS[x]["titulo"]), f'../{x}/', x == p["slug"]) for x in slugs if x in PROBLEMAS]
            return (nome, itens + [("Todos os problemas", "../", False)])
    return ("Todos os problemas", [(esc(x["titulo"]), f'../{x["slug"]}/', x is p) for x in PROBLEMAS.values()])


def capitulo_da_situacao(letra):
    """O capítulo da Doutrina de cada situação, pela mesma regra das páginas das Situações."""
    num, _ = ROTEIRO_MAPA.get(letra, (None, []))
    return capitulo_curso(slug=CURSO_SITUACAO[letra]) if letra in CURSO_SITUACAO else capitulo_curso(num)


def situacoes_do_problema(p, prefixo):
    """A partir da Doutrina, cada problema leva às situações em que entra. Do fato ao pedido, 04/12/2026."""
    if not p["direitos"]:
        return ""
    itens = "".join(f'<li><a href="{prefixo}roteiro/{l}/">{esc(SITUACOES.get(l, l))}</a></li>' for l in p["direitos"])
    return (f'<section class="interno fato-situacoes"><p class="rotulo-ext">As situações em que este caso entra</p><ul class="partes-curtas">{itens}</ul>'
            f'<p class="ver-direitos"><a href="{prefixo}do-fato-ao-pedido/">Do fato ao pedido, caso a caso</a></p></section>')


def gerar_fato_pedido():
    """Do fato ao pedido. Por ordem do autor de 04/12/2026, a Doutrina ganha, no lugar da lista dos problemas, a ponte do fato que o
    cliente traz às situações em que ele entra, onde estão a prova, o fundamento e o pedido, e aos capítulos que os sustentam.
    A página só remonta o que o site já tem. Não há modelo de petição, porque o site é do pesquisador, e não do advogado."""
    if not PROBLEMAS:
        return
    prefixo = "../"
    # Situações e capítulos em etiquetas, e não em lista de links sublinhados, pela revisão de disposição de 12/11/2026.
    rotulo = lambda t: f'<p class="fato-rotulo">{t}</p>'
    secoes = []
    for fid, (nome, slugs) in zip(FAMILIA_ID, FAMILIAS_PROBLEMAS):
        itens = []
        for slug in slugs:
            p = PROBLEMAS.get(slug)
            if not p:
                continue
            sit = "".join(f'<li><a href="{prefixo}roteiro/{l}/">{esc(SITUACOES.get(l, l))}</a></li>' for l in p["direitos"])
            caps = []
            for l in p["direitos"]:
                c = capitulo_da_situacao(l)
                if c and c not in caps:
                    caps.append(c)
            cap = "".join(f'<li><a href="{prefixo}doutrina/{c["slug"]}/">{esc(c["titulo"])}</a></li>' for c in caps)
            itens.append(f'<li><h3><a href="{prefixo}problemas/{slug}/">{esc(p["titulo"])}</a></h3>'
                         + (f'{rotulo("Situações")}<ul class="termos-lista">{sit}</ul>' if sit else "")
                         + (f'{rotulo("Na Doutrina")}<ul class="termos-lista">{cap}</ul>' if cap else "") + "</li>")
        if itens:
            secoes.append(f'<section class="fato-familia"><h2 id="porta-{fid}">{esc(nome)}</h2><ul class="fato-lista">{"".join(itens)}</ul></section>')
    corpo = ('<article class="folha leitura fato-pedido">'
             '<header class="folha-cabeca"><h1>Do fato ao pedido</h1>'
             '<p class="abertura-pagina">O conflito chega como fato. Para cada fato desta página, você encontra as situações jurídicas em que ele pode entrar. '
             'Em cada situação estão a prova mínima, o fundamento e o que pedir, e cada capítulo da Doutrina traz o raciocínio que os sustenta.</p>'
             '</header>'
             + "".join(secoes)
             + saidas_html([("Situações", f"{prefixo}roteiro/"), ("Doutrina", f"{prefixo}doutrina/"),
                            ("Os mesmos casos na voz de quem os viveu", f"{prefixo}problemas/")])
             + "</article>")
    jsonld = {"@context": "https://schema.org", "@type": "CollectionPage", "headline": "Do fato ao pedido", "inLanguage": "pt-BR",
              "url": f"{BASE}/do-fato-ao-pedido/", "isBasedOn": BASE + "/#tese"}
    pasta = SAIDA / "do-fato-ao-pedido"
    pasta.mkdir(parents=True, exist_ok=True)
    (pasta / "index.html").write_text(
        pagina("Do fato ao pedido em conflitos com plataformas · Lex Plataformae",
               "Cada problema comum com plataformas, levado às situações em que entra, com prova, fundamento e pedido, e aos capítulos da Doutrina.",
               corpo, prefixo, "do-fato-ao-pedido/", jsonld, imagem="do-fato-ao-pedido"), encoding="utf-8")


def gerar_problemas():
    if not PROBLEMAS:
        return
    raiz = SAIDA / "problemas"
    raiz.mkdir(parents=True, exist_ok=True)
    def item(p):
        return (f'<li><a href="{p["slug"]}/"><span class="parte-titulo">{esc(p["titulo"])}</span>'
                f'<span class="parte-resumo">{esc(primeira_frase(p["abertura"][0]))}</span></a></li>')
    vistos = set()
    grupos = []
    for fid, (nome, slugs) in zip(FAMILIA_ID, FAMILIAS_PROBLEMAS):
        lista = [PROBLEMAS[x] for x in slugs if x in PROBLEMAS]
        vistos.update(x["slug"] for x in lista)
        if lista:
            extra = ('<li><a href="../alem-do-consumo/"><span class="parte-titulo">Quando não é relação de consumo, a lei continua protegendo?</span>'
                     '<span class="parte-resumo">Para quem vende, trabalha ou monta clientela numa plataforma sem ser consumidor.</span></a></li>') if fid == "decide" and ALEM else ""
            if fid == "acesso" and SAIDA_RESP:
                extra = (f'<li><a href="../saida-responsavel/"><span class="parte-titulo">{esc(SAIDA_RESP["titulo"])}</span>'
                         f'<span class="parte-resumo">{esc(primeira_frase(SAIDA_RESP["abertura"][0]))}</span></a></li>')
            # O aviso do estado da teoria fecha a família de provar e reclamar. 29/11/2026.
            # O resumo vem do cartão da capa, e não da faixa, que já está no alto desta mesma página. 02/12/2026.
            if fid == "comum" and AVISO:
                extra = (f'<li><a href="../aviso/"><span class="parte-titulo">{esc(AVISO["titulo"])}</span>'
                         f'<span class="parte-resumo">{esc(primeira_frase(AVISO["capa"].get(0, AVISO["abertura"][0])))}</span></a></li>')
            frase = f'<div class="familia-frase">{ext_html("inicio", "porta-" + fid, "../")}</div>'
            # Cada família é uma seção, para o título, a frase e os cartões ficarem juntos e o espaço maior separar uma
            # família da outra. Revisão da hierarquia de tipos, por crítica do autor de 03/12/2026.
            grupos.append(f'<section class="familia"><h2 class="rotulo-ext" id="porta-{fid}">{esc(nome)}</h2>{frase}'
                          f'<ul class="partes problemas-lista">{"".join(item(x) for x in lista)}{extra}</ul></section>')
    resto = [p for p in PROBLEMAS.values() if p["slug"] not in vistos]
    if resto:
        raise SystemExit("Problema sem família em FAMILIAS_PROBLEMAS: " + ", ".join(p["slug"] for p in resto))
    corpo = (f'<article class="folha problemas-pagina"><p class="sobrelinha-ext"><a href="../direitos/">Seus direitos</a></p>'
             f'<header class="folha-cabeca ext-cabeca"><h1>{TITULO_PROBLEMAS}</h1></header>'
             + "".join(grupos)
             + (f'<p class="ver-reclamar"><a href="../como-reclamar/">{esc(COMO_RECLAMAR["titulo"])}</a></p>' if COMO_RECLAMAR else "")
             + cuidado_html("../")
             + f'<section class="ext duvida"><div class="acoes"><a class="botao" href="../direitos/">Todos os seus direitos</a>{botao_desnudar()}</div></section></article>')
    jsonld = {"@context": "https://schema.org", "@type": "CollectionPage", "headline": TITULO_PROBLEMAS, "inLanguage": "pt-BR",
              "url": f"{BASE}/problemas/", "isBasedOn": BASE + "/#tese", "author": {"@type": "Person", "name": "Victor Luiz Pereira de Andrade"}}
    (raiz / "index.html").write_text(
        pagina("Problemas comuns com contas, compras e plataformas digitais · Lex Plataformae",
               "Conta bloqueada, item alterado, serviço encerrado e outros problemas comuns, com o que a plataforma deve e o que você pode pedir.",
               corpo, "../", "problemas/", jsonld, camada="mista", imagem="problemas"), encoding="utf-8")
    prefixo = "../../"
    for p in PROBLEMAS.values():
        blocos, partes = [], {}
        for slug, inicio in p["blocos"]:
            i, parte, b = bloco_do_percurso(slug, inicio)
            blocos.append(bloco_percurso(b, prefixo))
            partes.setdefault(i, parte)
        for slug in p["percurso"]:
            i, parte = next((i, x) for i, x in enumerate(PERCURSO, 1) if x["slug"] == slug)
            partes.setdefault(i, parte)
        # Com texto próprio, a página responde campo a campo e leva aos direitos pelo título, sem repetir o cartão inteiro.
        proprio = "".join(
            f'<section class="ext problema-campo campo-{k}"><h2 class="pergunta-secao">{esc(c["pergunta"])}</h2>'
            + "".join(f"<p>{esc(t)}</p>" for t in c["paragrafos"]) + expansao(c["citacoes"], prefixo)
            + (f'<p class="ver-reclamar"><a href="{prefixo}como-reclamar/">Os canais de reclamação e os prazos</a></p>' if k == "quem" and COMO_RECLAMAR else "")
            + (f'<p class="ver-direitos"><a href="{prefixo}saida-responsavel/">{esc(SAIDA_RESP["titulo"])}</a></p>' if k == "pedir" and p["slug"] == "jogo-encerrado" and SAIDA_RESP else "")
            + "</section>"
            for k in CAMPOS_PROBLEMA if (c := p["campos"].get(k)))
        no_percurso = (f'<section class="ext no-percurso"><p class="rotulo-ext">{ROTULO_NO_PERCURSO}</p><ul class="partes-curtas">'
                       + "".join(f'<li><a href="{prefixo}caminho/{parte["slug"]}/">{esc(parte["titulo"])}</a></li>'
                                 for i, parte in sorted(partes.items()))
                       + "</ul></section>")
        if proprio:
            direitos = (f'<section class="ext direitos-curtos"><p class="rotulo-ext">Os direitos por trás deste caso</p><ul class="partes-curtas">'
                        + "".join(f'<li><a href="{prefixo}direitos/#{l}">{esc(DIREITOS[l]["titulo"])}</a></li>' for l in p["direitos"])
                        + "</ul></section>") if p["direitos"] else ""
            blocos = []
        else:
            direitos = (f'<section class="direitos" aria-label="{ROTULO_EXIGIR}"><p class="rotulo-ext">{ROTULO_EXIGIR}</p>'
                        + "".join(direito_html(l, prefixo, "h2") for l in p["direitos"])
                        + f'<p class="ver-direitos"><a href="{prefixo}direitos/">Todos os seus direitos, e até onde eles vão</a></p></section>')
        fato = situacoes_do_problema(p, prefixo)
        outros = (f'<section class="ext outros-problemas"><p class="rotulo-ext">Outros problemas parecidos</p>{lista_problemas(p["relacionados"], prefixo)}'
                  f'<p class="ver-direitos"><a href="{prefixo}problemas/">Todos os problemas</a></p></section>') if p["relacionados"] else ""
        corpo = (f'<article class="folha problema-pagina">'
                 f'<p class="sobrelinha-ext"><a href="{prefixo}direitos/">Seus direitos</a> · <a href="{prefixo}problemas/">Por problema</a>'
                 + (" · " + marca_acrescimo(*PROBLEMAS_ACRESCIMO[p["slug"]]) if p["slug"] in PROBLEMAS_ACRESCIMO else "") + '</p>'
                 f'<header class="folha-cabeca ext-cabeca"><h1>{esc(p["titulo"])}</h1></header>'
                 f'<section class="ext abertura-problema">' + "".join(f"<p>{esc(t)}</p>" for t in p["abertura"]) + expansao(p["citacoes"], prefixo) + "</section>"
                 + proprio + "".join(blocos) + direitos + fato + (no_percurso if partes else "") + cuidado_html(prefixo) + outros
                 + f'<section class="ext duvida"><div class="acoes"><a class="botao" href="{prefixo}caminho/">Seguir a skin desde a compra</a>{botao_desnudar()}</div></section>'
                 + "</article>")
        jsonld = {"@context": "https://schema.org", "@type": "Article", "headline": p["titulo"], "inLanguage": "pt-BR",
                  "url": f'{BASE}/problemas/{p["slug"]}/', "isBasedOn": BASE + "/#tese", "author": {"@type": "Person", "name": "Victor Luiz Pereira de Andrade"}}
        destino = raiz / p["slug"]
        destino.mkdir(parents=True, exist_ok=True)
        (destino / "index.html").write_text(
            pagina(f'{p["titulo"]} · Lex Plataformae', " ".join(p["abertura"]), corpo, prefixo, f'problemas/{p["slug"]}/', jsonld, camada="mista",
                   imagem=f'problema-{p["slug"]}',
                   irmas=familia_do_problema(p)),
            encoding="utf-8")


MESES = ("janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro")


def gerar_como_reclamar():
    C = COMO_RECLAMAR
    if not C:
        return
    prefixo = "../"
    ano, mes, dia = C["acesso"].split("-")
    data = f'{int(dia)} de {MESES[int(mes) - 1]} de {ano}'
    amplia = ""
    if C.get("ampliado"):
        a2, m2, d2 = C["ampliado"].split("-")
        amplia = f' e ampliada em {int(d2)} de {MESES[int(m2) - 1]} de {a2}'

    def fontes_html(ids):
        partes = []
        for i in ids:
            if i in C["leis"]:
                l = C["leis"][i]
                partes.append(f'<details class="lei-texto"><summary>O que diz o {esc(l["rotulo"])}</summary><p>{esc(l["texto"])}</p>'
                              f'<p class="fonte-lei">{esc(l["lei"])}, no <a href="{l["fonte"]}">site do Planalto</a></p></details>')
            else:
                v = C["servicos"][i]
                # Desde 02/12/2026 cada serviço pode nomear as próprias fontes, com a preposição, em fontes_nomes.
                nomes = v.get("fontes_nomes") or [["do", v["nome"]], ["do", "Ministério da Justiça"]]
                partes.append(f'<details class="lei-texto"><summary>As regras do {esc(v["nome"])}</summary><ul>'
                              + "".join(f"<li>{esc(r)}</li>" for r in v["regras"]) + "</ul>"
                              + '<p class="fonte-lei">Nas páginas oficiais ' + " e ".join(
                                  f'{prep} <a href="{u}">{esc(n)}</a>' for (prep, n), u in zip(nomes, v["fontes"])) + '</p></details>')
        return "".join(partes)

    secoes = "".join(
        f'<section class="ext reclamar-secao campo-{x["campo"]}"><h2 class="pergunta-secao">{esc(x["pergunta"])}</h2>'
        + "".join(f"<p>{esc(t)}</p>" for t in x["paragrafos"]) + fontes_html(x["lei"]) + expansao(x["citacoes"], prefixo) + "</section>"
        for x in C["secoes"])
    corpo = (f'<article class="folha reclamar-pagina">'
             f'<p class="sobrelinha-ext"><a href="{prefixo}direitos/">Seus direitos</a> · <a href="{prefixo}problemas/">Por problema</a></p>'
             f'<header class="folha-cabeca ext-cabeca"><h1>{esc(C["titulo"])}</h1></header>'
             f'<section class="ext abertura-problema">' + "".join(f"<p>{esc(t)}</p>" for t in C["abertura"])
             + f'<p class="nota-acrescimo">Informação acrescentada em {data}{amplia}, a partir da lei e dos canais oficiais.'
             + '<span class="ciencia"> É acréscimo posterior à tese, que não trata dos canais de reclamação.</span></p></section>'
             + secoes
             + saidas_html([(TITULO_PROBLEMAS, f"{prefixo}problemas/"), ("Seus direitos", f"{prefixo}direitos/"), ("Siga a skin desde a compra", f"{prefixo}caminho/")])
             + "</article>")
    jsonld = {"@context": "https://schema.org", "@type": "Article", "headline": C["titulo"], "inLanguage": "pt-BR", "url": f"{BASE}/como-reclamar/",
              "dateModified": C.get("ampliado") or C["acesso"], "author": {"@type": "Person", "name": "Victor Luiz Pereira de Andrade"}}
    destino = SAIDA / "como-reclamar"
    destino.mkdir(parents=True, exist_ok=True)
    (destino / "index.html").write_text(
        pagina(f'{C["titulo"]} Procon, Consumidor.gov.br, Juizado e prazos · Lex Plataformae', primeira_frase(C["abertura"][0]), corpo, prefixo,
               "como-reclamar/", jsonld, camada="mista", imagem="como-reclamar"),
        encoding="utf-8")


# Além do consumo. A página do Objeto Imaterial de Fruição Governada (OIFG), primeira grande adição posterior à defesa,
# publicada em 15/11/2026 por ordem do autor. Texto em conteudo/alem-do-consumo.md. A Informação não nomeia o OIFG.
def carregar_alem_do_consumo(nome="alem-do-consumo.md"):
    """Lê as páginas de acréscimo no formato de alem-do-consumo.md. Desde 24/11/2026 serve também a saida-responsavel.md,
    e aceita a citação de impacto `>!`, à vista na Doutrina e na Ciência."""
    arq = RAIZ / "conteudo" / nome
    if not arq.exists():
        return None
    dados = {"titulo": "", "abertura": [], "secoes": [], "leis": {}}
    bloco, atual, lei_id = None, None, None
    for linha in arq.read_text(encoding="utf-8").splitlines():
        if linha.startswith("## "):
            bloco = linha[3:].strip()
            atual = None
            continue
        if linha.startswith("### "):
            nome, _, resto = linha[4:].strip().partition(" ")
            if bloco == "leis":
                lei_id = nome
                dados["leis"][lei_id] = {"diploma": "", "rotulo": "", "texto": ""}
            elif nome in ("titulo", "abertura"):
                atual = nome
            else:
                modos, _, pergunta = resto.partition(" ")
                atual = {"campo": nome, "modos": [int(m) for m in modos.split(",")], "pergunta": pergunta.strip(),
                         "paragrafos": [], "citacoes": [], "lei": []}
                dados["secoes"].append(atual)
            continue
        if not linha.strip() or bloco is None:
            continue
        if bloco == "leis" and lei_id:
            l = dados["leis"][lei_id]
            if not l["diploma"]:
                l["diploma"], _, l["rotulo"] = linha.partition("|")
            else:
                l["texto"] = (l["texto"] + " " + linha.strip()).strip()
            continue
        if bloco != "pagina":
            continue
        if atual == "titulo":
            dados["titulo"] = (dados["titulo"] + " " + linha.strip()).strip()
        elif atual == "abertura":
            dados["abertura"].append(linha.strip())
        elif isinstance(atual, dict):
            m = re.match(r"^>(!?) (.+?) \((p\. [\d\-]+)\)\s*$", linha)
            if m:
                atual.setdefault("impacto", [])
                atual["impacto" if m.group(1) else "citacoes"].append({"texto": m.group(2), "ref": m.group(3)})
            elif linha.startswith("lei:"):
                atual["lei"] += [x.strip() for x in linha[4:].split(",") if x.strip()]
            else:
                atual["paragrafos"].append(linha.strip())
    return dados


ALEM = carregar_alem_do_consumo()
DATA_ALEM = "15 de novembro de 2026"
# Artigos que a tese não cita e que a página Além do consumo traz, para o rodapé de lei. Texto do Planalto de 15/11/2026.
LEIS_EXTRAS = {}
for _id, _l in (ALEM or {}).get("leis", {}).items():
    _curto = "Código Civil" if _id.startswith("cc-") else "CDC"
    _num = _l["rotulo"].split()[1].rstrip(",")
    _LEI_FONTES = {"Código Civil": "https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm", "CDC": "https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm"}
    LEIS_EXTRAS[(_curto, int(_num) if _num.isdigit() else _num)] = {"tipo": "planalto", "texto": [_l["texto"]], "fonte": _LEI_FONTES[_curto], "data": "15/11/2026", "artigo": _num}

# Saída responsável. A autometria, régua das escolhas do fornecedor, segunda grande adição posterior à defesa, publicada em 24/11/2026
# por ordem do autor. Texto em conteudo/saida-responsavel.md. A Informação não usa o nome autometria.
SAIDA_RESP = carregar_alem_do_consumo("saida-responsavel.md")
DATA_SAIDA = "24 de novembro de 2026"
for _id, _l in (SAIDA_RESP or {}).get("leis", {}).items():
    if _id.startswith("cc-"):
        _num = _l["rotulo"].split()[1].rstrip(",")
        LEIS_EXTRAS.setdefault(("Código Civil", int(_num) if _num.isdigit() else _num),
                               {"tipo": "planalto", "texto": [_l["texto"]], "fonte": "https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm", "data": "24/11/2026", "artigo": _num})


# Aviso do estado da teoria. Terceira grande adição posterior à defesa, publicada em 29/11/2026 por ordem do autor, que mandou
# desenvolver uma página sobre o estado da aplicação do regime do OIC e pôr no site uma chamada para ela. Texto em conteudo/aviso.md.
# A página diz que a teoria é tese de doutorado recém-defendida e ainda não aplicada plenamente pelos tribunais, explica os requisitos
# de incidência e a preferência pela tutela coletiva e mostra o papel do Procon e do Ministério Público. Por ordem do autor, é a única
# página da Informação e da Doutrina que fala da tese na prosa. A faixa que chama para ela vai ao alto de todas as páginas.
DATA_AVISO = "29 de novembro de 2026"
DATA_AVISO_CURTA = "29/11/2026"
# O valor que fica no navegador de quem fecha a faixa. Quando o aviso mudar, trocar a data, para a faixa voltar a quem já a fechou.
VERSAO_AVISO = "2026-11-29"


def carregar_aviso():
    """Lê conteudo/aviso.md. O formato é o de alem-do-consumo.md, com os blocos ficha, faixa, faixa-link, capa e capa-titulo,
    a linha `fonte: título | endereço` por seção e o cabeçalho de lei `diploma|rótulo|endereço|nome da fonte`, que guarda as linhas."""
    arq = RAIZ / "conteudo" / "aviso.md"
    if not arq.exists():
        return None
    blocos_por_modo = ("faixa", "faixa-link", "capa", "capa-titulo")
    dados = {"titulo": "", "abertura": [], "ficha": [], "autoria": "", "secoes": [], "leis": {}, **{b: {} for b in blocos_por_modo}}
    bloco, atual, lei_id = None, None, None
    for linha in arq.read_text(encoding="utf-8").splitlines():
        if linha.startswith("## "):
            bloco, atual = linha[3:].strip(), None
            continue
        if linha.startswith("### "):
            nome, _, resto = linha[4:].strip().partition(" ")
            if bloco == "leis":
                lei_id = nome
                dados["leis"][lei_id] = {"diploma": "", "rotulo": "", "fonte": "", "nome_fonte": "", "linhas": []}
            elif nome in ("titulo", "abertura", "ficha", "autoria") + blocos_por_modo:
                atual = nome
            else:
                modos, _, pergunta = resto.partition(" ")
                atual = {"campo": nome, "modos": [int(m) for m in modos.split(",")], "pergunta": pergunta.strip(),
                         "paragrafos": [], "citacoes": [], "impacto": [], "lei": [], "fontes": []}
                dados["secoes"].append(atual)
            continue
        if not linha.strip() or bloco is None:
            continue
        if bloco == "leis" and lei_id:
            l = dados["leis"][lei_id]
            if not l["diploma"]:
                l["diploma"], l["rotulo"], l["fonte"], l["nome_fonte"] = [x.strip() for x in (linha.split("|") + ["", "", ""])[:4]]
            else:
                l["linhas"].append(linha.strip())
            continue
        if bloco != "aviso":
            continue
        if atual == "titulo":
            dados["titulo"] = (dados["titulo"] + " " + linha.strip()).strip()
        elif atual == "abertura":
            dados["abertura"].append(linha.strip())
        elif atual == "ficha":
            # Rótulo e valor por barra vertical. Um terceiro campo, opcional, vira a etiqueta da Ciência daquela linha. 02/12/2026.
            partes = [p.strip() for p in linha.split("|")]
            dados["ficha"].append((partes[0], partes[1] if len(partes) > 1 else "", partes[2] if len(partes) > 2 else ""))
        elif atual == "autoria":
            dados["autoria"] = linha.strip()
        elif atual in blocos_por_modo:
            modo, _, texto = linha.strip().partition(" ")
            dados[atual][int(modo)] = texto.strip()
        elif isinstance(atual, dict):
            m = re.match(r"^>(!?) (.+?) \((p\. [\d\-]+)\)\s*$", linha)
            if m:
                atual["impacto" if m.group(1) else "citacoes"].append({"texto": m.group(2), "ref": m.group(3)})
            elif linha.startswith("lei:"):
                atual["lei"] += [x.strip() for x in linha[4:].split(",") if x.strip()]
            elif linha.startswith("fonte:"):
                t, _, u = linha[6:].partition("|")
                atual["fontes"].append((t.strip(), u.strip()))
            else:
                atual["paragrafos"].append(linha.strip())
    return dados


AVISO = carregar_aviso()
# Os artigos do aviso entram também no rodapé de lei das páginas que os citam e na Legislação, com a data da cópia do Planalto.
# A transcrição da tese, quando existe, continua tendo preferência no rodapé (art. 26 do CDC). 29/11/2026.
_CURTO_AVISO = {"Código de Defesa": "CDC", "Constituição": "Constituição", "Lei da Ação Civil Pública": "Lei nº 7.347/1985", "Decreto nº 2.181": "Decreto nº 2.181/1997"}
for _id, _l in (AVISO or {}).get("leis", {}).items():
    _curto = next((c for k, c in _CURTO_AVISO.items() if _l["diploma"].startswith(k)), None)
    _m = re.match(r"arts?\.\s*(\d+)", _l["rotulo"])
    if _curto and _m:
        LEIS_EXTRAS.setdefault((_curto, int(_m.group(1))), {"tipo": "planalto", "texto": list(_l["linhas"]), "fonte": _l["fonte"],
                                                            "data": DATA_AVISO_CURTA, "artigo": _m.group(1), "parcial": "[...]" in " ".join(_l["linhas"])})
# Artigos que os acréscimos usam e que não vieram por uma página com bloco de lei próprio, como o caso comentado do aplicativo
# de encontros, de 02/12/2026. Texto do Planalto copiado pelo navegador, em estrutura/leis-planalto-acrescimos.json, com a data da cópia.
_ACRESCIMOS_LEI = RAIZ / "estrutura" / "leis-planalto-acrescimos.json"
if _ACRESCIMOS_LEI.exists():
    for _a in json.loads(_ACRESCIMOS_LEI.read_text(encoding="utf-8"))["artigos"]:
        LEIS_EXTRAS.setdefault((_a["lei"], int(_a["artigo"]) if _a["artigo"].isdigit() else _a["artigo"]),
                               {"tipo": "planalto", "texto": list(_a["texto"]), "fonte": _a["fonte"], "data": _a["data"], "artigo": _a["artigo"]})


def faixa_aviso(prefixo, caminho):
    """A chamada para o aviso, no alto de todas as páginas, salvo a do próprio aviso e a de erro. Acréscimo de 29/11/2026, por ordem do autor.
    O leitor pode fechá-la, e a escolha fica no navegador (lexp-aviso), com a data do aviso. Desde a Etapa 3 do plano de 09/12/2026 a faixa aparece uma vez só e se recolhe na página seguinte (lexp-aviso-visto), porque o aviso segue no rodapé e na capa. Sem script, a faixa fica à vista e o botão de
    fechar não aparece. Nada aqui imita urgência. A faixa diz o que é e leva à página."""
    A = AVISO
    if not A or not A["faixa"] or caminho in ("aviso/", "404.html"):
        return ""

    def parte(m, classes):
        return (f'<span class="em-modo {classes}">{esc(A["faixa"].get(m, ""))} '
                f'<a href="{prefixo}aviso/">{esc(A["faixa-link"].get(m, A["titulo"]))}</a></span>')
    return (f'<aside class="aviso-faixa" id="aviso-faixa" data-versao="{VERSAO_AVISO}" aria-label="Aviso" '
            f'data-arq="aviso · acréscimo posterior, de {DATA_AVISO_CURTA}">'
            f'<p><span class="aviso-rotulo">Aviso</span> {parte(0, "modo-0")}{parte(1, "modo-1 modo-2")}</p>'
            '<button type="button" class="aviso-fechar" hidden aria-label="Fechar o aviso" title="Fechar o aviso">'
            '<svg aria-hidden="true" viewBox="0 0 16 16" width="14" height="14"><path d="M3 3l10 10M13 3L3 13" fill="none" stroke="currentColor" '
            'stroke-width="1.8" stroke-linecap="round"/></svg></button></aside>'
            "<script>try{var a=document.getElementById('aviso-faixa');if(a){var v=a.getAttribute('data-versao');if(localStorage.getItem('lexp-aviso')===v||localStorage.getItem('lexp-aviso-visto')===v)a.hidden=true;else localStorage.setItem('lexp-aviso-visto',v)}}catch(e){}</script>")


def capa_aviso():
    """O cartão do aviso na capa, logo depois das portas, nos três modos. Acréscimo de 29/11/2026."""
    A = AVISO
    if not A or not A["capa"]:
        return ""
    return (f'<section class="aviso-capa item-moldura" aria-labelledby="aviso-capa-titulo" data-arq="aviso · acréscimo posterior, de {DATA_AVISO_CURTA}">'
            '<p class="aviso-rotulo">Aviso</p>'
            f'<h2 id="aviso-capa-titulo"><a href="aviso/"><span class="em-modo modo-0">{esc(A["capa-titulo"].get(0, A["titulo"]))}</span>'
            f'<span class="em-modo modo-1 modo-2">{esc(A["capa-titulo"].get(1, A["titulo"]))}</span></a></h2>'
            f'<p class="em-modo modo-0">{esc(A["capa"].get(0, ""))}</p><p class="em-modo modo-1 modo-2">{esc(A["capa"].get(1, ""))}</p>'
            '<p class="porta-mais"><a href="aviso/">Ler o aviso inteiro</a></p></section>')


def gerar_aviso():
    A = AVISO
    if not A:
        return
    prefixo = "../"
    # O esquema de cada seção e quantos parágrafos vêm antes dele.
    esquemas_aviso = {"entra": ("i7-aviso-quatro", 2), "requisitos": ("d1-portao", 5)}
    curtos = {"Código de Defesa": "do CDC", "Lei da Ação Civil Pública": "da Lei da Ação Civil Pública", "Constituição": "da Constituição",
              "Decreto nº 2.181": "do Decreto nº 2.181/1997", "Resolução CNMP": "da Resolução CNMP nº 174/2017"}

    def leis_html(ids):
        partes = []
        for i in ids:
            l = A["leis"].get(i)
            if not l:
                continue
            nome = next((v for k, v in curtos.items() if l["diploma"].startswith(k)), "do " + l["diploma"])
            verbo = "dizem os" if l["rotulo"].startswith("arts.") else "diz o"
            virgula = "," if "," in l["rotulo"] else ""
            fonte = esc(l["nome_fonte"]) if l["nome_fonte"] else "site do Planalto"
            partes.append(f'<details class="lei-texto"><summary>O que {verbo} {esc(l["rotulo"])}{virgula} {esc(nome)}</summary>'
                          + "".join(f"<p>{esc(t)}</p>" for t in l["linhas"])
                          + f'<p class="fonte-lei">{esc(l["diploma"])}, no <a href="{esc(l["fonte"])}" rel="noopener">{fonte}</a>, em {DATA_AVISO}.'
                          '<span class="ciencia"> Acréscimo posterior, fora da tese.</span></p></details>')
        return "".join(partes)

    def secao(x):
        modos = " ".join(f"modo-{m}" for m in x["modos"])
        if 1 in x["modos"] and 2 not in x["modos"]:
            modos += " modo-2"
        nota = x["campo"] == "nota"
        extra = ' nota-autor" data-arq="acréscimo posterior · fora do texto da tese de 2026' if nota else ""
        rot = f'<p class="sobrelinha">Nota do autor · {DATA_AVISO}</p>' if nota else ""
        pars = [f"<p>{esc(t)}</p>" for t in x["paragrafos"]]
        if x["campo"] in esquemas_aviso:
            ident, depois = esquemas_aviso[x["campo"]]
            pars.insert(min(depois, len(pars)), esquemas.esquema(ident, prefixo, esc, pg, expansao))
        impacto = "".join(f'<aside class="caixa-citacao"><blockquote class="citacao impacto"><p>{esc(q["texto"])}{pg(q["ref"], prefixo, q["texto"])}</p></blockquote></aside>'
                          for q in x["impacto"])
        fontes = ""
        if x["fontes"]:
            fontes = (f'<details class="caso-fontes"><summary>Fontes desta parte ({len(x["fontes"])})</summary><ul class="siga-fontes">' + "".join(
                f'<li><a href="{esc(u)}" rel="noopener">{esc(t)}</a>{(" · " + link_copia(u)) if link_copia(u) else ""}</li>' for t, u in x["fontes"])
                + "</ul></details>")
        gavetas = leis_html(x["lei"])
        if gavetas and x["modos"] == [0]:
            gavetas = "<!--sem-lei-->" + gavetas + "<!--/sem-lei-->"
        return (f'<section class="ext em-modo {modos} aviso-{x["campo"]}{extra}">{rot}<h2 class="pergunta-secao" id="{x["campo"]}">{esc(x["pergunta"])}</h2>'
                + "".join(pars) + impacto + gavetas + fontes + expansao(x["citacoes"], prefixo) + "</section>")

    def valor(v):
        m = re.fullmatch(r"\[(.+?)\]\((.+?)\)", v)
        return f'<a href="{prefixo}{esc(m.group(2))}">{esc(m.group(1))}</a>' if m else esc(v)
    ficha = (f'<dl class="aviso-ficha" data-arq="estado da teoria · acréscimo posterior, de {DATA_AVISO_CURTA}">'
             + "".join(f'<div{(" data-arq=" + chr(34) + esc(arq) + chr(34)) if arq else ""}><dt>{esc(r)}</dt><dd>{valor(v)}</dd></div>'
                       for r, v, arq in A["ficha"]) + "</dl>"
             + (f'<p class="aviso-autoria">{valor(A["autoria"])}</p>' if A["autoria"] else ""))
    compartilhar = ('<p class="compartilhar"><button type="button" class="botao compartilhar-botao" hidden>Compartilhar esta página</button>'
                    '<span class="compartilhar-status" role="status" aria-live="polite"></span></p>')
    # As saídas do leigo valem em todos os modos. As da Doutrina e da Ciência ficam escondidas na Informação.
    leigo = [(COMO_RECLAMAR["titulo"] if COMO_RECLAMAR else "Como reclamar", f"{prefixo}como-reclamar/")]
    if "muita-gente" in PROBLEMAS:
        leigo.append((PROBLEMAS["muita-gente"]["titulo"], f"{prefixo}problemas/muita-gente/"))
    leigo.append((TITULO_PROBLEMAS, f"{prefixo}problemas/"))
    if ALEM:
        leigo.append(("Quando não é relação de consumo, a lei continua protegendo?", f"{prefixo}alem-do-consumo/"))
    tecnico = [("Tutela coletiva sob auditabilidade aberta", f"{prefixo}plataformas/tutela-coletiva/"),
               ("As onze situações, com dever, prova e consequência", f"{prefixo}roteiro/"), ("Legislação citada, em texto integral", f"{prefixo}legislacao/")]
    saidas = ('<nav class="ext saidas" aria-label="Para onde seguir?"><p class="rotulo-ext">Para onde seguir?</p><ul class="partes-curtas">'
              + "".join(f'<li><a href="{h}">{esc(r)}</a></li>' for r, h in leigo)
              + "".join(f'<li class="interno"><a href="{h}">{esc(r)}</a></li>' for r, h in tecnico) + "</ul></nav>")
    corpo = (f'<article class="folha alem-pagina aviso-pagina">'
             f'<p class="sobrelinha-ext"><a href="{prefixo}problemas/#porta-comum">Provar e reclamar</a> · <a href="{prefixo}como-reclamar/">Como reclamar</a> · '
             + marca_acrescimo(DATA_AVISO_CURTA, f"Página acrescentada em {DATA_AVISO}.") + '</p>'
             f'<header class="folha-cabeca ext-cabeca"><h1>{esc(A["titulo"])}</h1></header>'
             f'<section class="ext abertura-problema">' + "".join(f"<p>{esc(t)}</p>" for t in A["abertura"]) + '</section>'
             + ficha + "".join(secao(x) for x in A["secoes"]) + compartilhar + saidas + "</article>")
    jsonld = {"@context": "https://schema.org", "@type": "Article", "headline": A["titulo"], "inLanguage": "pt-BR", "url": f"{BASE}/aviso/",
              "dateModified": "2026-11-29", "isBasedOn": BASE + "/#tese", "author": {"@type": "Person", "name": "Victor Luiz Pereira de Andrade"}}
    destino = SAIDA / "aviso"
    destino.mkdir(parents=True, exist_ok=True)
    (destino / "index.html").write_text(
        pagina(f'{A["titulo"]} · O estado da teoria, a tutela coletiva, o Procon e o Ministério Público · Lex Plataformae',
               "Em que pé está a teoria, quando o caso entra, por que reclamar junto funciona melhor e o que o Procon e o Ministério Público podem fazer.",
               corpo, prefixo, "aviso/", jsonld, camada="mista", imagem="aviso"),
        encoding="utf-8")


# Ampliações ligadas. Cada acréscimo posterior à tese aparece nas páginas que tratam do mesmo assunto, e não só na própria página.
# Revisão integral de 24/11/2026, por ordem do autor, depois de ele não achar a autometria no vocabulário.
# Na Informação o link leva o título leigo da página. Na Doutrina e na Ciência leva o nome e uma frase.
AMPLIACOES = [
    # Demonstração interativa, Etapa 6 do plano de 09/12/2026.
    {"id": "demonstracao", "href": "demonstracao/", "ancora": "", "data": "10/12/2026", "explica": "Acréscimo posterior, de 10 de dezembro de 2026.",
     "leigo": "O que acontece do outro lado da tela?",
     "nome": "Demonstração, a loja fictícia",
     "frase": "A compra vista pela vitrine e pelo painel, a atualização que guarda o nome e troca a função, e o custo de sair.",
     "paginas": ["problemas/item-alterado/", "problemas/sair/", "caminho/a-mudanca/", "conceitos/equivalencia-de-valor-funcional/",
                 "conceitos/vulnerabilidade-semiotica/", "conceitos/auditabilidade-aberta/", "doutrina/equivalencia/", "objecoes/"]},
    {"id": "oifg", "href": "alem-do-consumo/", "ancora": "#o-que-e", "data": "15/11/2026", "explica": "Acréscimo posterior, de 15 de novembro de 2026.",
     "leigo": "Quando não é relação de consumo, a lei continua protegendo?",
     "nome": "Objeto Imaterial de Fruição Governada (OIFG)",
     "frase": "O gênero civil de que o OIC é a espécie consumerista, para quem depende de uma plataforma sem ser consumidor.",
     "paginas": ["problemas/vendo-na-plataforma/", "problemas/trabalho-por-app/", "problemas/loja-virtual/", "plataformas/consumidor-equiparado/",
                 "plataformas/infraestrutura-e-intermediacao/", "plataformas/produtividade-gig-economy/", "doutrina/objeto/", "doutrina/vulnerabilidade/",
                 "conceitos/oic/", "conceitos/feixe-de-fruicao-governada/", "doutrina/"]},
    {"id": "autometria", "href": "saida-responsavel/", "ancora": "#criterio", "data": "24/11/2026", "explica": "Acréscimo posterior, de 24 de novembro de 2026.",
     "leigo": "Se a plataforma vai embora, quanto tempo ela deve dar?",
     "nome": "Autometria",
     "frase": "O critério que mede os deveres do fornecedor pelas escolhas que ele mesmo fez, a começar pelo encerramento do serviço.",
     "paginas": ["problemas/sair/", "problemas/historia-perdida/", "caminho/a-lei/", "direitos/j/", "roteiro/j/", "doutrina/propriedade-intelectual/",
                 "doutrina/remedios/", "doutrina/ordem-constitucional/", "doutrina/ordem-constitucional/2/", "doutrina/lei-da-plataforma/",
                 "doutrina/equivalencia/", "doutrina/"]},
    # Aviso do estado da teoria, de 29/11/2026, nas páginas sobre reclamar, provar e agir em nome de todos.
    {"id": "aviso", "href": "aviso/", "ancora": "", "data": "29/11/2026", "explica": "Acréscimo posterior, de 29 de novembro de 2026.",
     "leigo": "Isso já vale na Justiça?",
     "nome": "Estado da teoria e tutela coletiva",
     "frase": "A página reúne os requisitos de incidência, a preferência pela tutela coletiva e o papel do Ministério Público e do Procon.",
     "paginas": ["como-reclamar/", "problemas/muita-gente/", "problemas/prova/", "problemas/reclamacao-some/", "direitos/", "direitos/k/",
                 "roteiro/", "plataformas/tutela-coletiva/", "conceitos/oic/", "doutrina/prova/", "doutrina/remedios/"]},
    # Casos comentados, desde 25/11/2026. Cada caso aparece nas páginas do mesmo assunto.
    {"id": "caso-impressora-hp", "href": "casos/impressora-hp/", "ancora": "", "data": "25/11/2026", "explica": "Caso comentado em 25 de novembro de 2026.",
     "leigo": "Comprei a impressora. Quem decide que cartucho ela aceita?",
     "nome": "Caso comentado, a impressora da HP",
     "frase": "O bloqueio de cartuchos por atualização, lido pela equivalência de valor funcional e pela venda casada funcional.",
     "paginas": ["problemas/programa-no-aparelho/", "problemas/servico-piorou/", "problemas/regras-escondidas/", "doutrina/equivalencia/", "doutrina/ilicito/", "conceitos/equivalencia-de-valor-funcional/", "conceitos/teleologia-abusiva/", "conceitos/ilicito-de-arquitetura/", "doutrina/propriedade-intelectual/", "conceitos/oic/", "conceitos/feixe-de-fruicao-governada/", "conceitos/dano-arquitetura/", "conceitos/funcao-social-da-pi/", "conceitos/recomposicao-funcional/", "conceitos/autometria/", "conceitos/auditabilidade-aberta/", "doutrina/objeto/", "doutrina/remedios/", "plataformas/concorrencia/", "direitos/a/", "direitos/f/", "direitos/j/", "roteiro/a/", "roteiro/f/", "roteiro/j/"]},
    {"id": "caso-grindr-idade", "href": "casos/grindr-idade/", "ancora": "", "data": "02/12/2026", "explica": "Caso comentado em 2 de dezembro de 2026.",
     "leigo": "O aplicativo diz que só entra adulto. Quem confere a idade de quem está lá?",
     "nome": "Caso comentado, a conferência de idade no aplicativo de encontros",
     "frase": "A confiança produzida pelo desenho, a frequência da conferência como escolha de arquitetura e o risco que o fornecedor organiza.",
     "paginas": ["problemas/perfil-falso/", "problemas/servico-adulto/", "problemas/crianca/", "problemas/loja-virtual/", "plataformas/administracao-de-confianca/", "plataformas/infraestrutura-e-intermediacao/", "doutrina/vulnerabilidade/", "doutrina/prova/", "doutrina/remedios/", "conceitos/vulnerabilidade-semiotica/", "conceitos/auditabilidade-aberta/", "siga/selo/", "conceitos/integridade-pessoal/", "conceitos/transparencia-performatica/", "conceitos/autometria/", "doutrina/bens-protegidos/", "direitos/b/", "direitos/i/", "roteiro/b/", "roteiro/i/"]},
    {"id": "caso-wild-rift-partidas", "href": "casos/wild-rift-partidas/", "ancora": "", "data": "09/12/2026", "explica": "Caso comentado em 9 de dezembro de 2026.",
     "leigo": "A vitória fácil depois de uma sequência ruim. Você ganhou, ou deixaram você ganhar?",
     "nome": "Caso comentado, as partidas e as ofertas do Wild Rift",
     "frase": "Uma denúncia tratada como hipótese, lida pelo pareamento opaco, pela publicidade enganosa por arquitetura e pela oferta que escolhe a hora.",
     "paginas": ["problemas/promessa/", "problemas/pressa/", "problemas/prova/", "problemas/sorteio/", "doutrina/informacao/", "doutrina/auditabilidade/", "doutrina/prova/", "conceitos/antecipacao-hipercuratorial/", "conceitos/vulnerabilidade-semiotica/", "conceitos/auditabilidade-aberta/", "conceitos/teleologia-abusiva/", "conceitos/publicidade-enganosa-por-arquitetura/", "conceitos/oic/", "conceitos/ilicito-de-arquitetura/", "conceitos/teleologia-arquitetural/", "conceitos/dano-arquitetura/", "conceitos/cativeiro-identitario/", "conceitos/recomposicao-funcional/", "conceitos/autometria/", "plataformas/funcionalidade-cognitiva/", "doutrina/economia/", "direitos/b/", "direitos/d/", "direitos/i/", "roteiro/b/", "roteiro/d/", "roteiro/i/"]},
    {"id": "caso-last-chaos-pet", "href": "casos/last-chaos-pet/", "ancora": "", "data": "11/12/2026", "explica": "Caso comentado em 11 de dezembro de 2026.",
     "leigo": "Quem desenha a janela de troca responde pelo golpe que acontece nela?",
     "nome": "Caso comentado, a janela de troca entre usuários",
     "frase": "O golpe entre usuários lido pelo canal de troca que a plataforma desenha, pela prova que ela guarda e pela função que se recompõe, a partir de um caso antigo de jogo.",
     "paginas": ["problemas/loja-virtual/", "problemas/prova/", "problemas/muita-gente/", "doutrina/prova/", "conceitos/vulnerabilidade-semiotica/", "conceitos/ilicito-de-arquitetura/", "conceitos/auditabilidade-aberta/", "conceitos/equivalencia-de-valor-funcional/", "conceitos/oic/", "conceitos/feixe-de-fruicao-governada/", "conceitos/continuidade-biografica/", "conceitos/recomposicao-funcional/", "conceitos/dano-arquitetura/", "plataformas/administracao-de-confianca/", "plataformas/consumidor-equiparado/", "plataformas/infraestrutura-e-intermediacao/", "doutrina/remedios/", "direitos/h/", "direitos/i/", "roteiro/h/", "roteiro/i/"]},
    {"id": "caso-cota-esgotada", "href": "casos/cota-esgotada/", "ancora": "", "data": "19/12/2026", "explica": "Caso comentado em 19 de dezembro de 2026.",
     "leigo": "A cota acabou. Por que ficou mais difícil ler o que já estava pronto?",
     "nome": "Caso comentado, a cota esgotada que cobre a leitura",
     "frase": "O limite legítimo de processamento executado de modo a degradar a consulta do que já foi entregue, lido pela escassez corrosiva, pelo ilícito de arquitetura e pela equivalência de valor funcional.",
     "paginas": ["problemas/assistente/", "problemas/pressa/", "problemas/servico-piorou/", "conceitos/oic/", "conceitos/ilicito-de-arquitetura/", "conceitos/teleologia-abusiva/", "conceitos/vulnerabilidade-semiotica/", "conceitos/equivalencia-de-valor-funcional/", "conceitos/auditabilidade-aberta/", "conceitos/antecipacao-hipercuratorial/", "conceitos/feixe-de-fruicao-governada/", "plataformas/funcionalidade-cognitiva/", "doutrina/remedios/"]},
    {"id": "caso-retrospectiva-lol", "href": "casos/retrospectiva-lol/", "ancora": "", "data": "18/12/2026", "explica": "Caso comentado em 18 de dezembro de 2026.",
     "leigo": "A retrospectiva do ano parece um presente. O que você autorizou para recebê-la?",
     "nome": "Caso comentado, a retrospectiva anual do League of Legends",
     "frase": "A autorização de propaganda que parece a chave do próprio histórico, lida pelo consentimento viciado por sentido e pela plataforma que aprende a ler quem frui.",
     "paginas": ["problemas/regras-escondidas/", "problemas/promessa/", "problemas/prova/", "doutrina/vulnerabilidade/", "doutrina/informacao/", "conceitos/consentimento-viciado-por-sentido/", "conceitos/vulnerabilidade-semiotica/", "conceitos/cativeiro-identitario/", "conceitos/auditabilidade-aberta/", "conceitos/integridade-pessoal/", "conceitos/continuidade-biografica/", "conceitos/transparencia-performatica/", "conceitos/antecipacao-hipercuratorial/", "conceitos/lex-plataformae/", "plataformas/consumidor-equiparado/", "doutrina/bens-protegidos/", "direitos/b/", "direitos/c/", "roteiro/b/", "roteiro/c/"]},
    {"id": "caso-explicou-e-nao-orientou", "href": "casos/explicou-e-nao-orientou/", "ancora": "", "data": "16/12/2026", "explica": "Caso comentado em 16 de dezembro de 2026.",
     "leigo": "As regras estão publicadas. Por que você ainda não sabe com quem joga?",
     "nome": "Denúncia em exame, a transparência performática do pareamento",
     "frase": "Regras publicadas em pedaços, em versões diferentes e sem o essencial, lidas pela transparência performática e pela auditabilidade aberta.",
     "paginas": ["problemas/regras-escondidas/", "problemas/prova/", "doutrina/informacao/", "doutrina/auditabilidade/", "conceitos/transparencia-performatica/", "conceitos/vulnerabilidade-semiotica/", "conceitos/auditabilidade-aberta/", "conceitos/lex-plataformae/", "conceitos/teleologia-arquitetural/", "plataformas/funcionalidade-cognitiva/", "direitos/c/", "direitos/e/", "direitos/i/", "roteiro/c/", "roteiro/e/", "roteiro/i/"]},
    {"id": "caso-partidas-com-robos", "href": "casos/partidas-com-robos/", "ancora": "", "data": "16/12/2026", "explica": "Caso comentado em 16 de dezembro de 2026.",
     "leigo": "Quantos dos seus adversários são gente de verdade?",
     "nome": "Denúncia em exame, os robôs não declarados nas partidas",
     "frase": "Denúncias sobre sete jogos tratadas como hipótese, lidas pelo pareamento opaco e pela publicidade enganosa por arquitetura.",
     "paginas": ["problemas/promessa/", "problemas/prova/", "problemas/muita-gente/", "doutrina/informacao/", "doutrina/auditabilidade/", "conceitos/vulnerabilidade-semiotica/", "conceitos/oic/", "conceitos/publicidade-enganosa-por-arquitetura/", "conceitos/teleologia-arquitetural/", "conceitos/antecipacao-hipercuratorial/", "conceitos/cativeiro-identitario/", "conceitos/auditabilidade-aberta/", "direitos/d/", "direitos/i/", "roteiro/d/", "roteiro/i/"]},
    {"id": "caso-dificuldade-calibrada", "href": "casos/dificuldade-calibrada/", "ancora": "", "data": "16/12/2026", "explica": "Caso comentado em 16 de dezembro de 2026.",
     "leigo": "A fase ficou difícil, ou ficou difícil para você?",
     "nome": "Denúncia em exame, a dificuldade ajustada ao jogador",
     "frase": "O ajuste dinâmico de dificuldade lido pela finalidade a que serve e pela teleologia abusiva.",
     "paginas": ["problemas/pressa/", "problemas/sorteio/", "doutrina/ilicito/", "conceitos/teleologia-abusiva/", "conceitos/antecipacao-hipercuratorial/", "conceitos/vulnerabilidade-semiotica/", "conceitos/publicidade-enganosa-por-arquitetura/", "conceitos/teleologia-arquitetural/", "conceitos/auditabilidade-aberta/", "conceitos/cativeiro-identitario/", "doutrina/informacao/", "doutrina/economia/", "direitos/b/", "direitos/h/", "roteiro/b/", "roteiro/h/"]},
    {"id": "caso-preco-por-perfil", "href": "casos/preco-por-perfil/", "ancora": "", "data": "16/12/2026", "explica": "Caso comentado em 16 de dezembro de 2026.",
     "leigo": "O preço que aparece para você é o mesmo que aparece para os outros?",
     "nome": "Denúncia em exame, a oferta que muda conforme a conta",
     "frase": "Oferta personalizada, desconto para quem desiste e compra recusada, com o que já se confirma e o que falta comparar.",
     "paginas": ["problemas/pressa/", "problemas/moeda/", "problemas/loja-virtual/", "conceitos/antecipacao-hipercuratorial/", "conceitos/autometria/", "conceitos/vulnerabilidade-semiotica/", "conceitos/ilicito-de-arquitetura/", "conceitos/teleologia-abusiva/", "conceitos/auditabilidade-aberta/", "doutrina/informacao/", "doutrina/economia/", "plataformas/infraestrutura-e-intermediacao/", "direitos/b/", "direitos/d/", "roteiro/b/", "roteiro/d/"]},
    {"id": "caso-reembolso-punido", "href": "casos/reembolso-punido/", "ancora": "", "data": "16/12/2026", "explica": "Caso comentado em 16 de dezembro de 2026.",
     "leigo": "Pediu o dinheiro de volta. A conta pode ser punida por isso?",
     "nome": "Denúncia em exame, a conta punida pelo reembolso",
     "frase": "A dedução maior que a entrega e o bloqueio da conta, a partir de regras publicadas pelas próprias empresas.",
     "paginas": ["problemas/conta-bloqueada/", "problemas/moeda/", "problemas/crianca/", "doutrina/remedios/", "conceitos/oic/", "conceitos/feixe-de-fruicao-governada/", "conceitos/equivalencia-de-valor-funcional/", "conceitos/teleologia-abusiva/", "conceitos/continuidade-biografica/", "conceitos/recomposicao-funcional/", "conceitos/lex-plataformae/", "doutrina/objeto/", "direitos/g/", "direitos/k/", "roteiro/g/", "roteiro/k/"]},
    {"id": "caso-direito-de-recusar", "href": "casos/direito-de-recusar/", "ancora": "", "data": "16/12/2026", "explica": "Caso comentado em 16 de dezembro de 2026.",
     "leigo": "Quem trabalha por aplicativo pode mesmo dizer não?",
     "nome": "Denúncia em exame, a recusa no trabalho por aplicativo",
     "frase": "A recusa que tem consequência oculta, a gorjeta fora da oferta e a ferramenta que informa, lidas como regime de fornecimento.",
     "paginas": ["problemas/trabalho-por-app/", "problemas/prova/", "plataformas/produtividade-gig-economy/", "alem-do-consumo/", "conceitos/auditabilidade-aberta/", "conceitos/ilicito-de-arquitetura/", "conceitos/teleologia-abusiva/", "conceitos/autometria/", "conceitos/transparencia-performatica/", "conceitos/lex-plataformae/", "doutrina/lei-da-plataforma/", "plataformas/consumidor-equiparado/", "direitos/c/", "direitos/g/", "roteiro/c/", "roteiro/g/"]},
    {"id": "caso-sinais-do-celular", "href": "casos/sinais-do-celular/", "ancora": "", "data": "16/12/2026", "explica": "Caso comentado em 16 de dezembro de 2026.",
     "leigo": "O que o aplicativo fica sabendo sobre o resto do seu celular?",
     "nome": "Denúncia em exame, os sinais que o aparelho entrega",
     "frase": "A coleta inesperada lida pela informação devida, pela finalidade e pelo uso do perfil para governar a decisão.",
     "paginas": ["problemas/regras-escondidas/", "problemas/rede-social/", "doutrina/auditabilidade/", "conceitos/auditabilidade-aberta/", "conceitos/integridade-pessoal/", "conceitos/antecipacao-hipercuratorial/", "conceitos/transparencia-performatica/", "conceitos/vulnerabilidade-semiotica/", "doutrina/bens-protegidos/", "doutrina/informacao/", "direitos/b/", "direitos/c/", "roteiro/b/", "roteiro/c/"]},
]


# Obras anteriores à tese, integradas em 18/12/2026 por ordem do autor (ferramentas/gerar_obras.py).
AMPLIACOES += gerar_obras.AMPLIACOES
for _a in AMPLIACOES:
    _slug = _a["href"][len("casos/"):-1] if _a["href"].startswith("casos/") else None
    if _slug in gerar_obras.CASOS_FICHAS:
        _a["paginas"] = _a["paginas"] + [x for x in gerar_obras.CASOS_FICHAS[_slug] if x not in _a["paginas"]]
OBRAS_URLS = []

def ampliacoes_da_pagina(caminho, prefixo):
    """Leia também separado por tipo, com uma marca de acréscimo por grupo e não por item. Ordem do autor de 19/12/2026."""
    itens = [a for a in AMPLIACOES if caminho in a["paginas"] and (a["id"] != "oifg" or ALEM) and (a["id"] != "autometria" or SAIDA_RESP) and (a["id"] != "aviso" or AVISO)
             and (not a["id"].startswith("caso-") or any(a["href"] == f'casos/{c["meta"]["slug"]}/' for c in CASOS))]
    if not itens:
        return ""
    def grupo(a):
        if a["id"].startswith("caso-"):
            return 0
        if a["id"].startswith(("obra-", "conceito-")):
            return 1
        return 2
    rotulos = ("Casos que mostram isso", "Das obras anteriores", "Leia também")
    explica = ("Casos comentados depois da tese.", "Obras anteriores à tese e conceitos que nasceram nelas, ligados ao site depois da tese.", "Acréscimos posteriores à tese.")
    def li(a):
        obra = a["href"].split("/")[0] if a["href"].split("/")[0] in gerar_obras.OBRAS else next((x["obra"] for x in gerar_obras.FICHAS if a["href"] == f'conceitos/{x["id"]}/'), None)
        sel = (" " + gerar_obras.selo(obra)) if obra and a["href"].startswith("conceitos/") else ""
        return (f'<li><a href="{prefixo}{a["href"]}"><span class="em-modo modo-0">{esc(a["leigo"])}</span>'
                f'<span class="em-modo modo-1 modo-2"><b>{esc(a["nome"])}</b>. {esc(a["frase"])}</span>{sel}</a></li>')
    blocos = []
    for k in range(3):
        g_ = [a for a in itens if grupo(a) == k]
        if not g_:
            continue
        data = max((a["data"] for a in g_), key=lambda d: d.split("/")[::-1])
        blocos.append(f'<aside class="ext ampliacoes-ligadas grupo-{k}" aria-label="{rotulos[k]}" data-arq="acréscimo posterior · fora do texto da tese de 2026">'
                      f'<p class="rotulo-ext">{rotulos[k]} {marca_acrescimo(data, explica[k])}</p><ul class="partes-curtas">{"".join(li(a) for a in g_)}</ul></aside>')
    return "".join(blocos)


def _integral_de(caminho):
    """Nas obras anteriores, o Texto integral leva à própria obra, e não à tese. Ordem do autor de 19/12/2026."""
    raiz = (caminho or "").split("/")[0]
    return f"{raiz}/" if raiz in ("monografia", "dissertacao") else "tese/"


def marca_acrescimo(data_curta, texto):
    """A marca de acréscimo posterior. Só a data, pequena, e a explicação ao passar o mouse, no foco ou no toque.
    Nunca frase no meio do texto. Orientação do autor de 24/11/2026."""
    return (f'<span class="marca-acrescimo" tabindex="0" title="{esc(texto)}" data-arq="acréscimo posterior · fora do texto da tese de 2026">'
            f'<span class="so-leitor">Acréscimo posterior, de </span>{esc(data_curta)}<span class="marca-explica" role="tooltip">{esc(texto)}</span></span>')


esquemas.MARCA_ACRESCIMO = marca_acrescimo


def gerar_alem_do_consumo():
    A = ALEM
    if not A:
        return
    prefixo = "../"

    def leis_html(ids):
        return "".join(
            f'<details class="lei-texto"><summary>O que diz o {esc(A["leis"][i]["rotulo"])} do {esc(A["leis"][i]["diploma"].split(" (")[0])}</summary>'
            f'<p>{esc(A["leis"][i]["texto"])}</p><p class="fonte-lei">{esc(A["leis"][i]["diploma"])}, no site do Planalto, em {DATA_ALEM}. Acréscimo posterior, fora da tese.</p></details>'
            for i in ids if i in A["leis"])

    def secao(x):
        modos = " ".join(f"modo-{m}" for m in x["modos"])
        if 1 in x["modos"] and 2 not in x["modos"]:
            modos += " modo-2"
        extra = ' nota-autor" data-arq="acréscimo posterior · fora do texto da tese de 2026' if x["campo"] == "nota" else ""
        rot = f'<p class="sobrelinha">Nota do autor · {DATA_ALEM}</p>' if x["campo"] == "nota" else ""
        return (f'<section class="ext em-modo {modos} alem-{x["campo"]}{extra}">{rot}<h2 class="pergunta-secao" id="{x["campo"]}">{esc(x["pergunta"])}</h2>'
                + "".join(f"<p>{esc(t)}</p>" for t in x["paragrafos"]) + expansao(x["citacoes"], prefixo) + "</section>")

    corpo = (f'<article class="folha alem-pagina">'
             f'<p class="sobrelinha-ext"><a href="{prefixo}problemas/#porta-decide">A plataforma decide sobre mim</a> · <a href="{prefixo}direitos/">Seus direitos</a></p>'
             f'<header class="folha-cabeca ext-cabeca"><h1>{esc(A["titulo"])}</h1></header>'
             f'<section class="ext abertura-problema">' + "".join(f"<p>{esc(t)}</p>" for t in A["abertura"])
             + f'<p class="nota-acrescimo">Página acrescentada em {DATA_ALEM}.'
             + '<span class="ciencia"> É a primeira grande adição posterior à defesa. A tese não nomeia o Objeto Imaterial de Fruição Governada, que ela contém sem desenvolver.</span></p></section>'
             + "".join(secao(x) for x in A["secoes"])
             + saidas_html([("A plataforma decide sobre mim sem explicar", f"{prefixo}problemas/#porta-decide"), ("Vendo numa plataforma", f"{prefixo}problemas/vendo-na-plataforma/"),
                            ("Trabalho por aplicativo", f"{prefixo}problemas/trabalho-por-app/"), (esc(COMO_RECLAMAR["titulo"]) if COMO_RECLAMAR else "Como reclamar", f"{prefixo}como-reclamar/")])
             + "</article>")
    jsonld = {"@context": "https://schema.org", "@type": "Article", "headline": A["titulo"], "inLanguage": "pt-BR", "url": f"{BASE}/alem-do-consumo/",
              "dateModified": "2026-11-15", "isBasedOn": BASE + "/#tese", "author": {"@type": "Person", "name": "Victor Luiz Pereira de Andrade"}}
    destino = SAIDA / "alem-do-consumo"
    destino.mkdir(parents=True, exist_ok=True)
    (destino / "index.html").write_text(
        pagina("Quando não é relação de consumo · Código Civil, plataformas e quem vende ou trabalha nelas · Lex Plataformae",
               "Quem vende, trabalha ou monta clientela numa plataforma sem ser consumidor continua protegido pelo Código Civil, com mais exigência de prova.",
               corpo, prefixo, "alem-do-consumo/", jsonld, camada="mista", imagem="alem-do-consumo"),
        encoding="utf-8")


def gerar_saida_responsavel():
    A = SAIDA_RESP
    if not A:
        return
    prefixo = "../"

    def leis_html(ids):
        return "".join(
            f'<details class="lei-texto"><summary>O que diz o {esc(A["leis"][i]["rotulo"])} do {esc(A["leis"][i]["diploma"].split(" (")[0])}</summary>'
            f'<p>{esc(A["leis"][i]["texto"])}</p><p class="fonte-lei">{esc(A["leis"][i]["diploma"])}, no site do Planalto, em {DATA_SAIDA}.'
            f'<span class="ciencia"> Acréscimo posterior, fora da tese.</span></p></details>'
            for i in ids if i in A["leis"])

    def secao(x):
        modos = " ".join(f"modo-{m}" for m in x["modos"])
        if 1 in x["modos"] and 2 not in x["modos"]:
            modos += " modo-2"
        extra = ' nota-autor" data-arq="acréscimo posterior · fora do texto da tese de 2026' if x["campo"] == "nota" else ""
        rot = f'<p class="sobrelinha">Nota do autor · {DATA_SAIDA}</p>' if x["campo"] == "nota" else ""
        impacto = "".join(f'<aside class="caixa-citacao"><blockquote class="citacao impacto"><p>{esc(q["texto"])}{pg(q["ref"], prefixo, q["texto"])}</p></blockquote></aside>'
                          for q in x.get("impacto", []))
        return (f'<section class="ext em-modo {modos} alem-{x["campo"]}{extra}">{rot}<h2 class="pergunta-secao" id="{x["campo"]}">{esc(x["pergunta"])}</h2>'
                + "".join(f"<p>{esc(t)}</p>" for t in x["paragrafos"]) + impacto + leis_html(x["lei"]) + expansao(x["citacoes"], prefixo) + "</section>")

    corpo = (f'<article class="folha alem-pagina saida-pagina">'
             f'<p class="sobrelinha-ext"><a href="{prefixo}problemas/#porta-acesso">Perdi o acesso</a> · <a href="{prefixo}problemas/jogo-encerrado/">O serviço vai acabar</a> · '
             + marca_acrescimo("24/11/2026", "Página acrescentada em 24 de novembro de 2026.") + '</p>'
             f'<header class="folha-cabeca ext-cabeca"><h1>{esc(A["titulo"])}</h1></header>'
             f'<section class="ext abertura-problema">' + "".join(f"<p>{esc(t)}</p>" for t in A["abertura"]) + '</section>'
             + "".join(secao(x) for x in A["secoes"])
             + saidas_html([("O serviço vai acabar. O que acontece com o que eu comprei?", f"{prefixo}problemas/jogo-encerrado/"),
                            ("Quero sair e levar o que é meu", f"{prefixo}problemas/#porta-sair"),
                            ("Quando não é relação de consumo, a lei continua protegendo?", f"{prefixo}alem-do-consumo/"),
                            (esc(COMO_RECLAMAR["titulo"]) if COMO_RECLAMAR else "Como reclamar", f"{prefixo}como-reclamar/")])
             + "</article>")
    jsonld = {"@context": "https://schema.org", "@type": "Article", "headline": A["titulo"], "inLanguage": "pt-BR", "url": f"{BASE}/saida-responsavel/",
              "dateModified": "2026-11-24", "isBasedOn": BASE + "/#tese", "author": {"@type": "Person", "name": "Victor Luiz Pereira de Andrade"}}
    destino = SAIDA / "saida-responsavel"
    destino.mkdir(parents=True, exist_ok=True)
    (destino / "index.html").write_text(
        pagina("Quando a plataforma vai embora · aviso, transição e devolução medidos pelas escolhas da empresa · Lex Plataformae",
               "Quem vendeu plano de um ano ou manteve o serviço por anos responde por uma saída na mesma medida, com aviso, transição e devolução.",
               corpo, prefixo, "saida-responsavel/", jsonld, camada="mista", imagem="saida-responsavel"),
        encoding="utf-8")


def gerar_autometria():
    """A entrada própria da autometria no Vocabulário, Etapa 3 do plano de 09/12/2026. Página da Doutrina, como as fichas.
    Nenhuma frase nasce aqui. A entrada reúne o começo das seções da Saída responsável, com os mesmos trechos, e leva à página inteira.
    A Informação não usa o nome autometria, e escolher Informação leva à página da Saída responsável."""
    A = SAIDA_RESP
    if not A:
        return
    prefixo = "../../"
    sec = {x["campo"]: x for x in A["secoes"]}
    alvo = f"{prefixo}saida-responsavel/"

    def parte(campo_, rotulo, n=1, modos="modo-1 modo-2", de=0, ident=None):
        x = sec.get(campo_)
        if not x:
            return ""
        impacto = "".join(f'<aside class="caixa-citacao"><blockquote class="citacao impacto"><p>{esc(q["texto"])}{pg(q["ref"], prefixo, q["texto"])}</p></blockquote></aside>'
                          for q in x.get("impacto", [])[:1])
        if de:
            impacto = ""
        # Na definição, o trecho da reciprocidade (p. 350) fica para a origem da medida, que é onde ele explica.
        cits = x["citacoes"][:1] if de else (x["citacoes"][1:3] if campo_ == "criterio" else x["citacoes"][:2])
        return (f'<section class="ext em-modo {modos} autometria-{campo_}"><h2 id="{ident or campo_}">{esc(rotulo)}</h2>'
                + "".join(f"<p>{esc(t)}</p>" for t in x["paragrafos"][de:de + n]) + impacto + expansao(cits, prefixo)
                + (f'<p class="ver-mais"><a href="{alvo}#{campo_}">{esc(x["pergunta"])}</a></p>' if not de else "") + "</section>")

    corpo = (f'<article class="folha autometria-pagina">'
             f'<p class="sobrelinha-ext"><a href="../">Vocabulário</a> · '
             + marca_acrescimo("24/11/2026", "Nome acrescentado em 24 de novembro de 2026, fora do texto da tese.") + '</p>'
             '<header class="folha-cabeca"><h1>Autometria</h1>'
             '<p class="folha-lema">O critério que mede os deveres do fornecedor pelas escolhas que ele mesmo fez.</p></header>'
             + parte("criterio", "Definição", 1) + parte("criterio", "De onde vem a medida", 2, de=1, ident="origem")
             + parte("contratual", "A régua da vinculação contratual") + parte("material", "A régua da vinculação material")
             + parte("limites", "Limites") + parte("alem", "Além do encerramento")
             + parte("lugar", "Lugar entre os conceitos", 2, "modo-2") + parte("nome", "O nome", 1, "modo-2")
             + saidas_html([("A página inteira, com as duas réguas e o texto de lei", alvo),
                            ("Objeto Imaterial de Fruição Governada", f"{prefixo}alem-do-consumo/"),
                            ("Vocabulário", "../")])
             + "</article>")
    destino = SAIDA / "conceitos" / "autometria"
    destino.mkdir(parents=True, exist_ok=True)
    jsonld = {"@context": "https://schema.org", "@type": "DefinedTerm", "name": "Autometria", "inLanguage": "pt-BR",
              "description": "Critério pelo qual a extensão dos deveres do fornecedor se mede pelas escolhas que ele próprio faz ao organizar a atividade.",
              "url": f"{BASE}/conceitos/autometria/", "inDefinedTermSet": BASE + "/#atlas", "dateCreated": "2026-11-24"}
    (destino / "index.html").write_text(
        pagina("Autometria · os deveres do fornecedor medidos pelas escolhas dele · Lex Plataformae",
               "Autometria é o critério pelo qual os deveres do fornecedor se medem pelas escolhas que ele próprio faz ao organizar a atividade.",
               corpo, prefixo, "conceitos/autometria/", jsonld, camada="interna", superficie=alvo), encoding="utf-8")


# Casos comentados. Seção de notícias comentadas, acréscimo de 25/11/2026, por ordem do autor, que mandou rascunhar a seção
# e montar a primeira edição. Capa em conteudo/casos-comentados.md e um arquivo por caso em conteudo/casos/.
# Cada caso separa o fato confirmado da versão que circula e lê o caso pelo direito brasileiro. As fontes ficam à vista em todos os modos.
def carregar_caso(arq):
    """Lê um arquivo no formato de alem-do-consumo.md, com `fonte: título | endereço` por seção e o bloco `## meta`."""
    if not arq.exists():
        return None
    dados = {"titulo": "", "abertura": [], "secoes": [], "meta": {}}
    bloco, atual = None, None
    for linha in arq.read_text(encoding="utf-8").splitlines():
        if linha.startswith("## "):
            bloco, atual = linha[3:].strip(), None
            continue
        if not linha.strip() or bloco is None:
            continue
        if bloco == "meta":
            k, _, v = linha.partition(":")
            dados["meta"][k.strip()] = v.strip()
            continue
        if bloco != "pagina":
            continue
        if linha.startswith("### "):
            nome, _, resto = linha[4:].strip().partition(" ")
            if nome in ("titulo", "abertura"):
                atual = nome
            else:
                modos, _, pergunta = resto.partition(" ")
                atual = {"campo": nome, "modos": [int(m) for m in modos.split(",")], "pergunta": pergunta.strip(),
                         "paragrafos": [], "citacoes": [], "impacto": [], "fontes": [], "ordem": []}
                dados["secoes"].append(atual)
            continue
        if atual == "titulo":
            dados["titulo"] = (dados["titulo"] + " " + linha.strip()).strip()
        elif atual == "abertura":
            dados["abertura"].append(linha.strip())
        elif isinstance(atual, dict):
            m = re.match(r"^>(!?) (.+?) \((p\. [\d\-]+)\)\s*$", linha)
            if m:
                q = {"texto": m.group(2), "ref": m.group(3)}
                atual["impacto" if m.group(1) else "citacoes"].append(q)
                atual["ordem"].append(("impacto" if m.group(1) else "citacao", q))
            elif linha.startswith("fonte:"):
                t, _, u = linha[6:].partition("|")
                atual["fontes"].append((t.strip(), u.strip()))
            elif linha.startswith("quadro:"):
                # Quadro de vídeo de terceiro, a título de citação, desde 16/12/2026. `quadro: arquivo | vídeo | legenda`.
                atual["ordem"].append(("quadro", [v.strip() for v in linha[7:].split("|", 2)]))
            else:
                atual["paragrafos"].append(linha.strip())
                atual["ordem"].append(("p", linha.strip()))
    return dados


# Quem investiga, desde 16/12/2026, por ordem do autor. Pessoas que publicam denúncias sobre aplicativos, com os vídeos de cada uma
# e o caso em que cada vídeo foi examinado. Texto e lista em conteudo/investigadores.json.
INVESTIGA = json.loads((RAIZ / "conteudo" / "investigadores.json").read_text(encoding="utf-8"))
INVESTIGADORES = {i["slug"]: i for i in INVESTIGA["investigadores"]}
# O vídeo de que sai cada quadro, pelo nome curto que os casos usam.
VIDEO_DO_QUADRO = {"freefire": "DglaJIFB5yn", "mlbb": "Dg3ZMwMBQZy", "honor": "Dg_GUnWhVUC", "clash": "Dg5Nf1jhO94", "candy": "DgQ02TYB_AL",
                   "royalkingdom": "Dgi41WVBFFK", "monopoly": "DgbJDH4hqGY", "brawl": "DgxfWMshFH-", "temu": "Dg2sb8mhsue",
                   "dramabox": "DgqiPZ9hrtU", "efootball": "Dg0ENTghR4Q", "ubermotor": "Dg8kykeB-w-", "99": "Dg02oUDB9Ne",
                   "ifoodentrega": "Dg-fmBfBIXn", "mercadolivre": "Dgp2f7fBP8O", "kwai": "DgyPEF8BmV6", "tiktok": "DgOW8dcBvPf",
                   "wildrift": "Dgu6ezPxKUk", "lol": "DhA6dxXh8j3"}


def quadro_html(q, prefixo):
    """O quadro citado, com o link do vídeo. O autor e a ressalva da licença ficam uma vez só, no aviso do alto da página. Sem rosto e sem nome de terceiro."""
    arquivo, video, legenda = q
    from PIL import Image
    with Image.open(RAIZ / "site" / "quadros" / f"{arquivo}.webp") as im:
        larg, alt = im.size
    return (f'<figure class="quadro-citado"><img src="{prefixo}assets/quadros/{arquivo}.webp" alt="{esc(legenda)}" width="{larg}" height="{alt}" loading="lazy" decoding="async">'
            f'<figcaption>{esc(legenda)} <a class="quadro-credito" href="https://www.instagram.com/reel/{VIDEO_DO_QUADRO[video]}/" rel="noopener">Ver o vídeo</a></figcaption></figure>')


CASOS_CAPA = carregar_caso(RAIZ / "conteudo" / "casos-comentados.md")
CASOS = sorted((c for c in (carregar_caso(a) for a in sorted((RAIZ / "conteudo" / "casos").glob("*.md"))) if c and c["meta"].get("slug")),
               key=lambda c: c["meta"].get("data", ""), reverse=True) if (RAIZ / "conteudo" / "casos").exists() else []


def _data_curta(iso):
    a, m, d = iso.split("-")
    return f"{d}/{m}/{a}"


def _data_longa(iso):
    meses = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]
    a, m, d = iso.split("-")
    return f"{int(d)} de {meses[int(m) - 1]} de {a}"


def _secao_caso(x, prefixo):
    modos = " ".join(f"modo-{m}" for m in x["modos"])
    if 1 in x["modos"] and 2 not in x["modos"]:
        modos += " modo-2"
    corpo, cits = [], []

    def solta():
        if cits:
            corpo.append(expansao(list(cits), prefixo))
            cits.clear()
    for tipo, v in x.get("ordem", []):
        if tipo == "citacao":
            cits.append(v)
            continue
        solta()
        if tipo == "p":
            corpo.append(f"<p>{esc(v)}</p>")
        elif tipo == "quadro":
            corpo.append(quadro_html(v, prefixo))
        else:
            corpo.append(f'<aside class="caixa-citacao"><blockquote class="citacao impacto"><p>{esc(v["texto"])}{pg(v["ref"], prefixo, v["texto"])}</p></blockquote></aside>')
    solta()
    fontes = ""
    if x["fontes"]:
        # As fontes ficam recolhidas, para não pesar na leitura do leigo, e se abrem num toque. Sem script, o details funciona igual.
        fontes = (f'<details class="caso-fontes"><summary>Fontes desta parte ({len(x["fontes"])})</summary><ul class="siga-fontes">' + "".join(
            f'<li><a href="{esc(u)}" rel="noopener">{esc(t)}</a>{(" · " + link_copia(u)) if link_copia(u) else ""}</li>' for t, u in x["fontes"]) + "</ul></details>")
    return (f'<section class="ext em-modo {modos} caso-{x["campo"]}"><h2 class="pergunta-secao" id="{x["campo"]}">{esc(x["pergunta"])}</h2>'
            + "".join(corpo) + fontes + "</section>")


def _aviso_denuncia(c, prefixo):
    """O estado do caso que nasce de denúncia, à vista antes do texto."""
    if c["meta"].get("tipo") != "denuncia":
        return ""
    i = INVESTIGADORES[c["meta"]["investigador"]]
    return (f'<section class="ext denuncia-estado"><p><b>Denúncia em exame.</b> Esta página parte do que publicou <a href="{prefixo}quem-investiga/{i["slug"]}/">{esc(i["nome"])}, {esc(i["arroba"])}</a>. '
            'O que vem só dele é hipótese, porque ninguém mais repetiu a análise. O que outra fonte confirma aparece à parte. '
            'Os quadros são dos vídeos dele, citados para comentário e fora da licença CC BY 4.0 deste site.</p></section>')


def _lista_casos(casos, prefixo, rotulo):
    return (f'<nav class="ext casos-lista" aria-label="{esc(rotulo)}"><ul class="partes problemas-lista">' + "".join(
        f'<li><a href="{prefixo}casos/{c["meta"]["slug"]}/"><span class="parte-titulo">{esc(c["titulo"])}</span>'
        f'<span class="parte-resumo">{esc(c["meta"].get("resumo", ""))}</span></a>'
        f'<p class="cartao-marca">{marca_acrescimo(_data_curta(c["meta"]["data"]), "Caso comentado em " + _data_longa(c["meta"]["data"]) + ".")}</p></li>'
        for c in casos) + "</ul></nav>")


def gerar_investiga():
    """quem-investiga/ e uma página por investigador. Acréscimo posterior de 16/12/2026."""
    A, titulos = INVESTIGA, {c["meta"]["slug"]: c["titulo"] for c in CASOS}
    ps = lambda l: "".join(f"<p>{esc(t)}</p>" for t in l)

    def escreve(caminho, titulo_aba, desc, corpo, prefixo, ld):
        destino = SAIDA / caminho
        destino.mkdir(parents=True, exist_ok=True)
        (destino / "index.html").write_text(pagina(titulo_aba, desc, corpo, prefixo, caminho, ld, camada="mista", imagem="casos", lei=False), encoding="utf-8")

    prefixo = "../"
    lis = "".join(f'<li><a href="{prefixo}quem-investiga/{i["slug"]}/"><span class="parte-titulo">{esc(i["nome"])}, {esc(i["arroba"])}</span>'
                  f'<span class="parte-resumo">{esc(i["resumo"])}</span></a></li>' for i in A["investigadores"])
    corpo = (f'<article class="folha alem-pagina investiga-pagina"><p class="sobrelinha-ext"><a href="{prefixo}casos/">{esc(CASOS_CAPA["titulo"])}</a> · '
             + marca_acrescimo("16/12/2026", "Página acrescentada em 16 de dezembro de 2026.") + "</p>"
             f'<header class="folha-cabeca ext-cabeca"><h1>{esc(A["titulo"])}</h1></header><section class="ext abertura-problema">{ps(A["abertura"])}</section>'
             f'<nav class="ext casos-lista" aria-label="Quem investiga"><ul class="partes problemas-lista">{lis}</ul></nav>'
             f'<section class="ext"><h2 class="pergunta-secao" id="regras">O que quer dizer estar aqui?</h2>{ps(A["regras"])}</section>'
             + saidas_html([(CASOS_CAPA["titulo"], f"{prefixo}casos/"), ("Manifestação das plataformas", f"{prefixo}manifestacao/")]) + "</article>")
    escreve("quem-investiga/", "Quem investiga · denúncias sobre aplicativos examinadas pelo direito · Lex Plataformae",
            "Pessoas que abrem aplicativos e publicam o que acham, com a lista do que denunciaram e o caso em que cada denúncia foi examinada.",
            corpo, prefixo, {"@context": "https://schema.org", "@type": "CollectionPage", "name": A["titulo"], "inLanguage": "pt-BR", "url": f"{BASE}/quem-investiga/", "dateModified": "2026-12-16"})
    prefixo = "../../"
    for i in A["investigadores"]:
        linhas = ""
        for vid, app, tema, casos in i["videos"]:
            onde = ", ".join(f'<a href="{prefixo}casos/{s}/">{esc(titulos[s])}</a>' for s in casos) or "Ainda sem caso"
            linhas += (f'<li><p class="investiga-video"><a href="https://www.instagram.com/reel/{vid}/" rel="noopener"><b>{esc(app)}</b></a>. {esc(tema)}.</p>'
                       f'<p class="investiga-caso">{onde}</p></li>')
        meus = [c for c in CASOS if c["meta"].get("investigador") == i["slug"]]
        corpo = (f'<article class="folha alem-pagina investiga-pagina"><p class="sobrelinha-ext"><a href="{prefixo}quem-investiga/">{esc(A["titulo"])}</a> · '
                 + marca_acrescimo(_data_curta(i["desde"]), f'Página acrescentada em {_data_longa(i["desde"])}.') + "</p>"
                 f'<header class="folha-cabeca ext-cabeca"><h1>{esc(i["nome"])}, {esc(i["arroba"])}</h1></header>'
                 f'<section class="ext abertura-problema"><p>{esc(i["resumo"])}</p><p><a href="{i["perfil"]}" rel="noopener">Ver o perfil no Instagram</a></p></section>'
                 + "".join(f'<section class="ext"><h2 class="pergunta-secao" id="parte-{n}">{esc(t)}</h2><p>{esc(x)}</p></section>' for n, (t, x) in enumerate(i["texto"], 1))
                 + f'<section class="ext"><h2 class="pergunta-secao" id="casos">Que casos saíram daqui?</h2></section>' + _lista_casos(meus, prefixo, "Casos")
                 + f'<section class="ext"><h2 class="pergunta-secao" id="videos">Os vídeos, um por um</h2><ul class="investiga-lista">{linhas}</ul></section>'
                 + f'<section class="ext"><h2 class="pergunta-secao" id="correcao">Alguma coisa aqui está errada?</h2><p>{esc(A["regras"][1])}</p></section>'
                 + saidas_html([(A["titulo"], f"{prefixo}quem-investiga/"), (CASOS_CAPA["titulo"], f"{prefixo}casos/"), ("Manifestação das plataformas", f"{prefixo}manifestacao/")]) + "</article>")
        escreve(f'quem-investiga/{i["slug"]}/', f'{i["nome"]}, {i["arroba"]} · Quem investiga · Lex Plataformae', i["resumo"][:158], corpo, prefixo,
                {"@context": "https://schema.org", "@type": "CollectionPage", "name": f'{i["nome"]}, {i["arroba"]}', "inLanguage": "pt-BR",
                 "url": f'{BASE}/quem-investiga/{i["slug"]}/', "dateModified": i["desde"]})


def gerar_casos():
    if not CASOS_CAPA:
        return
    # Cada caso
    for c in CASOS:
        slug, iso = c["meta"]["slug"], c["meta"]["data"]
        prefixo = "../../"
        outros = [(o["titulo"], f'{prefixo}casos/{o["meta"]["slug"]}/') for o in CASOS if o is not c]
        corpo = (f'<article class="folha alem-pagina caso-pagina">'
                 f'<p class="sobrelinha-ext"><a href="{prefixo}casos/">{esc(CASOS_CAPA["titulo"])}</a> · '
                 + marca_acrescimo(_data_curta(iso), f"Caso comentado em {_data_longa(iso)}.") + '</p>'
                 f'<header class="folha-cabeca ext-cabeca"><h1>{esc(c["titulo"])}</h1></header>'
                 f'<section class="ext abertura-problema">' + "".join(f"<p>{esc(t)}</p>" for t in c["abertura"]) + '</section>'
                 + _aviso_denuncia(c, prefixo)
                 + "".join(_secao_caso(x, prefixo) for x in c["secoes"])
                 # Os problemas do mesmo assunto vêm do campo problemas do bloco meta de cada caso, desde 02/12/2026.
                 + saidas_html([(COMO_RECLAMAR["titulo"] if COMO_RECLAMAR else "Como reclamar", f"{prefixo}como-reclamar/")]
                               + [(PROBLEMAS[s]["titulo"], f"{prefixo}problemas/{s}/")
                                  for s in (x.strip() for x in c["meta"].get("problemas", "programa-no-aparelho, servico-piorou").split(","))
                                  if s in PROBLEMAS]
                               + [("Todos os problemas", f"{prefixo}problemas/")])
                 + f'<div class="casos-so-celular">{saidas_html(outros, "Outros casos")}</div>'
                 + "</article>")
        desc = c["meta"].get("resumo") or c["abertura"][0]
        desc = desc if len(desc) <= 158 else desc[:155].rsplit(" ", 1)[0] + "..."
        jsonld = {"@context": "https://schema.org", "@type": "Article", "headline": c["titulo"], "inLanguage": "pt-BR",
                  "url": f"{BASE}/casos/{slug}/", "datePublished": iso, "dateModified": iso, "isBasedOn": BASE + "/#tese",
                  "author": {"@type": "Person", "name": "Victor Luiz Pereira de Andrade"},
                  "citation": sorted({u for x in c["secoes"] for _, u in x["fontes"]})}
        destino = SAIDA / "casos" / slug
        destino.mkdir(parents=True, exist_ok=True)
        (destino / "index.html").write_text(
            pagina(f'{c["titulo"]} · Casos comentados · Lex Plataformae', desc, corpo, prefixo, f"casos/{slug}/", jsonld, camada="mista",
                   imagem=f"casos-{slug}", irmas=(CASOS_CAPA["titulo"], [(esc(o["titulo"]), f'{prefixo}casos/{o["meta"]["slug"]}/', o is c) for o in CASOS])),
            encoding="utf-8")
    # A capa da seção
    prefixo = "../"
    A = CASOS_CAPA
    fatos = [c for c in CASOS if c["meta"].get("tipo") != "denuncia"]
    denuncias = [c for c in CASOS if c["meta"].get("tipo") == "denuncia"]
    lista = _lista_casos(fatos, prefixo, "Casos") if fatos else ""
    if denuncias:
        lista += ('<section class="ext"><h2 class="pergunta-secao" id="em-exame">Denúncias em exame</h2>'
                  '<p>Casos que partem de quem investiga aplicativos por conta própria. Cada página diz o que já se confirma e o que ainda é hipótese.</p></section>'
                  + _lista_casos(denuncias, prefixo, "Denúncias em exame")
                  + f'<p class="ext"><a class="ver-direitos" href="{prefixo}quem-investiga/">Ver quem investiga</a></p>')
    corpo = (f'<article class="folha alem-pagina casos-indice">'
             f'<p class="sobrelinha-ext">' + marca_acrescimo("25/11/2026", "Seção acrescentada em 25 de novembro de 2026.") + '</p>'
             f'<header class="folha-cabeca ext-cabeca"><h1>{esc(A["titulo"])}</h1></header>'
             f'<section class="ext abertura-problema">' + "".join(f"<p>{esc(t)}</p>" for t in A["abertura"]) + '</section>'
             + lista + (f'<p class="ext"><a class="ver-direitos" href="{prefixo}observatorio/">Ver todos os casos juntos, no observatório</a></p><p class="ext"><a class="ver-direitos" href="{prefixo}colunas/">Ler as colunas do autor no Jornal RS Connect</a></p>' if CASOS else "")
             + "".join(_secao_caso(x, prefixo) for x in A["secoes"])
             + saidas_html([(INVESTIGA["titulo"], f"{prefixo}quem-investiga/"), ("Todos os problemas", f"{prefixo}problemas/"), (COMO_RECLAMAR["titulo"] if COMO_RECLAMAR else "Como reclamar", f"{prefixo}como-reclamar/")])
             + "</article>")
    jsonld = {"@context": "https://schema.org", "@type": "CollectionPage", "headline": A["titulo"], "inLanguage": "pt-BR", "url": f"{BASE}/casos/",
              "dateModified": max([c["meta"]["data"] for c in CASOS] or ["2026-11-25"]),
              "hasPart": [{"@type": "Article", "headline": c["titulo"], "url": f'{BASE}/casos/{c["meta"]["slug"]}/'} for c in CASOS]}
    destino = SAIDA / "casos"
    destino.mkdir(parents=True, exist_ok=True)
    (destino / "index.html").write_text(
        pagina("Casos comentados · notícias sobre plataformas lidas pelo direito do consumidor · Lex Plataformae",
               "Notícias sobre plataformas e aparelhos conectados, com o fato confirmado separado da versão que circula e o que a lei brasileira diz.",
               corpo, prefixo, "casos/", jsonld, camada="mista", imagem="casos"),
        encoding="utf-8")


# Caminhos Siga, um por família de plataforma, ao lado de Siga a skin. Acréscimo de 17/11/2026, por ordem do autor.
# Texto em conteudo/siga.md. Cada caminho é uma página só, com sete partes, o caso documentado e as fontes.
def carregar_siga():
    arq = RAIZ / "conteudo" / "siga.md"
    if not arq.exists():
        return {}
    dados, cam, atual = {}, None, None
    for linha in arq.read_text(encoding="utf-8").splitlines():
        if linha.startswith("## "):
            cam = {"slug": linha[3:].strip(), "historia": "", "titulo": "", "data": "", "chamada": "", "abertura": [], "partes": [], "caso": None}
            dados[cam["slug"]] = cam
            atual = None
            continue
        if cam is None:
            continue
        if linha.startswith("### "):
            nome, _, resto = linha[4:].strip().partition(" ")
            if nome in ("historia", "titulo", "data", "chamada", "abertura"):
                atual = nome
            elif nome == "parte":
                n, _, pergunta = resto.partition(" ")
                atual = {"n": int(n), "pergunta": pergunta.strip(), "paragrafos": [], "citacoes": []}
                cam["partes"].append(atual)
            elif nome == "caso":
                atual = {"pergunta": resto.strip(), "paragrafos": [], "fontes": []}
                cam["caso"] = atual
            continue
        if not linha.strip():
            continue
        if atual in ("historia", "titulo", "data", "chamada"):
            cam[atual] = (cam[atual] + " " + linha.strip()).strip()
        elif atual == "abertura":
            cam["abertura"].append(linha.strip())
        elif isinstance(atual, dict):
            m = re.match(r"^> (.+?) \((p\. [\d\-]+)\)\s*$", linha)
            if m and "citacoes" in atual:
                atual["citacoes"].append({"texto": m.group(1), "ref": m.group(2)})
            elif linha.startswith("fonte:") and "fontes" in atual:
                t, _, u = linha[6:].partition("|")
                atual["fontes"].append((t.strip(), u.strip()))
            else:
                atual["paragrafos"].append(linha.strip())
    return dados


SIGA = carregar_siga()
# O caminho do selo, de 03/12/2026, acompanha a porta Confiei no que a plataforma me mostrou e entra nas duas famílias que tratam
# dos sinais de confiança, a da intermediação (p. 763-764) e a da administração de confiança (p. 781).
SIGA_DA_FAMILIA = {"funcionalidade-cognitiva": ["assistente"], "infraestrutura-e-intermediacao": ["comunidade", "pedido", "loja", "selo"],
                   "produtividade-gig-economy": ["corrida", "loja"], "administracao-de-confianca": ["selo", "reclamacao"]}


# Mapa dos caminhos Siga. Um centro com uma seta para cada caminho, para o leitor ver que pode seguir um deles.
# Pedido do autor de 17/11/2026. O desenho fica no SVG, e cada caminho é um link de verdade, legível sem script.
# Abaixo de 54 rem de largura o mapa vira uma coluna, com o centro no alto e uma seta para cada caminho.
HISTORIA_SKIN = ("Comprei uma skin e ela deixou de ser o que era", "caminho/a-compra/")
# A descrição do índice conta as histórias por extenso, para não envelhecer quando entra um caminho novo. 03/12/2026.
EXTENSO_HISTORIAS = {7: "Sete", 8: "Oito", 9: "Nove", 10: "Dez", 11: "Onze", 12: "Doze"}


def historias_siga():
    """As histórias em primeira pessoa do mapa, cada uma com o seu endereço. Revisão do autor de 17/11/2026."""
    return [HISTORIA_SKIN] + [(c["historia"] or c["titulo"], f'siga/{c["slug"]}/') for c in SIGA.values()]


def mapa_siga(prefixo, pergunta="Qual destas é a sua história?", titulo_id=None):
    import math
    itens = historias_siga()
    W, H, cx, cy, rx, ry = 1600, 900, 800, 450, 590, 335
    n = len(itens)
    linhas, nos, regras = [], [], []
    for i, (t, h) in enumerate(itens):
        a = math.radians(-90 + 360 * i / n)
        x, y = cx + rx * math.cos(a), cy + ry * math.sin(a)
        dx, dy = x - cx, y - cy
        d = math.hypot(dx, dy)
        ux, uy = dx / d, dy / d
        # Sai da borda da elipse do centro e para antes da caixa da história.
        t0 = 1 / math.sqrt((ux / 205) ** 2 + (uy / 118) ** 2)
        t1 = min(190 / abs(ux) if ux else 1e9, 52 / abs(uy) if uy else 1e9) + 16
        x0, y0, x1, y1 = cx + ux * t0, cy + uy * t0, x - ux * t1, y - uy * t1
        linhas.append(f'<line class="mapa-linha mapa-l{i}" x1="{x0:.0f}" y1="{y0:.0f}" x2="{x1:.0f}" y2="{y1:.0f}" marker-end="url(#mapa-seta)"/>')
        nos.append(f'<li class="mapa-no mapa-n{i}" style="--x:{x / W * 100:.2f}%;--y:{y / H * 100:.2f}%">'
                   f'<a href="{prefixo}{h}">{esc(t)}</a></li>')
        regras.append(f'.mapa-siga:has(.mapa-n{i} a:is(:hover,:focus-visible)) .mapa-l{i}')
    ident = f' id="{titulo_id}" tabindex="-1"' if titulo_id else ""
    centro = (f'<h2 class="mapa-centro"{ident}>{esc(pergunta)}</h2>' if titulo_id
              else f'<p class="mapa-centro">{esc(pergunta)}</p>')
    estilo = "<style>" + ",".join(regras) + "{stroke:var(--rubrica);stroke-width:5}</style>"
    return (f'<div class="mapa-siga">{estilo}<div class="mapa-palco">'
            f'<svg class="mapa-fios" viewBox="0 0 {W} {H}" aria-hidden="true" focusable="false"><defs>'
            '<marker id="mapa-seta" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            '<path d="M0 0 L10 5 L0 10 z" class="mapa-ponta"/></marker></defs>'
            f'<ellipse class="mapa-anel" cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"/>' + "".join(linhas) + "</svg>"
            + centro + f'<ul class="mapa-nos">{"".join(nos)}</ul></div>'
            f'<p class="mapa-fora">Não está aqui? <a href="{prefixo}problemas/">Veja todos os problemas</a></p></div>')


def convite_jurista(prefixo):
    """Depois do mapa, a pergunta a quem trabalha com Direito, com as quatro entradas da Doutrina."""
    return (f'<section class="convite-jurista" aria-labelledby="jurista-titulo"><p class="porta-rotulo">Trabalho com Direito</p>'
            f'<h2 id="jurista-titulo">Como levar isso a um caso concreto?</h2>'
            '<p>Os mesmos problemas aparecem tratados como doutrina, com dever, prova e consequência, para quem advoga, julga ou estuda.</p>'
            '<ul class="partes-curtas">'
            f'<li><a href="{prefixo}doutrina/" data-modo="1">O caminho do jurista, em quinze capítulos</a></li>'
            f'<li><a href="{prefixo}roteiro/" data-modo="1">Onze situações, com dever, prova e consequência</a></li>'
            f'<li><a href="{prefixo}legislacao/" data-modo="1">A legislação citada, em texto integral</a></li>'
            f'<li><a href="{prefixo}conceitos/" data-modo="1">O vocabulário, com definição e critérios</a></li>'
            "</ul></section>")


def gerar_siga():
    if not SIGA:
        return
    caminhos = [(t, h, "") for t, h in historias_siga()]
    for c in SIGA.values():
        prefixo = "../../"
        # A data do acréscimo vem do próprio caminho. Os seis primeiros são de 17/11/2026, e o do selo, de 03/12/2026.
        data_br = c.get("data") or "17/11/2026"
        data_iso = "-".join(reversed(data_br.split("/")))
        partes = "".join(
            f'<section class="ext siga-parte" id="parte-{x["n"]}"><h2 class="pergunta-secao"><span class="parte-num">{x["n"]}</span> {esc(x["pergunta"])}</h2>'
            + "".join(f"<p>{esc(t)}</p>" for t in x["paragrafos"]) + expansao(x["citacoes"], prefixo) + "</section>"
            for x in c["partes"])
        caso = ""
        if c["caso"]:
            k = c["caso"]
            caso = (f'<section class="ext siga-caso" id="caso" data-arq="acréscimo posterior · caso documentado depois da tese">'
                    f'<p class="sobrelinha">Caso documentado · acréscimo de {data_br}</p><h2 class="pergunta-secao">{esc(k["pergunta"])}</h2>'
                    + "".join(f"<p>{esc(t)}</p>" for t in k["paragrafos"])
                    + ('<p class="siga-fontes-rotulo"><b>Fontes</b></p><ul class="siga-fontes">' + "".join(
                        f'<li><a href="{esc(u)}" rel="noopener">{esc(t)}</a>{(" · " + link_copia(u)) if link_copia(u) else ""}</li>' for t, u in k["fontes"]) + "</ul>" if k["fontes"] else "")
                    + "</section>")
        outros = [(t, prefixo + h) for t, h, _ in caminhos if not h.endswith(f'/{c["slug"]}/')]
        corpo = (f'<article class="folha siga-pagina">'
                 f'<p class="sobrelinha-ext"><a href="{prefixo}siga/">Outras histórias</a></p>'
                 f'<header class="folha-cabeca ext-cabeca"><h1>{esc(c["chamada"])}</h1></header>'
                 f'<section class="ext abertura-problema">' + "".join(f"<p>{esc(t)}</p>" for t in c["abertura"]) + "</section>"
                 + partes + caso
                 + saidas_html([(COMO_RECLAMAR["titulo"] if COMO_RECLAMAR else "Como reclamar", f"{prefixo}como-reclamar/"),
                                ("Quando não é relação de consumo", f"{prefixo}alem-do-consumo/"), ("Todos os problemas", f"{prefixo}problemas/")])
                 + saidas_html(outros, "Outras histórias")
                 + "</article>")
        jsonld = {"@context": "https://schema.org", "@type": "Article", "headline": c["chamada"], "inLanguage": "pt-BR",
                  "url": f'{BASE}/siga/{c["slug"]}/', "dateModified": data_iso, "isBasedOn": BASE + "/#tese"}
        destino = SAIDA / "siga" / c["slug"]
        destino.mkdir(parents=True, exist_ok=True)
        desc = (c["abertura"][0] if c["abertura"] else c["chamada"])
        desc = desc if len(desc) <= 158 else desc[:155].rsplit(" ", 1)[0] + "..."
        (destino / "index.html").write_text(
            pagina(f'{c["chamada"]} · Lex Plataformae', desc, corpo, prefixo, f'siga/{c["slug"]}/', jsonld, camada="mista", imagem=f'siga-{c["slug"]}',
                   irmas=("Outras histórias", [(esc(t), prefixo + h, h.endswith(f'/{c["slug"]}/')) for t, h, _ in caminhos])),
            encoding="utf-8")
    prefixo = "../"
    corpo = (f'<article class="folha siga-indice"><header class="folha-cabeca ext-cabeca"><h1>Qual destas é a sua história?</h1></header>'
             f'<section class="ext abertura-problema"><p>Cada história começa no que você tem numa plataforma e chega ao que você pode exigir quando ela tira isso de você. Cada uma se lê sozinha.</p></section>'
             + mapa_siga(prefixo, "Escolha a mais parecida com a sua") + convite_jurista(prefixo) + '</article>')
    destino = SAIDA / "siga"
    destino.mkdir(parents=True, exist_ok=True)
    (destino / "index.html").write_text(
        pagina("Qual destas é a sua história? · Lex Plataformae", f"{EXTENSO_HISTORIAS.get(len(caminhos), str(len(caminhos)))} histórias, da skin ao perfil verificado, sobre o que uma plataforma pode tirar de você e o que você pode exigir.",
               corpo, prefixo, "siga/", None, camada="mista", imagem="siga"), encoding="utf-8")


# Epígrafes. A página da trilha sonora, com a função das nove canções e o que cada uma anuncia, nas palavras do 2.6.
# Texto em conteudo/camada-externa.md, página epigrafes. Auditoria de estrutura de 04/11/2026.
def credito_epigrafe(e):
    """Artista, faixa e ano, com o diálogo que a quinta epígrafe de capítulo traz."""
    extra = next((x.get("dialogo") for x in D["epigrafes"]["epigrafes"] if x["ordem"] == e.get("ordem")), None) or e.get("dialogo")
    base = f'{esc(e["artista"])}, <cite>{esc(e["faixa"])}</cite> ({e["ano"]})'
    if extra:
        base += f', em diálogo com {esc(extra["artista"])}, <cite>{esc(extra["obra"])}</cite> ({extra["ano"]})'
    return base


def gerar_epigrafes():
    pag = EXTERNA.get("epigrafes")
    if not pag:
        return
    prefixo = "../"
    ep = D["epigrafes"]

    def secao(campo_, pergunta):
        b = pag.get(campo_)
        if not b:
            return ""
        return (f'<section class="ext"><h2 class="pergunta-secao">{esc(pergunta)}</h2>'
                + "".join(f"<p>{esc(t)}</p>" for t in b["paragrafos"]) + expansao(b["citacoes"], prefixo) + "</section>")

    itens = []
    for e in ep["epigrafes"]:
        b = pag.get(f'cancao-{e["ordem"]}', {"paragrafos": [], "citacoes": []})
        m = re.match(r"(\d+)\s+(.*)", e["abre"])
        sec = POR_NUMERO.get(m.group(1)) if m else None
        capitulo = (f'<p class="cancao-capitulo ciencia">{"Abre a tese, como epígrafe geral" if e["abre"] == "Abertura" else "Abre " + esc(e["abre"])} · '
                    + (f'<a href="{prefixo}tese/{sec["slug"]}/">A seção no texto integral</a> · ' if sec else f'<a href="{prefixo}tese/">O texto integral</a> · ')
                    + f'<a href="{prefixo}tese/{PDF_NOME}#page={e["pagina_pdf"]}">Ler a epígrafe no PDF</a></p>')
        itens.append(f'<li class="cancao" id="epigrafe-{e["ordem"]}"><p class="cancao-nome"><span class="parte-num">{e["ordem"]}</span><span>{credito_epigrafe(e)}</span></p>'
                     + capitulo + "".join(f"<p>{esc(t)}</p>" for t in b["paragrafos"]) + expansao(b["citacoes"], prefixo) + "</li>")
    player = (f'<section class="ext"><h2 class="pergunta-secao">Como ouvir?</h2>'
              f'<div class="epigrafes-player" data-embed="{esc(ep["playlist"]["embed"])}" data-arq="terceiro · o Spotify só carrega depois do clique">'
              '<div class="ouvir"><button type="button" class="botao epigrafes-carregar">Ouvir a playlist aqui</button>'
              f'<p class="aviso">Ao carregar o player, o Spotify passa a receber dados desta visita. Nada toca sem que você aperte o play. Se preferir, '
              f'<a href="{esc(ep["playlist"]["url"])}" rel="noopener">abra a playlist direto no Spotify</a>.</p></div></div></section>')
    sec26 = POR_NUMERO.get("2.6")
    corpo = (f'<article class="folha epigrafes-pagina"><p class="sobrelinha-ext">Trilha sonora</p>'
             f'<header class="folha-cabeca ext-cabeca"><h1>{esc(ext_texto("epigrafes", "titulo"))}</h1></header>'
             + f'<section class="ext">{ext_html("epigrafes", "abertura", prefixo)}</section>'
             + secao("moldura", "Para que servem as canções?")
             + secao("musas", "Por que nove?")
             + secao("idiomas", "Por que umas em inglês e outras em português?")
             + f'<section class="ext"><h2 class="pergunta-secao">Quais são as nove canções?</h2><ol class="cancoes">{"".join(itens)}</ol></section>'
             + secao("villain", "Por que uma delas foi feita pela própria empresa do jogo?")
             + secao("fermata", "Por que do medo à fermata?")
             + player
             + (f'<p class="nota-camada">O método das epígrafes está por inteiro na seção <a href="{prefixo}tese/{sec26["slug"]}/">{esc(rotulo_secao(sec26))}</a>. As letras estão no PDF, na página em que cada epígrafe abre a sua etapa.</p>' if sec26 else "")
             + saidas_html([("O método da pesquisa", f"{prefixo}metodo/"), ("O texto integral", f"{prefixo}tese/"), ("Os autores", f"{prefixo}autores/")])
             + '</article>')
    jsonld = {"@context": "https://schema.org", "@type": "Article", "headline": ext_texto("epigrafes", "titulo"), "inLanguage": "pt-BR",
              "url": f"{BASE}/epigrafes/", "isBasedOn": BASE + "/#tese", "author": {"@type": "Person", "name": "Victor Luiz Pereira de Andrade"}}
    destino = SAIDA / "epigrafes"
    destino.mkdir(parents=True, exist_ok=True)
    (destino / "index.html").write_text(
        pagina("Epígrafes musicais, o método do 2.6 da tese · Lex Plataformae", ext_texto("epigrafes", "abertura"), corpo, prefixo, "epigrafes/",
               jsonld, camada="ciencia", superficie=prefixo, imagem="epigrafes"), encoding="utf-8")


def gerar_regime():
    """O regime em uma página, Etapa 3 do plano de 09/12/2026. Folha curta, para ler em poucos minutos, imprimir e mandar.
    Nenhuma frase nasce aqui. A página junta textos que o site já tem, de Seus direitos e do aviso, com os mesmos trechos."""
    prefixo = "../"
    secoes = {s["campo"]: s for s in (AVISO or {}).get("secoes", []) if 0 in s["modos"]}
    intro = DIREITOS.get("intro", {"paragrafos": [], "citacoes": []})

    def bloco(ident, titulo, paragrafos, cits):
        return (f'<section class="ext regime-bloco" aria-labelledby="regime-{ident}"><h2 id="regime-{ident}">{esc(titulo)}</h2>'
                + "".join(f"<p>{esc(x)}</p>" for x in paragrafos) + expansao(cits, prefixo) + "</section>")

    def dever(l):
        d = DIREITOS[l]
        cits = [q for q in d["citacoes"] if "dever" in q["texto"].lower()][:1] or d["citacoes"][:1]
        return (f'<li class="regime-dever"><h3><a href="{prefixo}direitos/{l}/">{esc(d["titulo"])}</a></h3>'
                + "".join(f"<p>{esc(x)}</p>" for x in d["deve"][:1]) + expansao(cits, prefixo) + "</li>")

    partes = [bloco("compra", "A compra não termina no clique", intro["paragrafos"][:1], intro["citacoes"][:2])]
    if "entra" in secoes:
        s = secoes["entra"]
        # O parágrafo das quatro perguntas fica de fora, porque o esquema que ele anuncia está só no aviso.
        partes.append(bloco("entra", s["pergunta"], [x for x in s["paragrafos"] if "Quatro perguntas" not in x], s["citacoes"][:1]))
    partes.append(f'<section class="ext regime-bloco" aria-labelledby="regime-deveres"><h2 id="regime-deveres">O que a plataforma deve, em onze situações</h2>'
                  f'<ol class="regime-deveres">{"".join(dever(l) for l in LETRAS_DIREITOS)}</ol></section>')
    if "fora" in secoes:
        s = secoes["fora"]
        partes.append(bloco("fora", s["pergunta"], s["paragrafos"], s["citacoes"][-1:]))
    if "junto" in secoes:
        s = secoes["junto"]
        partes.append(bloco("junto", s["pergunta"], s["paragrafos"][:2], s["citacoes"][:1]))
    acoes = ('<div class="acoes regime-acoes"><button type="button" class="botao imprimir-botao" hidden>Imprimir esta página</button>'
             f'<a class="botao" href="{prefixo}como-reclamar/">Como reclamar</a><a class="botao" href="{prefixo}problemas/">{TITULO_PROBLEMAS}</a></div>')
    corpo = ('<article class="folha regime-pagina"><header class="folha-cabeca ext-cabeca"><h1>O regime em uma página</h1>'
             '<p class="folha-lema">O essencial, para ler em poucos minutos, imprimir ou mandar a alguém.</p></header>'
             + "".join(partes) + acoes
             + saidas_html([("Seus direitos, um por um", f"{prefixo}direitos/"), ("Isso já vale na Justiça?", f"{prefixo}aviso/"),
                            ("Compartilhe sua experiência", f"{prefixo}conte/"), ("Vocabulário", f"{prefixo}conceitos/")])
             + "</article>")
    destino = SAIDA / "regime"
    destino.mkdir(parents=True, exist_ok=True)
    jsonld = {"@context": "https://schema.org", "@type": "Article", "headline": "O regime em uma página", "inLanguage": "pt-BR",
              "url": f"{BASE}/regime/", "isBasedOn": BASE + "/#tese", "author": {"@type": "Person", "name": "Victor Luiz Pereira de Andrade"}}
    (destino / "index.html").write_text(
        pagina("O regime em uma página · Seus direitos no digital · Lex Plataformae",
               "O essencial dos direitos de quem compra e usa dentro de uma plataforma, para ler em poucos minutos, imprimir ou mandar a alguém.",
               corpo, prefixo, "regime/", jsonld, camada="mista"), encoding="utf-8")


def gerar_direitos():
    """Seus direitos. O índice fica em direitos/, e cada direito tem página própria em direitos/<letra>/.
    Revisão de leitor aprovada pelo autor em 13/11/2026."""
    intro = DIREITOS.get("intro", {"paragrafos": [], "citacoes": []})
    for k, l in enumerate(LETRAS_DIREITOS):
        prefixo = "../../"
        ant = LETRAS_DIREITOS[k - 1] if k > 0 else None
        prox = LETRAS_DIREITOS[k + 1] if k + 1 < len(LETRAS_DIREITOS) else None
        vizinhos = ([(f"Antes · {DIREITOS[ant]['titulo']}", f"../{ant}/")] if ant else []) + \
                   ([(f"Depois · {DIREITOS[prox]['titulo']}", f"../{prox}/")] if prox else []) + [("Todos os seus direitos", "../")]
        titulo_h1 = direito_html(l, prefixo, sem_titulo=True)
        bloco = re.sub(r'<h2 class="direito-titulo">.*?</h2>', '', direito_html(l, prefixo, "h2"), count=1, flags=re.S)
        corpo = (f'<article class="folha direitos-pagina direito-unico"><p class="sobrelinha-ext"><a href="../">Seus direitos</a></p>'
                 f'<header class="folha-cabeca ext-cabeca"><h1>{titulo_h1}</h1></header>'
                 + bloco + saidas_html(vizinhos)
                 + f'<section class="ext duvida"><div class="acoes"><a class="botao" href="{prefixo}problemas/">{TITULO_PROBLEMAS}</a>{botao_desnudar()}</div></section>'
                 + "</article>")
        destino = SAIDA / "direitos" / l
        destino.mkdir(parents=True, exist_ok=True)
        jsonld = {"@context": "https://schema.org", "@type": "Article", "headline": DIREITOS[l]["titulo"], "inLanguage": "pt-BR",
                  "url": f"{BASE}/direitos/{l}/", "isBasedOn": BASE + "/#tese", "author": {"@type": "Person", "name": "Victor Luiz Pereira de Andrade"}}
        desc = " ".join(DIREITOS[l].get("quando", [""])[:1]) if isinstance(DIREITOS[l].get("quando"), list) else str(DIREITOS[l].get("quando", ""))
        desc = re.sub(r"\s+", " ", desc).strip() or DIREITOS[l]["titulo"]
        desc = desc if len(desc) <= 158 else desc[:157].rsplit(" ", 1)[0] + "…"
        (destino / "index.html").write_text(
            pagina(f'{DIREITOS[l]["titulo"]} · Seus direitos · Lex Plataformae', desc, corpo, prefixo, f"direitos/{l}/", jsonld, camada="mista",
                   irmas=("Seus direitos", [(esc(DIREITOS[x]["titulo"]), f"../{x}/", x == l) for x in LETRAS_DIREITOS])), encoding="utf-8")

    prefixo = "../"
    indice = "".join(f'<li><a href="{l}/">{esc(DIREITOS[l]["titulo"])}</a></li>' for l in LETRAS_DIREITOS)
    # A lista inteira dos problemas mora em problemas/. Aqui fica a mesma faixa da página dos problemas, uma só, para a
    # lista não aparecer em duas formas. Revisão de disposição de 12/11/2026.
    problemas = (f'<nav class="ext problemas-curto" aria-label="Por problema"><ul class="partes problemas-lista">'
                 f'<li><a href="{prefixo}regime/"><span class="parte-titulo">O regime em uma página</span>'
                 f'<span class="parte-resumo">O essencial desta página e do aviso, para ler em poucos minutos, imprimir ou mandar a alguém.</span></a></li>'
                 f'<li><a href="{prefixo}problemas/"><span class="parte-titulo">{TITULO_PROBLEMAS}</span>'
                 f'<span class="parte-resumo">{len(PROBLEMAS)} problemas comuns, contados do jeito que acontecem, cada um com o que guardar e o que pedir.</span></a></li>'
                 + (f'<li><a href="{prefixo}como-reclamar/"><span class="parte-titulo">{esc(COMO_RECLAMAR["titulo"])}</span>'
                    f'<span class="parte-resumo">A própria empresa, o Consumidor.gov.br, o Procon e o Juizado, com o que cada um faz.</span></a></li>' if COMO_RECLAMAR else "")
                 + (f'<li><a href="{prefixo}objecoes/"><span class="parte-titulo">Quando a plataforma tem razão?</span>'
                    f'<span class="parte-resumo">O que a empresa pode mudar, moderar e punir, e onde a proteção não chega.</span></a></li>'
                    if (RAIZ / "conteudo" / "objecoes.md").exists() else "")
                 + '</ul></nav>') if PROBLEMAS else ""
    corpo = (f'<article class="folha direitos-pagina"><header class="folha-cabeca ext-cabeca"><h1>Seus direitos</h1></header>'
             f'<section class="ext">' + "".join(f"<p>{esc(t)}</p>" for t in intro["paragrafos"]) + expansao(intro["citacoes"], prefixo) + "</section>"
             + problemas +
             f'<nav class="direitos-indice" aria-label="Os direitos"><h2>Os direitos, um por um</h2><ol>{indice}</ol></nav>'
             + f'<section class="ext duvida"><div class="acoes"><a class="botao" href="{prefixo}caminho/">Seguir a skin desde a compra</a>{botao_desnudar()}</div></section>'
             + "</article>")
    destino = SAIDA / "direitos"
    destino.mkdir(parents=True, exist_ok=True)
    jsonld = {"@context": "https://schema.org", "@type": "Article", "headline": "Seus direitos", "inLanguage": "pt-BR",
              "url": f"{BASE}/direitos/", "isBasedOn": BASE + "/#tese", "author": {"@type": "Person", "name": "Victor Luiz Pereira de Andrade"}}
    (destino / "index.html").write_text(
        pagina("Seus direitos ao comprar itens, contas e acessos digitais · Lex Plataformae",
               "O que a plataforma deve a quem compra itens, contas e acessos digitais, e o que você pode pedir quando alguma coisa dá errado.",
               corpo, prefixo, "direitos/", jsonld, camada="mista"), encoding="utf-8")


# Ilustrações conceituais. O plano fica em estrutura/ilustracoes.md e os arquivos em site/ilustracoes/<id>.webp.
# Sem arquivo, o lugar aparece só no degrau Despir, como ilustração prevista.
# O aviso de IA fica em cada legenda só na Ciência. Na Informação e na Doutrina ele aparece uma vez, na página do autor,
# pela regra de não mostrar a fabricação do site ao leigo e ao técnico. Decisão do autor de 12/11/2026.
ILUSTRACOES_DIR = RAIZ / "site" / "ilustracoes"
EXTENSOES = (".webp", ".avif", ".png", ".jpg")
AVISO_IA = "Ilustração conceitual feita com IA."


def carregar_ilustracoes():
    arq = RAIZ / "estrutura" / "ilustracoes.md"
    pecas, atual, campo_ = {}, None, None
    if not arq.exists():
        return pecas
    for linha in arq.read_text(encoding="utf-8").splitlines():
        if linha.startswith("## "):
            atual = pecas.setdefault(linha[3:].strip(), {"citacoes": []})
            campo_ = None
            continue
        if linha.startswith("### ") and atual is not None:
            campo_ = linha[4:].strip()
            continue
        if atual is None or not campo_ or not linha.strip():
            continue
        m = re.match(r"^> (.+?) \((p\. [\d\-]+)\)\s*$", linha)
        if m:
            atual["citacoes"].append({"texto": m.group(1), "ref": m.group(2)})
        else:
            atual[campo_] = (atual.get(campo_, "") + " " + linha.strip()).strip()
    return pecas


ILUSTRACOES = carregar_ilustracoes()
ILUSTRACOES_USADAS = set()


def arquivo_ilustracao(ident):
    for ext in EXTENSOES:
        f = ILUSTRACOES_DIR / f"{ident}{ext}"
        if f.exists():
            return f
    return None


# Ilustrações interativas em SVG, desde 16/11/2026, por orientação do autor. ferramentas/ilustracoes.py desenha cada
# composição e grava o fragmento em site/ilustracoes-svg/<id>.html, com as caixas de cada peça. Quando o fragmento existe,
# ele vem no lugar do WebP. Componente em site/ilustracoes.css e site/ilustracoes.js.
ILUSTRACOES_SVG_DIR = RAIZ / "site" / "ilustracoes-svg"
# Peças fora do plano antigo, postas logo depois do título da página.
# Vazio desde 17/11/2026, quando os SVG saíram do ar por decisão do autor. Volta a ter peças em WebP na Fase 3 do roteiro.
ILUSTRACAO_PAGINA = {}
# Peças cuja versão escura já nasce desenhada e não leva o filtro do negativo parcial. A armadura suspensa da capa, de 16/11/2026.
ESCURA_DESENHADA = {"inicio"}


def vinheta(ident, prefixo, classe="vinheta"):
    """Vinheta decorativa, com a arte do tema em uso. Família 1 (portas) e Família 2 (direitos), feitas pelo GPT e
    entregues em 16/11/2026. Integradas em 17/11/2026, por ordem do autor. Texto alternativo vazio, porque o título ao lado diz tudo."""
    if not (ILUSTRACOES_DIR / f"{ident}.webp").exists():
        return ""
    escuro = (f'<img class="arte-escura" src="{prefixo}assets/ilustracoes/{ident}-escuro.webp" alt="" width="480" height="480" loading="lazy">'
              if (ILUSTRACOES_DIR / f"{ident}-escuro.webp").exists() else "")
    return (f'<span class="{classe} ilustracao" aria-hidden="true"><img class="arte-clara" src="{prefixo}assets/ilustracoes/{ident}.webp" '
            f'alt="" width="480" height="480" loading="lazy">{escuro}</span>')


def figura_svg(ident, legenda=""):
    arq = ILUSTRACOES_SVG_DIR / f"{ident}.html"
    if not arq.exists():
        return ""
    frag = arq.read_text(encoding="utf-8").strip()
    rodape = f'<figcaption>{esc(legenda)} <span class="aviso-ia ciencia">{AVISO_IA}</span></figcaption>' if legenda else \
        f'<figcaption class="ciencia"><span class="aviso-ia">{AVISO_IA}</span></figcaption>'
    return frag[: frag.rindex("</figure>")] + rodape + "</figure>"


GRAVURAS_CASOS = {"wild-rift-partidas": ("caso-wild-rift-abertura", ("caso-wild-rift-oferta", "importa"))}


def figura(ident, prefixo, destaque=False, decorativa=False, classe=""):
    """A peça ilustrativa prevista para um lugar. Com arquivo, a figura. Sem arquivo, a marca no degrau Despir.
    A peça decorativa, como a das portas da capa, vai sem legenda e com texto alternativo vazio, porque o cartão já diz
    tudo, e sem arquivo não deixa marca, para os cartões lado a lado continuarem iguais."""
    peca = ILUSTRACOES.get(ident)
    if not peca:
        return ""
    ILUSTRACOES_USADAS.add(ident)
    # Desde 17/11/2026 o WebP do plano vale sempre. O SVG interativo saiu do ar por decisão do autor.
    formato = "formato-4x3" if peca.get("formato", "").startswith("4") else "formato-16x9"
    if classe:
        formato += " " + classe
    arq = arquivo_ilustracao(ident)
    if not arq and decorativa:
        return ""
    if not arq:
        return (f'<figure class="ilustracao prevista arq {formato}" data-arq="ilustração prevista · {esc(ident)}">'
                f'<p>{esc(peca.get("ideia", ""))}</p></figure>')
    from PIL import Image
    with Image.open(arq) as im:
        largura, altura = im.size
    # Modo escuro desde 10/11/2026. Com a versão -escuro, as duas artes vão no HTML e o estilo mostra a do tema
    # em uso, que segue o aparelho e o botão do cabeçalho. Sem ela, a arte clara traz o próprio fundo de papel.
    carregamento = 'loading="eager" fetchpriority="high"' if destaque else 'loading="lazy"'
    escura = arquivo_ilustracao(f"{ident}-escuro")
    alt = "" if decorativa else esc(peca.get("alt", ""))
    imgs = f'<img src="{prefixo}assets/ilustracoes/{arq.name}" alt="{alt}" width="{largura}" height="{altura}" {carregamento} decoding="async"'
    if escura:
        imgs += ' class="arte-clara">' + (f'<img src="{prefixo}assets/ilustracoes/{escura.name}" alt="{alt}" width="{largura}" height="{altura}" '
                                          f'loading="lazy" decoding="async" class="arte-escura">')
    else:
        imgs += ">"
    if ident in ESCURA_DESENHADA:
        formato += " escura-desenhada"
    if decorativa:
        return f'<figure class="ilustracao {formato} decorativa" aria-hidden="true"><picture>{imgs}</picture></figure>'
    return (f'<figure class="ilustracao {formato}"><picture>'
            f'{imgs}</picture>'
            f'<figcaption>{esc(peca.get("legenda", ""))} <span class="aviso-ia ciencia">{AVISO_IA}</span></figcaption>'
            + expansao(peca["citacoes"], prefixo) + "</figure>")
# O rótulo de cada bloco didático é a pergunta própria que vem no cabeçalho do bloco, em conteudo/percurso.md e em
# conteudo/camada-externa.md. Os rótulos abaixo são só reserva para bloco novo sem pergunta. Revisão de rótulos de 05/11/2026.
ROTULOS_PERCURSO = {"imagem": "Como imaginar isso?", "mecanismo": "Como isso funciona?", "caso": "Como isso aparece na prática?",
                    "nome": "", "limite": "Quais são os limites?", "teste": "Como saber se é o seu caso?",
                    "importa": "Por que isso importa?"}
# O termo emprestado de outro campo leva uma linha só, com o nome da área de onde vem, na cor dela. A linha é também o link
# para as outras palavras da mesma área. Revisão de rótulos de 05/11/2026.

# Cores e áreas. A proposta está em estrutura/cores.json e foi aprovada pelo autor em 27/10/2026.
CORES = json.loads((RAIZ / "estrutura" / "cores.json").read_text(encoding="utf-8"))
AREA_NOME = {k: a["nome"] for k, a in CORES["areas"].items()}
# Os dez conceitos que a tese deriva, fora dos nove. Ganharam estatuto próprio ao lado dos nove, por decisão do autor de 27/10/2026.
DERIVADOS = {"Teleologia arquitetural", "Cativeiro identitário", "Consumidor-cidadão", "Transparência performática",
             "Consentimento viciado por sentido", "Publicidade enganosa por arquitetura", "Continuidade biográfica",
             "Recomposição funcional", "Correção de regime", "Dano-arquitetura"}
FICHA_DERIVADO = {"Recomposição funcional": "recomposicao-funcional", "Correção de regime": "recomposicao-funcional"}


def slug_derivado(nome):
    return re.sub(r"[^a-z0-9]+", "-", unicodedata.normalize("NFKD", nome.lower()).encode("ascii", "ignore").decode()).strip("-")


def caminho_derivado(nome):
    """A página de um conceito derivado. Os que já têm ficha apontam para ela."""
    return f'conceitos/{FICHA_DERIVADO.get(nome) or slug_derivado(nome)}/'


# A área de cada termo do percurso, pela seção da tese de onde vem o trecho e pelo lugar do autor decidido em 27/10/2026.
# As categorias jurídicas ficam no Direito. Os derivados são da tese. Nerf é palavra do próprio objeto.
AREA_TERMO = {
    "Valor como julgamento": "antropologia", "Consumo como ritual": "antropologia", "Transferência de significado": "antropologia",
    "Biografia das coisas": "antropologia",
    "Espetáculo": "semiotica", "Gamificação": "semiotica", "Simulacro": "semiotica", "Códigos de leitura": "semiotica",
    "Economia da atenção": "economia", "Tecnofeudalismo": "economia", "Economia de pedágio": "economia", "Trabalho invisível": "economia",
    "Lumpemproletariado digital": "economia", "Propriedade intelectual como cerca": "economia",
    "Arquitetura de escolha": "poder", "Psicopolítica": "poder", "Cidadania digital": "poder",
    "Autonomia da técnica": "tecnica", "Mídia como forma de vida": "tecnica", "Dessimbolização": "tecnica", "Código técnico": "tecnica",
    "Poder informacional": "direito", "Normatividade prática": "direito", "Categorias que acompanham a técnica": "direito",
    "Bens digitais": "direito", "Contratos cativos": "direito", "Padrões obscuros": "direito", "Vulnerabilidade do consumidor": "direito",
    "Lei do software": "direito", "Ordem econômica": "direito", "Eficácia horizontal dos direitos fundamentais": "direito",
    "Função social da propriedade intelectual": "direito", "Marco legal dos jogos": "direito", "Consumidor equiparado": "direito",
    "Concorrência": "direito", "Nerf": "laboratorio",
}


def estilo_area(area):
    return f' style="--area:var(--a-{area});--area-t:var(--a-{area}-t)"' if area else ""


def partes_com_ideia(cid):
    """As partes do percurso em que uma das nove ideias aparece com nome próprio."""
    return [(i, parte) for i, parte in enumerate(PERCURSO, 1)
            if any(b["tipo"] == "nome" and b["arg"] == cid for b in parte["blocos"])]


# A troca de voz. Todo trecho literal que aparece debaixo de um bloco na voz do site vem anunciado pelo mesmo rótulo,
# e o texto literal corrido das páginas de leitura, pelo seu. Auditoria de estrutura de 04/11/2026.
ROTULO_FONTE = '<p class="rotulo-fonte">De onde vem</p>'
# O nome da seção dos nove conceitos, pela p. 30, que pede um vocabulário capaz de tornar nomeáveis as decisões escondidas na
# técnica, e pelo trecho da página inicial sobre deslocar o poder para um regime de contestabilidade. Revisão de rótulos de 05/11/2026.
TITULO_VOCABULARIO = "Um vocabulário para contestar"
ROTULO_LITERAL = '<p class="rotulo-fonte">Em texto literal</p>'


def titulo_site(titulo):
    """O título de uma seção da tese na voz do site, para a Informação e a Doutrina. Sai a contração inicial do título
    acadêmico, e Lex Plataformae vira lei da plataforma, como decidiu o autor em 27/10/2026."""
    t = re.sub(r"^(?:D[oa]s?|Em)\s+", "", titulo.strip())
    t = t.replace("Lex Plataformae", "lei da plataforma")
    return t[:1].upper() + t[1:]


def titulo_por_modo(titulo):
    """O título no modo de cada leitor. O da tese fica na Ciência."""
    proprio = titulo_site(titulo)
    if proprio == titulo:
        return esc(titulo)
    return f'<span class="em-modo modo-0 modo-1">{esc(proprio)}</span><span class="em-modo modo-2">{esc(titulo)}</span>'


def saidas_html(itens, titulo="Para onde seguir?"):
    """O fim de cada página aponta para onde se resolve o que ela não responde."""
    if not itens:
        return ""
    return (f'<nav class="ext saidas" aria-label="{esc(titulo)}"><p class="rotulo-ext">{esc(titulo)}</p><ul class="partes-curtas">'
            + "".join(f'<li><a href="{href}">{esc(rotulo)}</a></li>' for rotulo, href in itens) + "</ul></nav>")


def expansao(cits, prefixo, modo="ciencia"):
    """Os trechos literais que um bloco simples condensa. Ficam à vista só na Ciência, pela revisão de voz de 05/11/2026."""
    if not cits:
        return ""
    return (f'<div class="{modo} expansao" data-arq="trechos literais · cada um com a página">{ROTULO_FONTE}'
            + "".join(f'<blockquote class="citacao"><p>{esc(q["texto"])}{pg(q["ref"], prefixo, q["texto"])}</p></blockquote>' for q in cits)
            + "</div>")


def ext_texto(pag, campo_):
    b = EXTERNA.get(pag, {}).get(campo_)
    return " ".join(b["paragrafos"]) if b else ""


def ext_html(pag, campo_, prefixo, classe=""):
    b = EXTERNA.get(pag, {}).get(campo_)
    if not b:
        return ""
    atributo = f' class="{classe}"' if classe else ""
    return "".join(f"<p{atributo}>{esc(t)}</p>" for t in b["paragrafos"]) + expansao(b["citacoes"], prefixo)


def botao_desnudar(doutrina=False):
    """O convite dentro da página leva ao modo seguinte que muda algo nela. Do último, volta à Informação.

    Percurso, problemas e direitos têm o mesmo texto na Doutrina, por isso o convite vai direto à Ciência, onde estão os trechos.
    """
    primeiro = ('<label class="botao convite-botao so-0" for="nivel-1" title="Abre o modo Doutrina">Ver a ficha para operar</label>' if doutrina
                else '<label class="botao convite-botao so-0" for="nivel-2" title="Abre o modo Ciência">Ver de onde vem</label>')
    return ('<span class="convite-botoes">' + primeiro +
            '<label class="botao convite-botao so-1" for="nivel-2" title="Abre o modo Ciência">Ver de onde vem</label>'
            '<label class="botao convite-botao so-2" for="nivel-0" title="Volta ao modo Informação">Voltar ao texto simples</label></span>')


def html_passo(passo, base):
    c = POR_ID.get(passo["id"])
    extra = D["passos"].get(passo["id"])

    def link(cid, nome):
        return f'<a href="{base}{cid}/">{esc(nome)}</a>'

    if c and c["tipo"] == "conceito":
        nome = link(c["id"], c["nome"])
        if passo.get("par") and passo["par"] in POR_ID:
            dica = "Formulação do autor, acréscimo posterior de 05/11/2026. O resumo da tese propõe o OIC enquanto feixe de fruição governada (p. 11)" if passo["id"] == "oic" else "A tese formula a teleologia abusiva como categoria de ilícito de arquitetura (p. 794)"
            nome = (f'<span class="gemeos">{link(c["id"], c["nome"])}<span class="gemeos-sinal" title="{esc(dica)}">'
                    f'{esc(passo["par_rotulo"])}</span>{link(passo["par"], POR_ID[passo["par"]]["nome"])}</span>')
        corpo, classe, arq = f'<span class="passo-nome">{nome}</span>', "passo", ""
    elif c and c["tipo"] == "roteiro":
        corpo = (f'<span class="passo-tipo">fora dos nove · enunciado dos Parâmetros · {esc(c["secao"])}</span>'
                 f'<span class="passo-nome">{link(c["id"], c["nome"])}</span>')
        classe, arq = "passo fantasma", ' data-arq="fora dos nove · segue como enunciado dos Parâmetros"'
    elif c and c["tipo"] == "bens":
        corpo = f'<span class="passo-tipo">bens protegidos · 5.1.4 e 6.1.3</span><span class="passo-nome">{link(c["id"], c["nome"])}</span>'
        classe, arq = "passo fantasma", ' data-arq="fora dos nove · camada de bens protegidos"'
    else:
        corpo = f'<span class="passo-tipo">enunciado dos Parâmetros · {esc(extra["secao"])}</span><span class="passo-nome">{esc(extra["nome"])}</span>'
        classe, arq = "passo fantasma", ' data-arq="fora dos nove · enunciado dos Parâmetros"'
    corpo += f'<span class="passo-papel">{esc(passo["papel"])}</span>'
    return f'<li class="{classe}" data-chave="{esc(passo["id"])}"{arq}><span class="passo-corpo">{corpo}</span></li>'


def mapa_percurso(base, contexto):
    """A lista das partes do percurso, com a pergunta e o resumo de cada uma."""
    if not PERCURSO:
        return ""
    itens = "".join(
        f'<li><a href="{base}{parte["slug"]}/"><span class="parte-num">{i}</span>'
        f'<span class="parte-titulo">{esc(parte["titulo"])}</span><span class="parte-resumo">{esc(parte["resumo"])}</span></a></li>'
        for i, parte in enumerate(PERCURSO, 1))
    cabeca = (f'<h2 class="campo-titulo" id="percurso-titulo">Siga a skin</h2>' if contexto == "inicio"
              else f'<h1 class="chamada" id="percurso-titulo">Siga a skin</h1>')
    return (f'<section class="secao percurso-mapa" id="percurso" aria-labelledby="percurso-titulo">'
            f'<div class="percurso-mapa-lado">{cabeca}'
            f'<div class="campo-texto">{ext_html("inicio", "percurso", "")}</div>'
            f'<p class="percurso-comecar"><a class="botao" href="{base}{PERCURSO[0]["slug"]}/">Começar pela compra</a></p></div>'
            f'<ol class="partes">{itens}</ol></section>')


ROTULO_NO_PERCURSO = "Onde o Caminho trata disso"


def no_percurso(cid, prefixo):
    achados = partes_com_ideia(cid)
    if not achados:
        return ""
    return (f'<section class="ext no-percurso"><p class="rotulo-ext">{ROTULO_NO_PERCURSO}</p><ul class="partes-curtas">'
            + "".join(f'<li><a href="{prefixo}caminho/{parte["slug"]}/">{esc(parte["titulo"])}</a></li>'
                      for i, parte in achados)
            + "</ul></section>")


def bloco_percurso(b, prefixo):
    tipo, arg = b["tipo"], b["arg"]
    texto = "".join(f"<p>{esc(t)}</p>" for t in b["paragrafos"])
    exp = expansao(b["citacoes"], prefixo)
    # Nos blocos didáticos, o argumento do cabeçalho é a pergunta própria do bloco.
    rotulo = (arg if tipo in ("imagem", "mecanismo", "caso", "teste", "limite") and arg else ROTULOS_PERCURSO.get(tipo))
    if tipo == "nome":
        # O nome em destaque é o próprio link para a ideia inteira.
        c = POR_ID[arg]
        return (f'<section class="ext nome-ext"><h2 class="nome-conceito">'
                f'<a href="{prefixo}conceitos/{arg}/" title="A ficha do conceito">{nome_html(c)}</a></h2>{texto}{exp}</section>')
    if tipo == "termo":
        derivado = arg in DERIVADOS
        area = AREA_TERMO.get(arg)
        ident = f' id="termo-{slug_derivado(arg)}"'
        if derivado:
            # O derivado é nome que a teoria cunha. Na Doutrina, o nome leva à página dele.
            nome = (f'<span class="nome-derivado em-modo modo-0">{esc(arg)}</span>'
                    f'<a class="em-modo modo-1 modo-2" href="{prefixo}{caminho_derivado(arg)}" title="A página do conceito"><span class="nome-derivado">{esc(arg)}</span></a>')
            linha = ""
        else:
            nome = esc(arg)
            linha = (f'<a class="area-rotulo" href="{prefixo}instrumentos/#{area}" title="Outras palavras da mesma área">{esc(AREA_NOME[area])}</a>' if area else "")
        # Termo de outro campo do conhecimento. Na Informação e na Doutrina o bloco é só a explicação do fenômeno, sem título,
        # e o nome teórico com a área fica na Ciência. Adequação das camadas, etapa 5, 08/11/2026.
        if area and area != "direito" and not derivado:
            return (f'<section class="ext termo-fenomeno"{ident}{estilo_area(area)}><h2 class="nome-termo ciencia">{linha}{nome}</h2>'
                    f'{texto}{exp}</section>')
        return (f'<section class="ext termo{" derivado" if derivado else ""}"{ident}{estilo_area(area)}><h2 class="nome-termo">{linha}{nome}</h2>'
                f'{texto}{exp}</section>')
    if tipo == "familia":
        titulo = ext_texto(arg, "titulo") or arg
        return (f'<section class="ext termo familia"><h2 class="nome-termo">'
                f'<a href="{prefixo}plataformas/{arg}/">{esc(titulo)}</a></h2>{texto}{exp}</section>')
    if tipo == "ilustracao":
        return figura(arg, prefixo)
    if tipo == "esquema":
        return esquemas.esquema(arg, prefixo, esc, pg, expansao)
    if tipo in ("imagem", "mecanismo", "caso", "teste"):
        return f'<section class="ext didatico {tipo}"><p class="rotulo-ext">{esc(rotulo)}</p>{texto}{exp}</section>'
    if tipo == "limite":
        return f'<section class="ext limite"><p class="rotulo-ext">{esc(rotulo)}</p>{texto}{exp}</section>'
    return f'<section class="ext">{texto}{exp}</section>'


def gerar_percurso():
    total = len(PERCURSO)
    raiz = SAIDA / "caminho"
    raiz.mkdir(parents=True, exist_ok=True)
    corpo = f'<article class="folha percurso-indice">{mapa_percurso("", "indice")}</article>'
    (raiz / "index.html").write_text(
        pagina("Siga a skin, da compra ao que a lei pode fazer · Lex Plataformae", "Você comprou uma skin. Ela é sua? Onze perguntas, do clique de compra ao que a lei pode fazer.",
               corpo, "../", "caminho/", camada="mista", imagem="inicio"), encoding="utf-8")
    prefixo = "../../"
    for i, parte in enumerate(PERCURSO, 1):
        anterior = PERCURSO[i - 2] if i > 1 else None
        seguinte = PERCURSO[i] if i < total else None
        if seguinte:
            avancar = f'<a class="botao" href="../{seguinte["slug"]}/">Seguir para a parte {i + 1}</a>'
        else:
            avancar = f'<a class="botao" href="{prefixo}conceitos/">Ver o vocabulário inteiro</a>'
        vizinhos = ('<nav class="vizinhos" aria-label="Partes do caminho">'
                    + (f'<a href="../{anterior["slug"]}/">← {esc(anterior["titulo"])}</a>' if anterior else f'<a href="{prefixo}">← Início</a>')
                    + (f'<a href="../{seguinte["slug"]}/">{esc(seguinte["titulo"])} →</a>' if seguinte else "")
                    + "</nav>")
        corpo = (f'<article class="folha percurso-parte">'
                 f'<p class="sobrelinha-ext"><a href="{prefixo}caminho/">Caminho</a> · Parte {i} de {total}</p>'
                 f'<header class="folha-cabeca ext-cabeca"><h1>{esc(parte["titulo"])}</h1></header>'
                 + figura(f'parte-{parte["slug"]}', prefixo)
                 + "".join(bloco_percurso(b, prefixo) for b in parte["blocos"])
                 + secao_direitos(direitos_da_parte(parte["slug"]), prefixo)
                 + FERMATA + f'<section class="ext duvida"><p class="pergunta-final">{esc(parte["pergunta"])}</p>'
                 f'<div class="acoes">{avancar}{botao_desnudar()}</div></section>'
                 + vizinhos + "</article>")
        jsonld = {"@context": "https://schema.org", "@type": "Article", "headline": parte["titulo"], "inLanguage": "pt-BR",
                  "url": f'{BASE}/caminho/{parte["slug"]}/', "isBasedOn": BASE + "/#tese",
                  "author": {"@type": "Person", "name": "Victor Luiz Pereira de Andrade"}}
        destino = raiz / parte["slug"]
        destino.mkdir(parents=True, exist_ok=True)
        (destino / "index.html").write_text(
            pagina(f'{parte["titulo"]} · Siga a skin · Lex Plataformae', f'{parte["resumo"]} Parte {i} de {total} do caminho da skin.',
                   corpo, prefixo, f'caminho/{parte["slug"]}/', jsonld, camada="mista", imagem=f'percurso-{parte["slug"]}',
                   irmas=("O caminho", [(f'<span class="parte-num">{j}</span>{esc(x["titulo"])}', f'../{x["slug"]}/', x is parte) for j, x in enumerate(PERCURSO, 1)])),
            encoding="utf-8")


def gerar_inicio():
    padrao = "regime"
    oic_def = canonica(EIXO)
    integra = campo(EIXO, "Como integra os demais")
    gatilho = next((q for q in integra["citacoes"] if q["ref"] == "p. 719"), None) if integra else None
    gemeo = POR_ID[EIXO["par"]["id"]] if EIXO.get("par") else None
    independentes = em_ordem([c for c in conceitos_do_atlas() if c is not EIXO and not (gemeo and c is gemeo)])
    base = "conceitos/"

    opcoes = "".join(
        f'<input type="radio" name="percurso" id="percurso-{k}" value="{k}"{" checked" if k == padrao else ""}>'
        f'<label for="percurso-{k}"><b>{esc(p["nome"])}</b><span>{esc(p["onde"])} · {esc(p["fonte"])}</span></label>'
        for k, p in D["percursos"].items()
    )
    p = D["percursos"][padrao]
    passos = "".join(html_passo(s, base) for s in p["sequencia"])
    presentes = {s["id"] for s in p["sequencia"]} | {s["par"] for s in p["sequencia"] if s.get("par")}
    ordem_atlas = [c["id"] for c in em_ordem(conceitos_do_atlas())]
    ausentes = [cid for cid in ordem_atlas if cid not in presentes]
    fora = ("<p>Fora desta leitura</p><ul>" + "".join(f'<li><a href="{base}{cid}/">{esc(POR_ID[cid]["nome"])}</a></li>' for cid in ausentes) + "</ul>") if ausentes else ""

    dados_leituras = {
        "padrao": padrao,
        "percursos": D["percursos"],
        "passos": D["passos"],
        "ordem": ordem_atlas,
        "conceitos": {c["id"]: {"nome": c["nome"], "tipo": c["tipo"], "secao": c.get("secao")} for c in D["conceitos"]},
        "paginas": {str(k): v for k, v in PAG2SLUG.items()},
        "alvos": {k: destino_pagina(p["trecho"]["ref"], "", p["trecho"]["texto"]) for k, p in D["percursos"].items()},
    }

    ep = D["epigrafes"]
    musas = "".join(
        f'<li><div>{esc(e["artista"])}, <cite>{esc(e["faixa"])}</cite> ({e["ano"]})<small>abre {esc(e["abre"])}</small></div></li>'
        for e in ep["epigrafes"]
    )
    ab = D["abertura"]

    cart = EXTERNA.get("cartoes", {})

    def cartao(c, classe=""):
        bloco = cart.get(c["id"], {})
        frase = bloco.get("paragrafos", [""])[0] if bloco.get("paragrafos") else ""
        return (f'<li><a class="cartao cartao-ideia{classe}" href="{base}{c["id"]}/"><span class="cartao-frase">{esc(frase)}</span>'
                f'<b>{nome_html(c)}</b></a></li>')

    eixo_cartoes = cartao(EIXO, " cartao-eixo") + (cartao(gemeo, " cartao-eixo") if gemeo else "")
    cartoes = "".join(cartao(c) for c in independentes)
    # Os trechos de cada cartão saem de baixo dele e formam um bloco só, depois da grade, com o nome à frente de cada um.
    # O cartão do OIC dispensa trecho, porque a definição literal aparece logo abaixo dele. Revisão de rótulos de 05/11/2026.
    itens_fonte = "".join(
        f'<p class="fonte-nome">{nome_html(c)}</p>'
        + "".join(f'<blockquote class="citacao"><p>{esc(q["texto"])}{pg(q["ref"], "", q["texto"])}</p></blockquote>' for q in cart.get(c["id"], {}).get("citacoes", []))
        for c in ([gemeo] if gemeo else []) + independentes if cart.get(c["id"], {}).get("citacoes"))
    fontes_grade = (f'<div class="ciencia expansao expansao-nomeada" data-arq="trechos literais · um grupo por nome">'
                    f'<p class="rotulo-fonte">De onde vem cada nome</p>{itens_fonte}</div>') if itens_fonte else ""

    # A entrada pelo que aconteceu com a pessoa, na Informação, e pelo curso, na Doutrina. Adequação das camadas, etapa 6, 09/11/2026.
    entrada_inicio = (
        (f'<section class="campo entrada-problemas em-modo modo-0" aria-labelledby="entrada-titulo"><h2 class="campo-titulo" id="entrada-titulo">O que aconteceu com você?</h2>'
         f'{lista_problemas(list(PROBLEMAS), "", "partes-curtas lista-duas")}'
         + (f'<p class="ver-reclamar"><a href="como-reclamar/">{esc(COMO_RECLAMAR["titulo"])}</a></p>' if COMO_RECLAMAR else "")
         + '</section>' if PROBLEMAS else "")
        + (f'<section class="campo entrada-curso em-modo modo-1 modo-2" aria-labelledby="entrada-curso-titulo"><h2 class="campo-titulo" id="entrada-curso-titulo">O regime, em curso</h2>'
           f'<ol class="partes-curtas lista-duas">' + "".join(f'<li><a href="doutrina/{c["slug"]}/">{esc(c["titulo"])}</a></li>' for c in CURSO) + '</ol></section>' if CURSO else ""))
    # Capa narrativa, decisão do autor de 10/11/2026. A história desce em quatro telas e termina em três portas.
    # Na Doutrina a história some e a capa abre nas portas. O vocabulário completo mora em conceitos/.
    def cena(campo_, classe=""):
        # A história da skin saiu da capa da Informação em 15/11/2026, por ordem do autor. Quem chega pela rede social
        # escolhe pelo que viveu, e a skin fica como um caminho entre outros. Na Ciência a história continua, com os trechos.
        return (f'<section class="cena {classe} em-modo modo-2">{ext_html("inicio", campo_, "")}</section>')
    # Portas com o mesmo contrato de conteúdo. Sobrelinha, título, uma frase, quatro entradas e uma saída.
    # Revisão de disposição de 12/11/2026, por ordem do autor, para as três portas terem a mesma altura pelo conteúdo.
    # Cinco portas pela perda, logo abaixo da pergunta aberta da capa, e a saída comum. Acréscimo de 15/11/2026, por ordem do autor.
    # Cada porta leva à sua família em problemas/. A quinta leva também à página de quem não é consumidor.
    def porta_perda(i):
        fid = FAMILIA_ID[i]
        nome, slugs = FAMILIAS_PROBLEMAS[i]
        n = len([s for s in slugs if s in PROBLEMAS])
        # 10/12/2026. A contagem do botão inclui a página extra que a família traz em problemas/, para bater com o destino.
        n += {"decide": bool(ALEM), "acesso": bool(SAIDA_RESP), "comum": bool(AVISO)}.get(fid, 0)
        # 17/11/2026, por ordem do autor. A mesma porta nos três modos. Na Doutrina e na Ciência ela mostra também as
        # situações do regime que os problemas dela acionam, para a capa ser a mesma casa com mais luzes acesas.
        letras = sorted({l for s in slugs if s in PROBLEMAS for l in PROBLEMAS[s].get("direitos", []) if re.fullmatch(r"[a-k]", l)})
        situacoes = ('<p class="porta-situacoes em-modo modo-1 modo-2">Situações ' + ", ".join(
            f'<a href="roteiro/{l}/">{l}</a>' for l in letras) + '</p>') if letras else ""
        return (f'<article class="porta porta-perda item-moldura">{figura("porta-" + fid, "", decorativa=True)}<h3><a href="problemas/#porta-{fid}">{esc(nome)}</a></h3>'
                f'{ext_html("inicio", "porta-" + fid, "")}{situacoes}'
                f'<p class="porta-mais"><a href="problemas/#porta-{fid}">{"Ver os " + str(n) + " casos" if n > 1 else "Ver o caso"}</a></p></article>')
    portas_perda = (f'<section class="portas portas-perda-secao" aria-labelledby="perda-titulo">'
                    f'<h2 class="portas-titulo" id="perda-titulo"><span class="em-modo modo-0">Comece pelo que aconteceu</span><span class="em-modo modo-1">Os conflitos, pela perda</span><span class="em-modo modo-2">Os casos, agrupados pela perda</span></h2>'
                    f'<div class="portas-grade grade-perda">{"".join(porta_perda(i) for i in range(len(FAMILIAS_PROBLEMAS)))}</div></section>')
    def chamada(campo_, modo):
        return (f'<span class="em-modo {modo}">' + "".join(f'<span class="chamada-linha">{esc(f)}</span> ' for f in re.split(r"(?<=[.!?])\s+", ext_texto("inicio", campo_))).strip() + '</span>')
    # A capa da Informação mostra o problema antes das portas, em quatro passos. Por ordem do autor de 17/11/2026,
    # cada modo tem capa própria. Informação pela perda, Doutrina pelo problema jurídico, Ciência pelo problema de pesquisa.
    titulos_passos = [("passo-pagou", "Você pagou"), ("passo-manda", "A empresa continuou mandando"),
                      ("passo-mudou", "Ela mudou, puniu ou desligou"), ("passo-ficou", "A perda ficou com você")]
    passos_capa = "".join(f'<li class="passo-capa"><span class="passo-num" aria-hidden="true">{i}</span><h3>{esc(t)}</h3>{ext_html("inicio", k, "")}</li>'
                          for i, (k, t) in enumerate(titulos_passos, 1))
    nomes_discretos = " · ".join(f'<a href="conceitos/{c["id"]}/">{nome_html(c)}</a>' for c in [EIXO] + ([gemeo] if gemeo else []) + independentes)
    corpo = f"""
    <section class="cena cena-titulo" aria-labelledby="titulo">
      <a class="emblema-autor em-modo modo-2" href="autor/" aria-label="Sobre o autor" title="Sobre o autor">{simbolo.svg(56)}</a>
      <h1 class="chamada" id="titulo">{chamada("chamada", "modo-0")}{chamada("chamada-doutrina", "modo-1")}{chamada("chamada-ciencia", "modo-2")}</h1>
      <div class="acolhimento em-modo modo-0">{ext_html("inicio", "acolhimento", "")}</div>
      <div class="acolhimento em-modo modo-1">{ext_html("inicio", "abertura-doutrina", "")}</div>
      <div class="acolhimento em-modo modo-2">{ext_html("inicio", "abertura-ciencia", "")}</div>
    </section>

    <section class="segunda-porta em-modo modo-0" aria-labelledby="segunda-porta-titulo">
      <h2 id="segunda-porta-titulo">{esc(ext_texto("inicio", "segunda-porta"))}</h2>
      {ext_html("inicio", "segunda-porta-texto", "")}
    </section>

    <section class="mecanismo-capa em-modo modo-0" aria-labelledby="mecanismo-titulo">
      <h2 class="portas-titulo" id="mecanismo-titulo">Como a perda acontece</h2>
      <ol class="passos-capa">{passos_capa}</ol>
    </section>

    <section class="cena capa-doutrina em-modo modo-1" aria-labelledby="regime-titulo">
      <h2 id="regime-titulo">O regime em um parágrafo</h2>
      {ext_html("inicio", "doutrina", "")}
      <nav class="ext saidas" aria-label="Por onde entrar"><ul class="partes-curtas">
        <li><a href="regime/">O regime em uma página, para imprimir e mandar</a></li>
        <li><a href="do-fato-ao-pedido/">Do fato ao pedido, de cada caso às situações</a></li>
        <li><a href="para-levar/">Instrumentos para levar, com ficha, matrizes e guias</a></li>
        <li><a href="roteiro/">Onze situações, com dever, prova e consequência</a></li>
        <li><a href="doutrina/">Doutrina, em quinze capítulos</a></li>
        <li><a href="legislacao/">Legislação citada, em texto integral</a></li>
        <li><a href="conceitos/">Vocabulário, com definição e critérios</a></li>
        <li><a href="objecoes/">Objeções e limites, e quando a plataforma tem razão</a></li>
      </ul></nav>
    </section>

    <section class="cena capa-doutrina em-modo modo-2" aria-labelledby="pesquisa-titulo">
      <h2 id="pesquisa-titulo">A pesquisa por dentro</h2>
      <nav class="ext saidas" aria-label="Por onde entrar na pesquisa"><ul class="partes-curtas">
        <li><a href="caderno/">Caderno de pesquisa</a></li>
        <li><a href="atlas/">Atlas dos conceitos</a></li>
        <li><a href="para-levar/pesquisa/">Para pesquisar e ensinar</a></li>
        <li><a href="objecoes/">Objeções e limites</a></li>
        <li><a href="objeto-e-instrumentos/">Objeto e instrumentos</a></li>
        <li><a href="metodo/">Método</a></li>
        <li><a href="fundamentos/">Fundamentos</a></li>
        <li><a href="dogmatica/">Dogmática</a></li>
        <li><a href="referencias/">Referências</a></li>
        <li><a href="tese/">Texto integral</a></li>
      </ul></nav>
    </section>

    <div class="historia-skin em-modo modo-2">
    <h2 class="cena-caso">O caso de origem. Você comprou uma skin. Ela é sua?</h2>
    {cena("cena-compra")}
    {cena("cena-mudanca", "cena-incomodo")}
    {cena("cena-virada", "cena-virada")}
    <div class="portas-texto">{ext_html("inicio", "portas", "")}</div>
    </div>

    {portas_perda}

    {capa_aviso()}

    {figura("inicio", "", destaque=True)}

    <section class="portas portas-mapa em-modo modo-0" aria-labelledby="portas-titulo">
      {mapa_siga("", titulo_id="portas-titulo")}
      {convite_jurista("")}
    </section>


    <section class="nomes-discretos" aria-labelledby="nomes-titulo">
      <h2 id="nomes-titulo">Isso tem nome</h2>
      <p>{nomes_discretos}</p>
      <p class="porta-mais"><a href="conceitos/">Todo o vocabulário</a></p>
    </section>

    <div class="inicio-fecho">
    <section class="convite" aria-label="Desnudar a arquitetura">
      {ext_html("inicio", "convite", "")}
      {botao_desnudar()}
    </section>

    <section class="secao ciencia" id="epigrafes" aria-labelledby="epigrafes-titulo">
      <h2 id="epigrafes-titulo">Epígrafes musicais</h2>
      {ext_html("inicio", "trilha", "")}
      <p><a class="botao" href="epigrafes/">{esc(ext_texto("epigrafes", "titulo") or "As nove canções")}</a></p>
    </section>
    </div>
"""
    termos = [{
        "@type": "DefinedTerm",
        "@id": url_conceito(c["id"]),
        "name": c["nome"],
        "description": canonica(c)["texto"],
        "url": url_conceito(c["id"]),
        "inDefinedTermSet": BASE + "/#atlas",
    } for c in conceitos_do_atlas()]
    jsonld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Thesis",
                "@id": BASE + "/#tese",
                "name": TITULO_TESE,
                "author": {"@type": "Person", "name": "Victor Luiz Pereira de Andrade", "alternateName": "Victor L. P. Andrade"},
                "datePublished": "2026",
                "funder": {"@type": "Organization", "name": "Coordenação de Aperfeiçoamento de Pessoal de Nível Superior (CAPES)", "url": "https://www.gov.br/capes"},
                "funding": {"@type": "Grant", "identifier": "88887.670298/2022-00", "funder": {"@type": "Organization", "name": "CAPES"}},
                "inSupportOf": "Doutorado em Direito",
                "sourceOrganization": {"@type": "CollegeOrUniversity", "name": "Universidade Estadual Paulista (UNESP)"},
                "inLanguage": "pt-BR",
                "url": f"{BASE}/tese/{PDF_NOME}",
                "keywords": ["objeto imaterial de consumo", "feixe de fruição governada", "vulnerabilidade semiótica",
                             "Lex Plataformae", "ordem constitucional e econômica", "direito do consumidor",
                             "função social da propriedade intelectual"],
            },
            {"@type": "DefinedTermSet", "@id": BASE + "/#atlas", "name": "Atlas Lex Plataformae",
             "inLanguage": "pt-BR", "isBasedOn": BASE + "/#tese", "hasDefinedTerm": termos},
        ],
    }
    desc = "O que a plataforma tomou de você? Como a perda acontece depois da compra, por onde começar e o que você pode exigir."
    corpo = f'<div class="pagina-inicio">{corpo}</div>'
    (SAIDA / "index.html").write_text(pagina("Lex Plataformae · O que a plataforma tomou de você?", desc, corpo, "", "", jsonld, camada="mista"), encoding="utf-8")

    # A página do vocabulário, em conceitos/. Antes era a seção #conceitos da capa. Decisão do autor de 10/11/2026.
    pre, base_v = "../", ""
    eixo_c = "".join(x.replace('href="conceitos/', 'href="') for x in [eixo_cartoes])
    cartoes_c = cartoes.replace('href="conceitos/', 'href="')
    fontes_c = fontes_grade.replace('href="tese/', 'href="../tese/')
    passos_v = "".join(html_passo(s_, base_v) for s_ in p["sequencia"])
    fora_v = fora.replace('href="conceitos/', 'href="')
    dados_v = dict(dados_leituras, alvos={k: destino_pagina(pp["trecho"]["ref"], pre, pp["trecho"]["texto"]) for k, pp in D["percursos"].items()})
    corpo_v = f"""<div class="pagina-vocabulario">
    <section class="campo" id="conceitos" aria-labelledby="conceitos-titulo">
      <h1 class="campo-titulo" id="conceitos-titulo">{TITULO_VOCABULARIO}</h1>
      <div class="campo-texto">{ext_html("inicio", "nome", pre)}</div>
      <ul class="eixo-cartoes" data-arq="eixo · o OIC organiza juridicamente o feixe de fruição governada">{eixo_c}</ul>
      <div class="campo-topo ciencia" data-arq="integração · conceitos independentes que funcionam integrados sob o OIC">
        {ROTULO_FONTE}<blockquote class="citacao"><p>{esc(oic_def["texto"])}{pg(oic_def["ref"], pre, oic_def["texto"])}</p></blockquote>
        {f'<blockquote class="citacao integra"><p>{esc(gatilho["texto"])}{pg(gatilho["ref"], pre, gatilho["texto"])}</p></blockquote>' if gatilho else ""}
      </div>
      <div class="campo-texto">{ext_html("inicio", "mapa", pre)}</div>
      <ul class="grade-conceitos" data-arq="conceitos independentes · sem ordem nem hierarquia">{cartoes_c}<li class="cartao-mais"><a class="cartao cartao-ideia" href="{pre}instrumentos/"><span class="cartao-frase">As palavras que o caminho toma emprestadas da economia, da semiótica e de outros campos.</span><b>Conceitos que vêm de outros campos</b></a></li></ul>
      {fontes_c}
    </section>
    {derivados_vocabulario(pre)}
    {ampliacoes_vocabulario(pre)}

    <section class="secao leituras ciencia" aria-labelledby="leituras-titulo">
      <h2 id="leituras-titulo">Três leituras do texto integral</h2>
      <p>O texto integral também percorre os conceitos em três ordens. São leituras do texto, não hierarquia entre os conceitos.</p>
      <p class="nota-par">Acréscimo posterior de 05/11/2026. A ligação “organiza juridicamente o” é posterior ao texto integral, cujo resumo diz “enquanto feixe de fruição governada” (p. 11).</p>
      <fieldset class="percursos">
        <legend>Escolha uma leitura</legend>
        <div class="seletor">{opcoes}</div>
        <p class="logica" id="logica" aria-live="polite">{esc(p["logica"])} <q>{esc(p["trecho"]["texto"])}</q>{pg(p["trecho"]["ref"], pre, p["trecho"]["texto"])}</p>
      </fieldset>
      <ul class="sequencia" id="sequencia" data-base="{base_v}" aria-label="{esc(p["nome"])}" data-arq="leitura · ordem do texto, não hierarquia">{passos_v}</ul>
      <div class="fora" id="fora">{fora_v}</div>
      <p class="ver-mais"><a href="{pre}atlas/">As três leituras lado a lado, no atlas dos conceitos</a></p>
      <script type="application/json" id="leituras-dados">{json.dumps(dados_v, ensure_ascii=False).replace("</", "<\\/")}</script>
    </section>

    </div>"""
    (SAIDA / "conceitos").mkdir(parents=True, exist_ok=True)
    (SAIDA / "conceitos" / "index.html").write_text(
        pagina("Vocabulário para contestar o consumo digital · Lex Plataformae",
               "Os nove nomes que respondem, cada um, por uma parte do que acontece com o que se compra no mundo digital.",
               corpo_v, pre, "conceitos/", {}, camada="mista"), encoding="utf-8")


def derivados_vocabulario(pre):
    """Os conceitos derivados no Vocabulário, em todos os modos, abaixo dos nove. Antes só se chegava a eles por instrumentos/,
    pelo Caminho e por links entre eles. Ordem do autor de 13/12/2026, que não achou o cativeiro identitário no Vocabulário."""
    nomes = sorted(n for n in DERIVADOS if n not in FICHA_DERIVADO)
    lis = "".join(f'<li><a class="cartao cartao-ideia" href="{pre}{caminho_derivado(n)}"><span class="cartao-frase">{esc(PERGUNTA_TERMO.get(n, ""))}</span><b>{esc(n)}</b></a></li>'
                  for n in nomes)
    return (f'<section class="secao derivados-vocabulario" id="derivados" aria-labelledby="derivados-titulo" '
            f'data-arq="conceitos derivados · ao lado dos nove"><h2 id="derivados-titulo">Os nomes que nascem dos nove</h2>'
            f'<ul class="grade-conceitos">{lis}</ul></section>')


def ampliacoes_vocabulario(pre):
    """Os nomes que o vocabulário ganhou depois da tese, na Doutrina e na Ciência. Nenhum deles entra como décimo conceito.
    Correção de 24/11/2026, depois de o autor não achar a autometria em conceitos/."""
    itens = []
    if ALEM:
        itens.append(("Objeto Imaterial de Fruição Governada (OIFG)", f"{pre}alem-do-consumo/#o-que-e",
                      "O gênero civil de que o OIC é a espécie consumerista, para quem depende de uma plataforma sem ser consumidor.",
                      "15/11/2026", "Nome acrescentado em 15 de novembro de 2026."))
    if SAIDA_RESP:
        itens.append(("Autometria", f"{pre}conceitos/autometria/",
                      "O critério que mede os deveres do fornecedor pelas escolhas que ele mesmo fez.",
                      "24/11/2026", "Nome acrescentado em 24 de novembro de 2026."))
    if not itens:
        return ""
    lis = "".join(f'<li><a class="cartao cartao-ideia" href="{href}"><span class="cartao-frase">{esc(frase)}</span><b>{esc(nome)}</b></a>'
                  f'<p class="cartao-marca">{marca_acrescimo(data, explica)}</p></li>' for nome, href, frase, data, explica in itens)
    return (f'<section class="secao em-modo modo-1 modo-2 ampliacoes-vocabulario" id="ampliacoes" aria-labelledby="ampliacoes-titulo" '
            f'data-arq="acréscimo posterior · fora do texto da tese de 2026"><h2 id="ampliacoes-titulo">Dois nomes que ampliam o vocabulário</h2>'
            f'<p>O vocabulário cresce sem virar lista de dez. Um nome alcança quem não é consumidor, e o outro mede quanto cada caso exige.</p>'
            f'<ul class="grade-conceitos grade-ampliacoes">{lis}</ul></section>')


def gerar_conceito(c):
    prefixo = "../../"
    base = "../"
    if c["tipo"] == "roteiro":
        sobre = f'Fora dos nove · enunciado dos Parâmetros · {c["secao"]}'
    elif c["tipo"] == "bens":
        sobre = "Bens protegidos · fora dos nove"
    else:
        sobre = "Conceito · eixo de integração dos demais" if c.get("eixo") else "Conceito"
    selos = f'<span class="selo" data-arq="versão · o conteúdo segue em revisão pelo autor">Versão {VERSAO}</span>'
    if c.get("par"):
        rot = "Em par com "
        selos += f'<a class="selo gemeo" href="{base}{c["par"]["id"]}/">{rot}{nome_html(POR_ID[c["par"]["id"]])}</a>'

    partes = []
    ja_na_doutrina = trechos_da_doutrina(f'conceito {c["id"]}')
    for f in c["campos"]:
        r = f["rotulo"]
        f = dict(f, citacoes=[q for q in f.get("citacoes", []) if not any(q["texto"] in trecho for trecho in ja_na_doutrina)])
        if not f["citacoes"] and not f.get("texto") and r != "Onde vive":
            continue
        if r == "Onde vive":
            itens = re.split(r",\s*(?![^()]*\))", f["texto"].rstrip("."))
            lis = []
            for i in itens:
                sec = secao_de_lugar(i.strip())
                rotulo = esc(i.strip())
                lis.append(f'<li><a href="{prefixo}tese/{sec["slug"]}/">{rotulo}</a></li>' if sec else f"<li>{rotulo}</li>")
            partes.append('<section class="bloco ciencia"><h2>Onde vive na tese</h2><ul class="lugares" data-arq="âncora · seções da tese, com link para o texto">'
                          + "".join(lis) + "</ul></section>")
            continue
        if r == "Nota do autor":
            partes.append('<section class="nota-autor" data-arq="acréscimo posterior · fora do texto da tese de 2026">'
                          f'<p class="sobrelinha">Nota do autor</p><p>{esc(f["texto"])}</p></section>')
            continue
        # Notas sobre a estrutura da tese e sobre decisões do site ficam na Ciência. A Doutrina não fica referenciando a tese.
        meta_inteiro = r in CAMPOS_SO_CIENCIA or (f["texto"] or "").startswith("Pendência")
        if r in CAMPOS_SO_CIENCIA or (meta_inteiro and not f["citacoes"]):
            bloco = f'<section class="bloco ciencia"><h2>{esc(r)}</h2>'
        else:
            rotulo_h = re.sub(r"\s+(d[oa]s?\s+\d+(?:\.\d+)+)$", r'<span class="ciencia"> \1</span>', esc(r))
            if r in ROTULO_FICHA:
                rotulo_h = f'<span class="em-modo modo-1">{esc(ROTULO_FICHA[r])}</span><span class="em-modo modo-0 modo-2">{esc(r)}</span>'
            bloco = f'<section class="bloco"><h2>{rotulo_h}</h2>'
        if f["texto"]:
            if meta_inteiro:
                bloco += f'<p class="ciencia">{com_ancoras(f["texto"], prefixo)}</p>'
            else:
                bloco += "<p>" + " ".join(
                    f'<span class="ciencia">{com_ancoras(fr, prefixo)}</span>' if PADRAO_META.search(fr) else com_ancoras(fr, prefixo)
                    for fr in re.split(r'(?<=[.!?])\s+(?=[A-ZÁÉÍÓÚ"“])', f["texto"])) + "</p>"
        for q in f["citacoes"]:
            if r == "Definição canônica proposta":
                bloco += ('<blockquote class="canonica" data-arq="citação literal · definição proposta">'
                          f'<p><mark>{esc(q["texto"])}</mark>{pg(q["ref"], prefixo, q["texto"])}</p></blockquote>')
            else:
                classe = "citacao nao-e" if r == "O que não é" else "citacao"
                bloco += f'<blockquote class="{classe}"><p>{esc(q["texto"])}{pg(q["ref"], prefixo, q["texto"])}</p></blockquote>'
        partes.append(bloco + "</section>")

    linhas = []
    for p in D["percursos"].values():
        for s in p["sequencia"]:
            if s["id"] == c["id"] or s.get("par") == c["id"]:
                linhas.append(f'<li><b>{esc(p["nome"])}</b><span>{esc(s["papel"])}</span></li>')
    if linhas:
        partes.append('<section class="bloco ciencia"><h2>Nas três leituras</h2><ul class="nos-percursos">' + "".join(linhas) + "</ul></section>")
    elif c["tipo"] == "conceito":
        partes.append('<section class="bloco ciencia"><h2>Nas três leituras</h2><p>Não aparece em nenhuma das três leituras.</p></section>')

    letras = [l for l, (_, ids) in ROTEIRO_MAPA.items() if c["id"] in ids]
    nomes = nomeacoes().get(c["id"], {})
    itens_rot = [f'<li><a href="{prefixo}roteiro/#{l}">{esc(SITUACOES.get(l, "Bloco " + l))}</a></li>' for l in letras] if POR_NUMERO.get("7.1.2") else []
    itens_rot += [f'<li><a href="{prefixo}{caminho}">{esc(rotulo)}</a> <span class="vezes">{esc(det)}</span></li>' for rotulo, caminho, det in nomes.get("Roteiro", [])]
    nas_situacoes = ""
    if itens_rot:
        nas_situacoes = ('<section class="bloco nas-situacoes"><h2>Nas situações</h2>'
                      + ('<p class="nota-camada ciencia">Os blocos seguem o enunciado do 7.1.1 a que cada um corresponde. As demais situações também operam com o conceito.</p>' if nomes.get("Roteiro") and letras else "")
                      + '<ul class="lugares">' + "".join(itens_rot) + "</ul></section>")
    if nomes.get("Laboratório"):
        partes.append('<section class="bloco ciencia"><h2>Nas plataformas</h2><p class="nota-camada">As famílias de plataforma em que o conceito opera.</p><ul class="lugares">'
                      + "".join(f'<li><a href="{prefixo}{caminho}">{esc(rotulo)}</a> <span class="vezes">{esc(det)}</span></li>' for rotulo, caminho, det in nomes["Laboratório"])
                      + "</ul></section>")

    outros_nav = ""
    if c["tipo"] == "conceito":
        outros = em_ordem([x for x in conceitos_do_atlas() if x is not c and not x.get("eixo")])
        lista = ([] if c.get("eixo") else [EIXO]) + outros
        outros_nav = (f'<nav class="outros" aria-label="Os outros {ORDINAIS_N[len(lista)]} nomes"><h2>Os outros {ORDINAIS_N[len(lista)]} nomes</h2><ul>'
                      + "".join(f'<li><a href="{base}{x["id"]}/">{nome_html(x)}</a></li>' for x in lista) + "</ul></nav>")

    e = EXTERNA.get(c["id"]) if c["tipo"] == "conceito" else None
    can = canonica(c)
    jsonld = {"@context": "https://schema.org", "@type": "DefinedTerm", "@id": url_conceito(c["id"]), "name": c["nome"],
              **({"alternateName": nome_comum(c, False)} if c["id"] in NOME_COMUM else {}),
              "description": can["texto"] if can else "", "url": url_conceito(c["id"]), "inLanguage": "pt-BR",
              "inDefinedTermSet": {"@type": "DefinedTermSet", "@id": BASE + "/#atlas", "name": "Atlas Lex Plataformae"},
              "author": {"@type": "Person", "name": "Victor Luiz Pereira de Andrade"}}
    destino = SAIDA / "conceitos" / c["id"]
    destino.mkdir(parents=True, exist_ok=True)

    if e:
        def bloco_ext(campo_, rotulo=None, classe=""):
            b = e.get(campo_)
            if not b:
                return ""
            rotulo = b.get("pergunta") or rotulo
            return (f'<section class="ext {classe}">' + (f'<p class="rotulo-ext">{esc(rotulo)}</p>' if rotulo else "")
                    + "".join(f"<p>{esc(t)}</p>" for t in b["paragrafos"]) + expansao(b["citacoes"], prefixo) + "</section>")
        nome_b = e.get("nome", {"paragrafos": [], "citacoes": []})
        resto = re.sub(r"^.*?[.!?]\s+", "", " ".join(nome_b["paragrafos"]), count=1)
        duvida = ext_texto(c["id"], "duvida")
        externo = (
            f'<a class="voltar" href="{prefixo}conceitos/">← Todo o vocabulário</a>'
            f'<header class="folha-cabeca ext-cabeca"><h1><span class="em-modo modo-0 modo-2">{esc(ext_texto(c["id"], "titulo"))}</span>'
            f'<span class="em-modo modo-1">{nome_html(c)}</span></h1></header>'
            '<div class="pilha em-modo modo-0 modo-2">'
            + bloco_ext("fenomeno", classe="fenomeno")
            + f'<section class="ext nome-ext"><h2 class="nome-conceito"><span class="chapado">{nome_html(c)}</span></h2>'
            + (f"<p>{esc(resto)}</p>" if resto else "") + expansao(nome_b["citacoes"], prefixo) + "</section>"
            + figura(f'ideia-{c["id"]}', prefixo)
            + bloco_ext("imagem", "Como imaginar isso?", "didatico imagem")
            + bloco_ext("mecanismo", "Como isso funciona?", "didatico mecanismo")
            + bloco_ext("caso", "Como isso aparece na prática?", "didatico caso")
            + bloco_ext("importa", "Por que isso importa?")
            + bloco_ext("limite", "Quais são os limites?", "limite")
            + (secao_direitos(direitos_da_ideia(c["id"]), prefixo) if direitos_da_ideia(c["id"]) else "")
            + no_percurso(c["id"], prefixo)
            + (f'<section class="ext duvida"><p class="pergunta-final">{esc(duvida)}</p>{botao_desnudar(True)}</section>' if duvida else "")
            + "</div>")
        doutrina = f'<div class="pilha doutrina em-modo modo-1 modo-2">{doutrina_html(f"conceito {c["id"]}", prefixo)}{nas_situacoes}{no_curso_html(capitulo_curso(slug=CURSO_CONCEITO.get(c["id"])), prefixo)}</div>'
        nota_nome = ""
        if c["id"] in NOME_COMUM:
            genitivo = "A variação “plataformae” corresponde ao genitivo singular de primeira declinação, sinalizando “da plataforma”"
            nota_nome = ('<section class="nota-autor ciencia" data-arq="acréscimo posterior · fora do texto da tese de 2026">'
                         f'<p class="sobrelinha">Nome em português · acréscimo de {DATA_NOME_COMUM}</p>'
                         f'<p>Desde {DATA_NOME_COMUM}, nos modos Informação e Doutrina, o site chama este conceito de {esc(nome_comum(c, False))}, '
                         f'a tradução literal do nome em latim. O nome {esc(c["nome"])} segue neste modo e no nome do site.</p>'
                         f'<blockquote class="citacao"><p>{esc(genitivo)}{pg("p. 27", prefixo, genitivo)}</p></blockquote></section>')
        arquitetura = (f'<div class="ciencia arquitetura" data-arq="arquitetura · o conceito no texto integral">'
                       f'<header class="folha-cabeca"><p class="sobrelinha"><span class="ciencia">{esc(sobre)}</span></p><h2 class="titulo-interno">{nome_html(c)}</h2><div class="selos ciencia">{selos}</div></header>'
                       + nota_nome + "".join(partes) + "</div>")
        corpo = f'<article class="folha conceito-pagina">{externo}{doutrina}{arquitetura}{outros_nav}</article>'
        desc = ext_texto("cartoes", c["id"]) or (resumo(can["texto"]) if can else c["nome"])
        (destino / "index.html").write_text(
            pagina(f'{nome_titulo(c)} · Conceitos · Lex Plataformae', desc, corpo, prefixo, f'conceitos/{c["id"]}/', jsonld, camada="mista", imagem=c["id"],
                   irmas=("O vocabulário", [(nome_html(x), f'../{x["id"]}/', x is c) for x in em_ordem(conceitos_do_atlas())])), encoding="utf-8")
        return

    corpo = (f'<article class="folha"><a class="voltar" href="{prefixo}conceitos/">← Todo o vocabulário</a>'
             f'<header class="folha-cabeca"><p class="sobrelinha ciencia">{esc(sobre)}</p><h1>{nome_html(c)}</h1><div class="selos ciencia">{selos}</div></header>'
             f'<div class="pilha doutrina">{doutrina_html(f"conceito {c["id"]}", prefixo)}{nas_situacoes}{no_curso_html(capitulo_curso(slug=CURSO_CONCEITO.get(c["id"])), prefixo)}</div>'
             '<div class="ciencia arquitetura">' + "".join(partes) + "</div>" + outros_nav + "</article>")
    desc = resumo(can["texto"]) if can else c["nome"]
    (destino / "index.html").write_text(
        pagina(f'{nome_titulo(c)} · Conceitos · Lex Plataformae', desc, corpo, prefixo, f'conceitos/{c["id"]}/', jsonld,
               irmas=("O vocabulário", [(nome_html(x), f'../{x["id"]}/', False) for x in em_ordem(conceitos_do_atlas())])), encoding="utf-8")


def conceitos_por_secao():
    """Para cada seção da tese, os conceitos do site que a citam em 'Onde vive'."""
    mapa = {}
    for c in D["conceitos"]:
        f = campo(c, "Onde vive")
        if not f:
            continue
        for i in re.split(r",\s*(?![^()]*\))", f["texto"].rstrip(".")):
            sec = secao_de_lugar(i.strip())
            if sec:
                mapa.setdefault(sec["slug"], [])
                if c not in mapa[sec["slug"]]:
                    mapa[sec["slug"]].append(c)
    return mapa


def ancestrais(sec):
    n = sec["n"]
    if not n:
        return []
    partes = n.split(".")
    return [POR_NUMERO[".".join(partes[:k])] for k in range(1, len(partes)) if ".".join(partes[:k]) in POR_NUMERO]


def irmas_da_secao(sec):
    """As seções do mesmo capítulo. Fora dos capítulos numerados, as partes de primeiro nível do texto integral."""
    if sec["n"]:
        cap = sec["n"].split(".")[0]
        return [x for x in SECOES if x["n"] and x["n"].split(".")[0] == cap]
    return [x for x in SECOES if not x["n"] or "." not in x["n"]]


def rotulo_secao(sec):
    return f'{sec["n"]} {sec["titulo"]}' if sec["n"] else sec["titulo"].capitalize()


def rotulo_secao_html(sec):
    """O rótulo da seção para a página. O número só aparece em Ciência, porque fora da tese ele atrapalha o raciocínio."""
    if not sec["n"]:
        return esc(sec["titulo"].capitalize())
    return f'<span class="num-secao">{esc(sec["n"])} </span>{esc(sec["titulo"])}'


PLANO_INICIOS = [("Após a exposição", ["1", "2"]), ("A terceira seção", ["3"]), ("A quarta seção", ["4"]),
                  ("Ao longo de tais seções", None), ("Na quinta seção", ["5"]), ("A sexta seção", ["6"]),
                  ("A sétima seção", ["7"]), ("Ao final, a oitava seção", ["8"])]
# O nome que o leitor vê para cada camada, como no menu de cada modo. As chaves internas continuam as mesmas.
ROTULO_CAMADA = {"Atlas": "Conceitos", "Roteiro": "Para operar", "Laboratório": "Plataformas"}
CAMADA_ENDERECO = {"Atlas": "", "Roteiro": "roteiro/", "Laboratório": "plataformas/", "Fundamentos": "fundamentos/", "Método": "metodo/", "Dogmática": "dogmatica/", "Epígrafes": "epigrafes/"}


def plano_da_tese(prefixo, usos, por_secao):
    """O plano da obra, nas palavras da introdução, com o lugar de cada seção primária no site."""
    intro = POR_NUMERO.get("1")
    if not intro:
        return ""
    blocos = intro["blocos"]
    i = next((k for k, b in enumerate(blocos) if "organiza-se em oito seções" in b["html"]), None)
    if i is None:
        return ""
    pagina_atual = intro["pagina_inicio"]
    for b in blocos[:i]:
        for m in re.finditer(r'id="p(\d+)"', b["html"]):
            pagina_atual = int(m.group(1))
    texto = " ".join(b["html"] for b in blocos[i:i + 4])
    padrao = "|".join(re.escape(x) for x, _ in PLANO_INICIOS)
    marca = r'<span class="pg-marca"[^>]*>[^<]*</span>\s*'
    pedacos = [p.strip() for p in re.split(f"(?=(?:{padrao}))", texto) if p.strip()]
    # Marca de página no fim de um pedaço pertence ao começo do seguinte.
    for k in range(len(pedacos) - 1):
        m = re.search(f"((?:{marca})+)$", pedacos[k])
        if m:
            pedacos[k], pedacos[k + 1] = pedacos[k][:m.start()].strip(), m.group(1) + pedacos[k + 1]
    itens = []
    for pedaco in pedacos:
        m = re.match(f"((?:{marca})+)", pedaco)
        if m:
            pagina_atual = int(re.findall(r'id="p(\d+)"', m.group(1))[-1])
        inicio_pag = pagina_atual
        for x in re.findall(r'id="p(\d+)"', pedaco[m.end() if m else 0:]):
            pagina_atual = int(x)
        ref = f"p. {inicio_pag}" if inicio_pag == pagina_atual else f"p. {inicio_pag}-{pagina_atual}"
        limpo = re.sub(marca, "", pedaco).strip()
        alvo = next((caps for inicio, caps in PLANO_INICIOS if limpo.startswith(inicio)), "lead")
        itens.append([alvo, limpo, ref])
    # O comentário sobre as seções 3 e 4 acompanha a quarta seção.
    juntos = []
    for alvo, limpo, ref in itens:
        if alvo is None and juntos:
            juntos[-1][1] += " " + limpo
        else:
            juntos.append([alvo, limpo, ref])
    lead = next((x for x in juntos if x[0] == "lead"), None)

    def camadas(cap):
        nomes = []
        for sec in SECOES:
            if sec["n"] == cap or (sec["n"] or "").startswith(cap + "."):
                if por_secao.get(sec["slug"]) and "Atlas" not in nomes:
                    nomes.append("Atlas")
                for camada, _, _ in usos.get(sec["slug"], []):
                    if camada in CAMADA_ENDERECO and camada not in nomes:
                        nomes.append(camada)
        return nomes

    lis = []
    for alvo, limpo, ref in juntos:
        if alvo == "lead":
            continue
        caps = "".join(f'<li><a href="{POR_NUMERO[c]["slug"]}/">{"Introdução" if c == "1" else f'<span class="num num-secao">Seção {c}</span> ' + esc(POR_NUMERO[c]["titulo"])}</a>'
                       f' <span class="pag ciencia">p. {POR_NUMERO[c]["pagina_inicio"]} a {POR_NUMERO[c]["pagina_fim"]}</span></li>'
                       for c in alvo if c in POR_NUMERO)
        nomes = []
        for c in alvo:
            for n in camadas(c):
                if n not in nomes:
                    nomes.append(n)
        no_site = ('<p class="plano-site"><span class="sobrelinha">No site</span> '
                   + " · ".join(f'<a href="{prefixo}{CAMADA_ENDERECO[n]}">{esc(ROTULO_CAMADA.get(n, n))}</a>' for n in nomes) + "</p>") if nomes else ""
        lis.append(f'<li><ul class="plano-caps">{caps}</ul><blockquote class="citacao"><p>{html_do_corpus(limpo, intro["slug"], prefixo)}{pg(ref, prefixo, _plano(limpo))}</p></blockquote>{no_site}</li>')
    abertura = f'<blockquote class="citacao"><p>{html_do_corpus(lead[1], intro["slug"], prefixo)}{pg(lead[2], prefixo, _plano(lead[1]))}</p></blockquote>' if lead else ""
    return (f'<section class="bloco plano" id="plano" data-arq="estrutura · o plano da obra nas palavras da introdução"><h2>O plano da tese</h2>{abertura}'
            f'<ol class="plano-lista">{"".join(lis)}</ol></section>')


def gerar_tese():
    if not SECOES:
        return
    pasta = SAIDA / "tese"
    pasta.mkdir(exist_ok=True)
    por_secao = conceitos_por_secao()
    usos = usos_por_secao()

    # Índice da tese, com resumo e sumário.
    itens = []
    for sec in SECOES:
        nivel = sec["n"].count(".") if sec["n"] else 0
        itens.append(f'<li class="nivel-{nivel}"><a href="{sec["slug"]}/"><span class="num num-secao">{esc(sec["n"])}</span>'
                     f'<span class="tit">{esc(sec["titulo"])}</span></a><span class="pag ciencia">p. {sec["pagina_inicio"]}</span></li>')
    resumo = C.get("resumo")
    bloco_resumo = ""
    if resumo:
        chaves = "".join(f"<li>{esc(k)}</li>" for k in resumo["palavras_chave"])
        bloco_resumo = (f'<section class="bloco" id="resumo"><h2>Resumo</h2><p>{esc(resumo["texto"])}</p>'
                        f'<ul class="lugares">{chaves}</ul></section>')
    abertura = "".join(f'<li>{esc(e["artista"])}, <cite>{esc(e["faixa"])}</cite> ({e["ano"]})</li>' for e in C.get("epigrafe_abertura", []))
    corpo = (
        '<article class="folha leitura">'
        '<header class="folha-cabeca"><p class="sobrelinha">Texto integral · seção por seção</p>'
        f'<h1>{esc(TITULO_TESE)}</h1>'
        f'<p><a class="botao" href="{PDF_NOME}">Baixar o texto integral em PDF</a></p></header>'
        f'{bloco_resumo}'
        '<section class="bloco"><h2>Como ler aqui</h2><p>O texto de cada seção é o do original, extraído do PDF e conferido por script. '
        'Em Ciência, cada página impressa aparece marcada no ponto em que começa. Nos outros modos, a página aparece ao passar o mouse ou tocar no parágrafo, '
        'com a referência pronta para copiar. As notas de rodapé vêm ao fim de cada seção. '
        '<span class="ciencia">As letras das epígrafes estão no PDF.</span>'
        + (f' <span class="ciencia">As duas epígrafes gerais são {" e ".join(credito_epigrafe(e) for e in C.get("epigrafe_abertura", []))}, e a segunda abre também a introdução.</span>' if C.get("epigrafe_abertura") else "")
        + ' <span class="ciencia">A página das <a href="../epigrafes/">epígrafes musicais</a> conta o que cada uma das nove anuncia.</span>' +
        '</p></section>'
        + plano_da_tese("../", usos, por_secao) +
        f'<nav class="bloco sumario" aria-label="Sumário"><h2>Sumário</h2><ol>{"".join(itens)}</ol></nav>'
        '</article>'
    )
    jsonld = {"@context": "https://schema.org", "@type": "Thesis", "@id": BASE + "/#tese", "name": TITULO_TESE,
              "author": {"@type": "Person", "name": "Victor Luiz Pereira de Andrade"}, "datePublished": "2026",
              "inLanguage": "pt-BR", "abstract": resumo["texto"] if resumo else None,
              "keywords": resumo["palavras_chave"] if resumo else None, "url": BASE + "/tese/"}
    (pasta / "index.html").write_text(
        pagina("Texto integral · Do regime jurídico do Objeto Imaterial de Consumo (OIC) sob a Lex Plataformae", resumir_texto(resumo["texto"]) if resumo else TITULO_TESE, corpo, "../", "tese/", jsonld, camada="mista", lei=False,
               meta_extra=metas_highwire(resumo)),
        encoding="utf-8")

    # Uma página por seção.
    for i, sec in enumerate(SECOES):
        prefixo = "../../"
        trilha = ['<a href="../">Texto integral</a>'] + [f'<a href="../{a["slug"]}/">{rotulo_secao_html(a)}</a>' for a in ancestrais(sec)]
        faixa_pag = f'p. {sec["pagina_inicio"]}' + (f' a {sec["pagina_fim"]}' if sec["pagina_fim"] != sec["pagina_inicio"] else "")
        partes = []
        epigrafes_sec = list(sec.get("epigrafes", []))
        if sec["n"] == "1":
            epigrafes_sec += [e for e in C.get("epigrafe_abertura", []) if e.get("abre", "").startswith("1 ")]
        for e in epigrafes_sec:
            partes.append(f'<aside class="epigrafe-ref ciencia" data-arq="epígrafe · a letra está no PDF">'
                          f'<p class="sobrelinha">Epígrafe</p><p>{credito_epigrafe(e)}. '
                          f'<a href="{prefixo}epigrafes/#epigrafe-{e["ordem"]}">O que ela anuncia</a> · <a href="../{PDF_NOME}#page={e["pagina_pdf"]}">Ler a epígrafe no PDF</a>.</p></aside>')
        for b in sec["blocos"]:
            if b["tipo"] == "citacao":
                partes.append(f'<blockquote class="citacao-longa"{attrs_ref(b, prefixo)}>{b["html"]}</blockquote>')
            elif b["tipo"] == "tabela":
                partes.append(f'<div class="tabela-tese">{b["html"]}</div>')
            elif b["tipo"] == "marca":
                partes.append(f'<p class="marca-solta">{b["html"]}</p>')
            else:
                partes.append(f"<p{attrs_ref(b, prefixo)}>{b['html']}</p>")
        notas = ""
        if sec["notas"]:
            notas = ('<section class="notas" aria-labelledby="notas-titulo"><h2 id="notas-titulo">Notas</h2><ol>'
                     + "".join(f'<li id="n{n["n"]}" value="{n["n"]}">{n["html"]} <a class="volta" href="#r{n["n"]}" aria-label="Voltar à chamada da nota {n["n"]}">↩</a></li>' for n in sec["notas"])
                     + "</ol></section>")
        aqui = por_secao.get(sec["slug"], [])
        conceitos_aqui = ""
        for tipo, rotulo in (("conceito", "Conceitos nesta seção"), ("roteiro", "Parâmetros com ficha nesta seção"), ("bens", "Bens protegidos nesta seção")):
            deste = [c for c in aqui if c["tipo"] == tipo]
            if deste:
                conceitos_aqui += (f'<aside class="conceitos-aqui" data-arq="fichas · conceitos que vivem nesta seção">'
                                   f'<p class="sobrelinha">{rotulo}</p><ul>'
                                   + "".join(f'<li><a href="{prefixo}conceitos/{c["id"]}/">{nome_html(c)}</a></li>' for c in em_ordem(deste))
                                   + "</ul></aside>")
        if usos.get(sec["slug"]):
            conceitos_aqui += ('<aside class="conceitos-aqui camadas-aqui ciencia" data-arq="estrutura · páginas das camadas que trazem esta seção">'
                               '<p class="sobrelinha">Esta seção nas camadas do site</p><ul>'
                               + "".join(f'<li><a href="{prefixo}{caminho}">{esc(ROTULO_CAMADA.get(camada, camada))} · {esc(rotulo)}</a></li>' for camada, rotulo, caminho in usos[sec["slug"]])
                               + "</ul></aside>")
        ant = SECOES[i - 1] if i > 0 else None
        prox = SECOES[i + 1] if i + 1 < len(SECOES) else None
        viz = ('<nav class="vizinhos" aria-label="Seções vizinhas">'
               + (f'<a href="../{ant["slug"]}/">← {rotulo_secao_html(ant)}</a>' if ant else "<span></span>")
               + (f'<a href="../{prox["slug"]}/">{rotulo_secao_html(prox)} →</a>' if prox else "<span></span>") + "</nav>")
        titulo = sec.get("titulo_html") or esc(rotulo_secao(sec))
        if sec["n"] and titulo.startswith(sec["n"] + " "):
            titulo = f'<span class="num-secao">{esc(sec["n"])} </span>' + titulo[len(sec["n"]) + 1:]
        corpo = (f'<article class="folha leitura texto-integral"><nav class="trilha" aria-label="Você está em">{" › ".join(trilha)}</nav>'
                 f'<header class="folha-cabeca"><p class="sobrelinha ciencia">{"Seção " + esc(sec["n"]) if sec["n"] else "Referências"} · {faixa_pag}</p>'
                 f'<h1>{titulo}</h1>'
                 f'<p class="ler-pdf"><a href="../{PDF_NOME}#page={sec["pagina_inicio"] + C.get("deslocamento", 2)}">Ver esta seção no PDF</a></p></header>'
                 f'{conceitos_aqui}<div class="texto">{"".join(partes)}</div>{notas}{viz}</article>')
        texto_puro = html.unescape(re.sub(r"<[^>]+>", " ", " ".join(b["html"] for b in sec["blocos"][:3])))
        texto_puro = re.sub(r"\bp\. \d+\b", " ", texto_puro)
        jsonld = {"@context": "https://schema.org", "@type": "Chapter", "name": rotulo_secao(sec), "inLanguage": "pt-BR",
                  "pageStart": sec["pagina_inicio"], "pageEnd": sec["pagina_fim"], "url": f'{BASE}/tese/{sec["slug"]}/',
                  "isPartOf": {"@type": "Thesis", "@id": BASE + "/#tese", "name": TITULO_TESE},
                  "author": {"@type": "Person", "name": "Victor Luiz Pereira de Andrade"}}
        destino = pasta / sec["slug"]
        destino.mkdir(parents=True, exist_ok=True)
        (destino / "index.html").write_text(
            pagina(f'{rotulo_secao(sec)} · Texto integral · Lex Plataformae', resumir_texto(texto_puro), corpo, prefixo, f'tese/{sec["slug"]}/', jsonld, camada="mista", lei=False,
                   irmas=("Neste capítulo" if sec["n"] else "O texto integral", [(rotulo_secao_html(x), f'../{x["slug"]}/', x is sec) for x in irmas_da_secao(sec)])),
            encoding="utf-8")


def resumir_texto(t):
    return resumo(t)


# Roteiro. Os blocos de enquadramento do 7.1.2, na ordem da tese, todos em texto literal.
ROTEIRO_MAPA = {
    "a": ("7.1.1.1", ["oic", "feixe-de-fruicao-governada"]),
    "b": ("7.1.1.2", ["vulnerabilidade-semiotica"]),
    "c": ("7.1.1.3", []),
    "d": ("7.1.1.4", ["antecipacao-hipercuratorial"]),
    "e": ("7.1.1.5", ["auditabilidade-aberta"]),
    "f": ("7.1.1.6", ["equivalencia-de-valor-funcional"]),
    "g": (None, []),
    "h": ("7.1.1.7", ["teleologia-abusiva", "ilicito-de-arquitetura"]),
    "i": ("7.1.1.8", []),
    "j": ("7.1.1.9", ["funcao-social-da-pi"]),
    "k": ("7.1.1.10", ["recomposicao-funcional"]),
}
# Títulos por situação, para a tela do técnico. Rascunho do Claude de 27/10/2026, a pedido do autor, que critica depois.
# Cada título nasce do "Sempre que" do próprio bloco. Em Ciência aparece também o título da tese, com a letra.
SITUACOES = {
    "a": "Quando o que foi comprado depende do ambiente que a plataforma administra",
    "b": "Quando o consumidor só entende o que a interface deixa entender",
    "c": "Quando a informação existe, mas some no excesso",
    "d": "Quando a vitrine prometeu mais do que foi entregue",
    "e": "Quando a plataforma mudou as regras e não deixou rastro",
    "f": "Quando a atualização tirou o valor do que foi comprado",
    "g": "Quando punir é fácil e contestar é difícil",
    "h": "Quando a perda é rotina do desenho, e não acidente",
    "i": "Como provar quando a prova está com a plataforma",
    "j": "Quando a propriedade intelectual vira escudo",
    "k": "O que pedir, e por que recompor vem antes de indenizar",
}

PARTES_ROTEIRO = [
    ("Quando incide", r"Sempre que"),
    ("Dever de fornecimento", r"O dever (?:de fornecimento )?correspondente"),
    ("Prova mínima", r"A prova mínima exigível"),
    ("Qualificação jurídica", r"A qualificação jurídica"),
    ("Consequência institucional", r'A (?:<span class="pg-marca"[^>]*>[^<]*</span>\s*)?consequência institucional'),
]


def html_do_corpus(h, slug, prefixo):
    """Reaproveita um trecho do corpus noutra página. Marcas e notas viram links para o corpus, sem ids repetidos."""
    h = re.sub(r'<span class="pg-marca" id="p(\d+)"[^>]*>(p\. \d+)</span>',
               lambda m: f'<a class="pg-marca" href="{prefixo}tese/{slug}/#p{m.group(1)}">{m.group(2)}</a>', h)
    h = re.sub(r'<sup class="nota-ref"><a href="#n(\d+)" id="r\d+">(\d+)</a></sup>',
               lambda m: f'<sup class="nota-ref"><a href="{prefixo}tese/{slug}/#n{m.group(1)}">{m.group(2)}</a></sup>', h)
    return h


_NOTA = r'(?:<sup class="nota-ref">(?:(?!</sup>).)*</sup>)'
_MARCA = r'(?:<a class="pg-marca"[^>]*>[^<]*</a>|<span class="pg-marca"[^>]*>[^<]*</span>)'
_ENTRE = r"(?:\s|" + _MARCA + "|" + _NOTA + ")+"












# Termos do Atlas e do Roteiro que a tese nomeia num trecho. A contagem é mecânica, sobre o texto literal.
TERMOS = {
    "oic": r"\bOICs?\b|[Oo]bjetos? [Ii]materia(?:l|is) de [Cc]onsumo",
    "lex-plataformae": r"Lex\s+Plataformae",
    "vulnerabilidade-semiotica": r"[Vv]ulnerabilidades? semióticas?",
    "teleologia-abusiva": r"[Tt]eleologias? abusivas?",
    "ilicito-de-arquitetura": r"[Ii]lícitos? (?:de arquitetura|arquitetura(?:l|is))",
    "antecipacao-hipercuratorial": r"[Aa]ntecipaç(?:ão|ões) hipercuratoria(?:l|is)",
    "auditabilidade-aberta": r"[Aa]uditabilidade aberta",
    "equivalencia-de-valor-funcional": r"[Ee]quivalência (?:de valor )?funcional\b",
    "feixe-de-fruicao-governada": r"[Ff]eixes? de fruição",
    "funcao-social-da-pi": r"[Ff]unção social da propriedade intelectual",
    "recomposicao-funcional": r"[Rr]ecomposição funcional",
    "integridade-pessoal": r"[Ii]ntegridade pessoal",
}


def termos_em(texto):
    contagem = {}
    for cid, padrao in TERMOS.items():
        n = len(re.findall(padrao, texto))
        if n and cid in POR_ID:
            contagem[cid] = n
    return contagem


def texto_de(blocos):
    return _plano(" ".join(b["html"] for b in blocos))


def nomeados_html(contagem, prefixo):
    if not contagem:
        return ""
    ordem = sorted(contagem, key=lambda cid: (cid != EIXO["id"], POR_ID[cid]["nome"].casefold()))
    itens = "".join(f'<li><a href="{prefixo}conceitos/{cid}/">{nome_html(POR_ID[cid])}</a> <span class="vezes">{contagem[cid]}×</span></li>' for cid in ordem)
    return ('<aside class="nomeados ciencia" data-arq="contagem mecânica · conceitos e enunciados que o trecho nomeia">'
            f'<p class="sobrelinha">Conceitos que o trecho nomeia</p><ul>{itens}</ul></aside>')


def blocos_do_roteiro():
    sec = POR_NUMERO.get("7.1.2")
    if not sec:
        return None
    itens, atual, abertura, fecho = [], None, [], None
    for b in sec["blocos"]:
        t = html.unescape(re.sub(r"<[^>]+>", "", b["html"])).strip()
        m = re.match(r"^([a-k])\) (.+?)[;.]\s*$", t)
        if m:
            atual = {"letra": m.group(1), "titulo": m.group(2), "html": ""}
            itens.append(atual)
            continue
        if t.startswith("Esse quadro"):
            fecho = b["html"]
            continue
        if atual is None:
            if b["tipo"] == "p":
                abertura.append(b["html"])
            continue
        if not atual["html"] and ref_bloco(b):
            atual["inicio"] = ref_bloco(b)[2]
        atual["html"] += " " + b["html"]
    inicios = "|".join(f"(?:{r})" for _, r in PARTES_ROTEIRO)
    for it in itens:
        pedacos = [x.strip() for x in re.split(f"(?=(?:{inicios}))", it["html"]) if x.strip()]
        partes, pendente = [], ""
        for pedaco in pedacos:
            sem_marca = re.sub(r'^(<span class="pg-marca"[^>]*>[^<]*</span>\s*)+', "", pedaco)
            if not sem_marca.strip():
                pendente += pedaco + " "
                continue
            pedaco, pendente = pendente + pedaco, ""
            rotulo = next((r for r, padrao in PARTES_ROTEIRO if re.match(padrao, sem_marca)), None)
            if rotulo is None and partes:
                partes[-1][1] += " " + pedaco
            else:
                partes.append([rotulo or "Quando incide", pedaco])
        # A página em que cada parte começa e termina, pelas marcas de página do texto.
        atual_pag = it.get("inicio") or sec["pagina_inicio"]
        for parte in partes:
            marcas = [int(x) for x in re.findall(r'id="p(\d+)"', parte[1])]
            comeca = re.match(r'\s*<span class="pg-marca" id="p(\d+)"', parte[1])
            ini = int(comeca.group(1)) if comeca else atual_pag
            fim = marcas[-1] if marcas else ini
            parte.append(f"p. {ini}" if ini == fim else f"p. {ini}-{fim}")
            atual_pag = fim
        it["partes"] = partes
    return {"secao": sec, "abertura": abertura, "itens": itens, "fecho": fecho}


def quadro_situacoes(r, titulos):
    """D3. As onze situações num quadro, com o que faz cada uma incidir, o dever e a consequência, na voz do site.
    Tabela HTML, para leitor de tela, tradução e celular. Esquemas, lote 2, 15/11/2026."""
    colunas = ["Quando incide", "Dever de fornecimento", "Consequência institucional"]
    linhas = []
    for it in r["itens"]:
        campos = {s_["titulo"]: " ".join(s_["paragrafos"]) for s_ in DOUTRINA.get(f'quadro {it["letra"]}', [])}
        celulas = "".join(f'<td data-rotulo="{esc(c)}">{esc(campos.get(c, ""))}</td>' for c in colunas)
        linhas.append(f'<tr><th scope="row"><a href="{it["letra"]}/"><span class="letra ciencia">{it["letra"]})</span> {esc(titulos[it["letra"]])}</a></th>{celulas}</tr>')
    return ('<figure class="esquema esquema-tabela interno" id="esquema-d3-quadro" aria-labelledby="esquema-d3-quadro-titulo" data-arq="esquema · d3-quadro">'
            '<figcaption class="esq-titulo" id="esquema-d3-quadro-titulo">As onze situações lado a lado</figcaption>'
            '<div class="esq-tabela-rolagem"><table class="esq-tabela"><thead><tr><th scope="col">Situação</th>'
            + "".join(f'<th scope="col">{esc(c)}</th>' for c in colunas) + "</tr></thead><tbody>" + "".join(linhas) + "</tbody></table></div>"
            '<p class="esq-nota">O quadro orienta a leitura e não mecaniza a decisão. Cada situação traz a prova mínima e a qualificação na sua página.</p></figure>')


def gerar_roteiro():
    """Situações. O índice fica em roteiro/, com a abertura, o portão e o fecho, e cada situação tem página própria em
    roteiro/<letra>/. Revisão de leitor aprovada pelo autor em 13/11/2026, porque a página única passava de 100 mil caracteres."""
    r = blocos_do_roteiro()
    if not r:
        return
    slug = r["secao"]["slug"]
    titulos = {it["letra"]: SITUACOES.get(it["letra"], it["titulo"]) for it in r["itens"]}

    def miolo(it, prefixo):
        num, ids = ROTEIRO_MAPA.get(it["letra"], (None, []))
        ligacoes = []
        cap = capitulo_curso(slug=CURSO_SITUACAO[it["letra"]]) if it["letra"] in CURSO_SITUACAO else capitulo_curso(num)
        if cap:
            ligacoes.append(link_curso(cap, prefixo))
        if num and num in POR_NUMERO:
            ligacoes.append(f'<a href="{prefixo}roteiro/parametros/#parametro-{it["letra"]}">O parâmetro</a>')
            ligacoes.append(f'<span class="ciencia"> · <a href="{prefixo}tese/{POR_NUMERO[num]["slug"]}/">Enunciado {num} na tese</a></span>')
        ligacoes += [f'<a href="{prefixo}conceitos/{i}/">{nome_html(POR_ID[i])}</a>' for i in ids if i in POR_ID]
        # O campo do quadro fala na voz do site, e o texto literal fica logo abaixo, só na Ciência. Revisão de voz de 05/11/2026.
        campos_site = {s_["titulo"]: " ".join(s_["paragrafos"]) for s_ in DOUTRINA.get(f'quadro {it["letra"]}', [])}
        # A tese marca a qualificação como possível de b a k. Em a, ela é a qualificação daí resultante. Segunda leitura de 05/11/2026.
        dl = "".join(f'<dt>{esc(rot + " possível" if rot == "Qualificação jurídica" and it["letra"] != "a" else rot)}</dt><dd>{esc(campos_site.get(rot, ""))}</dd>'
                     f'<dd class="quadro-literal ciencia" data-ref="{esc(ref)}" data-alvo="{prefixo}tese/{slug}/#p{re.match(r"p. (\d+)", ref).group(1)}">{html_do_corpus(h, slug, prefixo)}</dd>'
                     for rot, h, ref in it["partes"])
        return (operar_html(it["letra"], prefixo)
                + f'<dl class="partes quadro" data-arq="o quadro do 7.1.2 · cinco partes, na voz do site e em texto literal">{dl}</dl>'
                + (f'<p class="ligacoes">{"".join(l if k == 0 or l.startswith("<span") else " · " + l for k, l in enumerate(ligacoes))}</p>' if ligacoes else ""))

    letras = [it["letra"] for it in r["itens"]]
    for k, it in enumerate(r["itens"]):
        prefixo = "../../"
        letra = it["letra"]
        ant = r["itens"][k - 1] if k > 0 else None
        prox = r["itens"][k + 1] if k + 1 < len(r["itens"]) else None
        vizinhos = ([(f"Antes · {titulos[ant['letra']]}", f"../{ant['letra']}/")] if ant else []) + \
                   ([(f"Depois · {titulos[prox['letra']]}", f"../{prox['letra']}/")] if prox else []) + [("Todas as situações", "../")]
        corpo = (
            '<article class="folha leitura roteiro situacao">'
            '<nav class="trilha" aria-label="Você está em"><a href="../">Situações</a></nav>'
            f'<header class="folha-cabeca"><p class="sobrelinha ciencia">Situação {letra}) · 7.1.2 da tese</p><h1>{esc(titulos[letra])}</h1>'
            f'<p class="titulo-tese ciencia"><span class="letra">{letra})</span> {esc(it["titulo"])}</p></header>'
            + miolo(it, prefixo)
            + saidas_html(vizinhos)
            + "</article>")
        jsonld = {"@context": "https://schema.org", "@type": "WebPage", "name": f"{titulos[letra]} · Lex Plataformae", "inLanguage": "pt-BR",
                  "url": f"{BASE}/roteiro/{letra}/", "isBasedOn": {"@type": "Thesis", "@id": BASE + "/#tese", "name": TITULO_TESE}}
        pasta = SAIDA / "roteiro" / letra
        pasta.mkdir(parents=True, exist_ok=True)
        desc = f"{titulos[letra]} Fatos típicos, prova, fundamento normativo, cuidados e o que pedir."
        desc = desc if len(desc) <= 158 else desc[:157].rsplit(" ", 1)[0] + "…"
        (pasta / "index.html").write_text(pagina(f"{titulos[letra]} · Situações · Lex Plataformae", desc, corpo, prefixo, f"roteiro/{letra}/", jsonld,
                                                 irmas=("As onze situações", [(esc(titulos[x]), f"../{x}/", x == letra) for x in letras])), encoding="utf-8")

    prefixo = "../"
    indice = "".join(f'<li><a href="{it["letra"]}/"><span class="letra ciencia">{it["letra"]})</span> {esc(titulos[it["letra"]])}</a></li>' for it in r["itens"])
    intro = OPERAR.get("intro")
    como_usar = (f'<section class="bloco como-usar"><h2>Como usar</h2>' + "".join(f"<p>{esc(t)}</p>" for t in intro["texto"])
                 + expansao(intro["citacoes"], prefixo, "ciencia") + "</section>") if intro else ""
    corpo = (
        '<article class="folha leitura roteiro">'
        '<header class="folha-cabeca"><p class="sobrelinha ciencia">Situações · 7.1.2 da tese</p><h1>Situações</h1>'
        '<p class="abertura-pagina">Onze situações em que o regime se aplica a um conflito com a plataforma. '
        'Cada uma tem duas partes. O guia explica como analisar o caso, e o quadro reúne quando a situação incide, o que se deve, o que provar e o que pedir.</p>'
        '</header>'
        + nav_roteiro("7.1.2", prefixo)
        + doutrina_html("situacoes abertura", prefixo)
        + f'<nav class="bloco indice-roteiro" aria-label="As situações"><h2>As onze situações</h2><ol>{indice}</ol></nav>'
        + como_usar
        + esquemas.esquema("d1-portao", prefixo, esc, pg, expansao)
        + quadro_situacoes(r, titulos)
        + doutrina_html("situacoes fecho", prefixo)
        + '</article>'
    )
    jsonld = {"@context": "https://schema.org", "@type": "WebPage", "name": "Situações · Lex Plataformae", "inLanguage": "pt-BR",
              "url": BASE + "/roteiro/", "isBasedOn": {"@type": "Thesis", "@id": BASE + "/#tese", "name": TITULO_TESE}}
    pasta = SAIDA / "roteiro"
    pasta.mkdir(exist_ok=True)
    desc = "Onze situações para quem vai advogar, cada uma com fatos típicos, prova, fundamento normativo, cuidados e o que pedir."
    (pasta / "index.html").write_text(pagina("Situações para operar em conflitos com plataformas digitais · Lex Plataformae", desc, corpo, prefixo, "roteiro/", jsonld, irmas=irmas_roteiro("7.1.2", prefixo)), encoding="utf-8")


# As partes do Roteiro, uma página para cada seção do 7.1 que a tese organiza como instrumento de aplicação.
ROTEIRO_PARTES = [("7.1.1", "roteiro/parametros/"), ("7.1.2", "roteiro/"), ("7.1.3", "roteiro/diretrizes/"), ("7.1.4", "roteiro/limites/")]
ORDINAIS = ["primeira", "segunda", "terceira", "quarta", "quinta", "sexta", "sétima", "oitava", "nona", "décima"]


ROTEIRO_ROTULOS = {"7.1.1": "Parâmetros", "7.1.2": "Situações", "7.1.3": "Diretrizes de controle", "7.1.4": "Limites ao poder da plataforma"}


def nav_roteiro(atual, prefixo, lema=""):
    """As quatro partes de Para operar ficam na coluna lateral. Revisão de disposição de 05/11/2026."""
    return lema


def irmas_roteiro(atual, prefixo):
    itens = []
    for num, caminho in ROTEIRO_PARTES:
        sec = POR_NUMERO.get(num)
        if not sec:
            continue
        itens.append((f'<span class="em-modo modo-0 modo-1">{esc(ROTEIRO_ROTULOS[num])}</span>'
                      f'<span class="em-modo modo-2"><span class="num">{esc(num)}</span> {esc(sec["titulo"])}</span>', f"{prefixo}{caminho}", num == atual))
    return ("Para operar", itens)


def diretrizes():
    """Separa o 7.1.3 em abertura, dez diretrizes e fecho, pela palavra que a própria tese usa para cada uma."""
    sec = POR_NUMERO.get("7.1.3")
    if not sec:
        return None
    abertura, itens, fecho = [], [], []
    for b in sec["blocos"]:
        t = _plano(b["html"]).strip().lower()
        m = re.search(r"\b(" + "|".join(ORDINAIS) + r") diretriz\b", t)
        if b["tipo"] == "p" and m and ORDINAIS.index(m.group(1)) == len(itens):
            itens.append([len(itens) + 1, m.group(1), [b]])
        elif t.startswith("essas diretrizes, em conjunto"):
            fecho.append(b)
        elif fecho:
            fecho.append(b)
        elif itens:
            itens[-1][2].append(b)
        else:
            abertura.append(b)
    return {"secao": sec, "abertura": abertura, "itens": itens, "fecho": fecho}






def gerar_parametros():
    """Os dez parâmetros, na voz do site, cada um com o título da situação que prepara. O literal fica no texto integral."""
    s71, s711 = POR_NUMERO.get("7.1"), POR_NUMERO.get("7.1.1")
    if not s71 or not s711:
        return
    prefixo = "../../"
    secoes, indice = [], []
    for letra, (num, _) in ROTEIRO_MAPA.items():
        sec = POR_NUMERO.get(num) if num else None
        if not sec:
            continue
        titulo = SITUACOES.get(letra, sec["titulo"])
        indice.append(f'<li><a href="#parametro-{letra}">{esc(titulo)}</a></li>')
        secoes.append(
            f'<section class="bloco-roteiro" id="parametro-{letra}" aria-labelledby="titulo-parametro-{letra}">'
            f'<h2 id="titulo-parametro-{letra}">{esc(titulo)}</h2>'
            f'<p class="titulo-tese ciencia"><span class="letra">{esc(num)}</span> {esc(sec["titulo"])}</p>'
            + doutrina_html(f"parametro {num}", prefixo)
            + f'<p class="ligacoes">{(link_curso(capitulo_curso(num), prefixo) + " · ") if capitulo_curso(num) else ""}<a href="{prefixo}roteiro/#{letra}">A situação no quadro</a><span class="ciencia"> · <a href="{prefixo}tese/{sec["slug"]}/">Ler no texto integral</a></span></p>'
            f'{nomeados_html(termos_em(texto_de(sec["blocos"])), prefixo)}</section>')
    corpo = (
        '<article class="folha leitura roteiro">'
        f'<header class="folha-cabeca"><p class="sobrelinha ciencia">7.1 e 7.1.1 · p. {s71["pagina_inicio"]} a {POR_NUMERO["7.1.1.10"]["pagina_fim"] if "7.1.1.10" in POR_NUMERO else s711["pagina_fim"]}</p>'
        f'<h1>Parâmetros</h1><p class="abertura-pagina">Os dez parâmetros organizam a leitura de cada caso, um por situação, na ordem em que a análise avança. '
        'Cada um diz o que controla, o que não basta e aonde leva.</p></header>'
        + doutrina_html("parametros abertura", prefixo)
        + f'<nav class="bloco indice-roteiro" aria-label="Os parâmetros"><h2>Os dez parâmetros</h2><ol>{"".join(indice)}</ol></nav>'
        + "".join(secoes)
        + saidas_html([("As situações, para operar", f"{prefixo}roteiro/"), ("As diretrizes de controle", f"{prefixo}roteiro/diretrizes/"),
                       ("Os conceitos", f"{prefixo}conceitos/")]) + "</article>")
    jsonld = {"@context": "https://schema.org", "@type": "WebPage", "name": "Parâmetros · Lex Plataformae", "inLanguage": "pt-BR",
              "url": BASE + "/roteiro/parametros/", "isBasedOn": {"@type": "Thesis", "@id": BASE + "/#tese", "name": TITULO_TESE}}
    destino = SAIDA / "roteiro" / "parametros"
    destino.mkdir(parents=True, exist_ok=True)
    desc = "Os dez parâmetros que preparam cada situação de conflito com plataformas digitais, com o que controlam, o que não basta e aonde levam."
    (destino / "index.html").write_text(pagina("Parâmetros para operar em conflitos com plataformas digitais · Lex Plataformae", desc, corpo, prefixo, "roteiro/parametros/", jsonld, irmas=irmas_roteiro("7.1.1", prefixo)), encoding="utf-8")


def gerar_diretrizes():
    sec = POR_NUMERO.get("7.1.3")
    if not sec:
        return
    prefixo = "../../"
    indice, secoes = [], []
    for n in range(1, 11):
        blocos = DOUTRINA.get(f"diretriz {n}", [])
        if not blocos:
            raise SystemExit(f"Falta a diretriz {n} em conteudo/doutrina.md")
        titulo = blocos[0]["titulo"]
        indice.append(f'<li><a href="#diretriz-{n}">{esc(titulo)}</a></li>')
        secoes.append(f'<div class="bloco-roteiro" id="diretriz-{n}">{doutrina_html(f"diretriz {n}", prefixo)}</div>')
    corpo = (
        '<article class="folha leitura roteiro">'
        '<nav class="trilha" aria-label="Você está em"><a href="../">Situações</a></nav>'
        f'<header class="folha-cabeca"><p class="sobrelinha ciencia">{esc(sec["n"])} · p. {sec["pagina_inicio"]} a {sec["pagina_fim"]}</p>'
        f'<h1><span class="em-modo modo-0 modo-1">{esc(ROTEIRO_ROTULOS["7.1.3"])}</span><span class="em-modo modo-2">{esc(sec["titulo"])}</span></h1>'
        '<p class="abertura-pagina">As dez diretrizes orientam o controle do desenho e da governança da plataforma. '
        'Cada uma diz o que examinar e o que o exame não pode aceitar como resposta.</p>'
        f'<p class="ler-pdf ciencia"><a href="{prefixo}tese/{sec["slug"]}/">Ler no texto integral</a></p></header>'
        + doutrina_html("diretrizes abertura", prefixo)
        + f'<nav class="bloco indice-roteiro" aria-label="As dez diretrizes"><h2>As dez diretrizes</h2><ol>{"".join(indice)}</ol></nav>'
        + "".join(secoes)
        + saidas_html(([(capitulo_curso("7.1.3")["titulo"] + ", no caminho do jurista", f'{prefixo}doutrina/{capitulo_curso("7.1.3")["slug"]}/')] if capitulo_curso("7.1.3") else [])
                      + [("As situações, para operar", f"{prefixo}roteiro/"), ("Os limites ao poder da plataforma", f"{prefixo}roteiro/limites/"),
                       ("A legislação citada", f"{prefixo}legislacao/")]) + "</article>")
    jsonld = {"@context": "https://schema.org", "@type": "WebPage", "name": sec["titulo"], "inLanguage": "pt-BR",
              "url": BASE + "/roteiro/diretrizes/", "isBasedOn": {"@type": "Thesis", "@id": BASE + "/#tese", "name": TITULO_TESE}}
    destino = SAIDA / "roteiro" / "diretrizes"
    destino.mkdir(parents=True, exist_ok=True)
    desc = "As dez diretrizes para o controle de arquitetura e governança em plataformas digitais, com o que examinar em cada uma."
    (destino / "index.html").write_text(pagina('Diretrizes de controle das plataformas digitais · Lex Plataformae', desc, corpo, prefixo, "roteiro/diretrizes/", jsonld, irmas=irmas_roteiro("7.1.3", prefixo)), encoding="utf-8")


def gerar_limites():
    sec = POR_NUMERO.get("7.1.4")
    if not sec:
        return
    prefixo = "../../"
    corpo = ('<article class="folha leitura roteiro">'
             '<nav class="trilha" aria-label="Você está em"><a href="../">Situações</a></nav>'
             f'<header class="folha-cabeca"><p class="sobrelinha">Para operar<span class="ciencia"> · {esc(sec["n"])} · p. {sec["pagina_inicio"]} a {sec["pagina_fim"]}</span></p>'
             f'<h1><span class="em-modo modo-0 modo-1">{esc(ROTEIRO_ROTULOS["7.1.4"])}</span><span class="em-modo modo-2">{esc(sec["titulo"])}</span></h1>'
             '<p class="abertura-pagina">O fornecimento pode alcançar condições práticas de participação e de permanência. O regime limita esse poder sem equiparar a plataforma ao Estado.</p>'
             f'<p class="ler-pdf ciencia"><a href="{prefixo}tese/{sec["slug"]}/">Ler no texto integral</a></p></header>'
             + doutrina_html("limites", prefixo)
             + saidas_html(([(capitulo_curso("7.1.4")["titulo"] + ", no caminho do jurista", f'{prefixo}doutrina/{capitulo_curso("7.1.4")["slug"]}/')] if capitulo_curso("7.1.4") else [])
                           + [("As situações, para operar", f"{prefixo}roteiro/"), ("As diretrizes de controle", f"{prefixo}roteiro/diretrizes/"),
                            ("A legislação citada", f"{prefixo}legislacao/")])
             + "</article>")
    jsonld = {"@context": "https://schema.org", "@type": "WebPage", "name": sec["titulo"], "inLanguage": "pt-BR",
              "url": BASE + "/roteiro/limites/", "isBasedOn": {"@type": "Thesis", "@id": BASE + "/#tese", "name": TITULO_TESE}}
    destino = SAIDA / "roteiro" / "limites"
    destino.mkdir(parents=True, exist_ok=True)
    desc = "Cidadania digital e limites ao poder privado de plataforma, com o que o regime controla e o que não equipara ao Estado."
    (destino / "index.html").write_text(pagina("Cidadania digital e limites ao poder da plataforma · Lex Plataformae", desc, corpo, prefixo, "roteiro/limites/", jsonld, irmas=irmas_roteiro("7.1.4", prefixo)), encoding="utf-8")


# Laboratório. As famílias de plataforma do 7.2, na sequência que a própria tese declara para cada uma.
FAMILIAS = [
    ("7.2.1", "funcionalidade-cognitiva"),
    ("7.2.2", "infraestrutura-e-intermediacao"),
    ("7.2.3", "produtividade-gig-economy"),
    ("7.2.7", "administracao-de-confianca"),
]
CAMPOS_FAMILIA = [
    ("Mecanismo de governança", None),
    ("Vulnerabilidade central, promessas e perdas", r"vulnerabilidade central"),
    ("Evidências, prova e pontos de cegueira", r"padrão probatório|evidência compatível"),
    ("Consequência dogmática possível", r"consequência dogmática possível"),
]
DESDOBRAMENTOS = [("7.2.4", "concorrencia"), ("7.2.5", "tutela-coletiva"), ("7.2.6", "consumidor-equiparado")]
ABERTURA_DESDOBRAMENTO = {
    "concorrencia": "A plataforma que governa a fruição também governa as condições perceptíveis de competição. O regime não substitui o direito concorrencial, mas dá a entrada para controlar essa governança.",
    "tutela-coletiva": "Há lesões cuja unidade está no desenho do fornecimento, e não na soma de episódios. Para elas, a resposta precisa alcançar o regime.",
    "consumidor-equiparado": "A tutela do consumidor pode alcançar quem, sem ser adquirente final clássico, está exposto à governança da plataforma. O critério é a sujeição real, e não o rótulo do contrato.",
}
LABORATORIO_ORIGEM = ["2.3", "5.2.2", "5.2.4", "6.1.2.1", "6.2.4.3.1"]


def locus_html(prefixo):
    """O recorte de aplicação ilustrativa, nas palavras da introdução (p. 36-37)."""
    intro = POR_NUMERO.get("1")
    if not intro:
        return ""
    for b in intro["blocos"]:
        m = re.search(r"No plano de aplicação ilustrativa.*?entre consumidores e fornecedor\.", b["html"], re.S)
        if m:
            return (f'<blockquote class="citacao"><p>{html_do_corpus(m.group(0), intro["slug"], prefixo)}'
                    f'{pg("p. 36-37", prefixo, _plano(m.group(0))[:80])}</p></blockquote>')
    return ""






def gerar_laboratorio():
    if not all(n in POR_NUMERO for n, _ in FAMILIAS):
        return
    pasta = SAIDA / "plataformas"
    pasta.mkdir(exist_ok=True)
    intro = POR_NUMERO.get("7.2")
    fecho = POR_NUMERO.get("7.3")
    sequencia = next((b["html"] for b in intro["blocos"] if "Para manter essa comparabilidade" in b["html"]), "") if intro else ""
    triade = next((b["html"] for b in fecho["blocos"] if "Ao manter distinguíveis" in b["html"]), "") if fecho else ""

    cartoes = []
    for num, slug in FAMILIAS:
        sec = POR_NUMERO[num]
        prefixo = "../../"
        e = EXTERNA.get(slug, {})
        externo = ""
        if e.get("titulo"):
            # Na Informação, cada família responde às perguntas que a página das plataformas promete, com a prova e a resposta
            # possíveis. Revisão de rótulos de 05/11/2026, que achou a página com dois parágrafos e seis saídas.
            def bloco_familia(campo_):
                b = e.get(campo_)
                if not b:
                    return ""
                # Linhas com hífen viram lista, e **trecho** no começo do parágrafo vira o destaque dele. 11/11/2026.
                partes_, lista_ = [], []
                def fecha_lista():
                    if lista_:
                        partes_.append("<ul>" + "".join(f"<li>{x}</li>" for x in lista_) + "</ul>")
                        lista_.clear()
                for t in b["paragrafos"]:
                    h = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", esc(t))
                    if t.startswith("- "):
                        lista_.append(h[2:])
                    else:
                        fecha_lista()
                        partes_.append(f"<p>{h}</p>")
                fecha_lista()
                return (f'<section class="ext familia-passo familia-{campo_}"><h2 class="rotulo-ext">{esc(b.get("pergunta", ""))}</h2>'
                        + "".join(partes_) + expansao(b["citacoes"], prefixo) + "</section>")
            externo = (f'<a class="voltar" href="../">← Todas as plataformas</a>'
                       f'<header class="folha-cabeca ext-cabeca"><h1><span class="em-modo modo-0 modo-2">{esc(ext_texto(slug, "titulo"))}</span>'
                       f'<span class="em-modo modo-1">{esc(titulo_site(sec["titulo"]))}</span></h1></header>'
                       '<div class="pilha em-modo modo-0 modo-2">'
                       f'<section class="ext">{ext_html(slug, "resumo", prefixo)}</section>'
                       + figura(f"familia-{slug}", prefixo) + "".join(bloco_familia(c_) for c_ in e if c_ not in ("titulo", "resumo")) + "</div>")
        outras = [(ext_texto(s2, "titulo"), f"../{s2}/") for _, s2 in FAMILIAS if s2 != slug and ext_texto(s2, "titulo")]
        # Cada família termina nos caminhos Siga que acompanham o seu objeto central. 17/11/2026.
        siga_familia = [(SIGA[x]["historia"] or SIGA[x]["titulo"], f'{prefixo}siga/{x}/') for x in SIGA_DA_FAMILIA.get(slug, []) if x in SIGA]
        fecho_familia = ((saidas_html(siga_familia, "Histórias desta família") if siga_familia else "")
                         + saidas_html([("Seus direitos", f"{prefixo}direitos/"), (TITULO_PROBLEMAS, f"{prefixo}problemas/")] + outras)
                         + f'<section class="ext duvida">{botao_desnudar(True)}</section>')
        corpo = (f'<article class="folha leitura laboratorio">{externo}'
                 f'<div class="pilha doutrina em-modo modo-1 modo-2">{doutrina_html(f"familia {slug}", prefixo)}'
                 f'<p class="ler-pdf ciencia"><a href="{prefixo}tese/{sec["slug"]}/">Ler a seção no texto integral</a></p>'
                 + (f'<section class="bloco no-curso"><h2>Onde estudar a fundo?</h2><p>No <a href="{prefixo}doutrina/">curso para juristas</a>, que reconstrói o regime aplicado aqui.</p></section>' if CURSO else "")
                 + '</div>'
                 + fecho_familia + "</article>")
        jsonld = {"@context": "https://schema.org", "@type": "WebPage", "name": sec["titulo"], "inLanguage": "pt-BR",
                  "url": f"{BASE}/plataformas/{slug}/", "isBasedOn": {"@type": "Thesis", "@id": BASE + "/#tese", "name": TITULO_TESE}}
        destino = pasta / slug
        destino.mkdir(exist_ok=True)
        primeiro_txt = html.unescape(re.sub(r"<[^>]+>", " ", next((b["html"] for b in sec["blocos"] if b["tipo"] == "p"), "")))
        (destino / "index.html").write_text(
            pagina(f'{ext_texto(slug, "titulo") or sec["titulo"]} · Plataformas · Lex Plataformae', ext_texto(slug, "resumo") or resumo(re.sub(r"\bp\. \d+\b", " ", primeiro_txt)), corpo, prefixo, f"plataformas/{slug}/", jsonld, camada="mista", imagem=slug,
                   irmas=("As famílias de plataforma", [(esc(ext_texto(s2, "titulo")), f"../{s2}/", s2 == slug) for _, s2 in FAMILIAS if ext_texto(s2, "titulo")])),
            encoding="utf-8")
        cartoes.append(f'<li><a class="cartao" href="{slug}/"><span class="cartao-frase">{esc(ext_texto(slug, "titulo"))}</span><b>{esc(sec["titulo"])}</b></a></li>')

    # Os desdobramentos da tipologia, cada um em página própria, em texto integral.
    cartoes_desdob = []
    for num, slug in DESDOBRAMENTOS:
        sec = POR_NUMERO.get(num)
        if not sec:
            continue
        prefixo = "../../"
        corpo = ('<article class="folha leitura laboratorio">'
                 '<nav class="trilha" aria-label="Você está em"><a href="../">Plataformas</a></nav>'
                 f'<header class="folha-cabeca"><p class="sobrelinha">Desdobramento<span class="ciencia"> · {esc(sec["n"])} · p. {sec["pagina_inicio"]} a {sec["pagina_fim"]}</span></p>'
                 f'<h1>{titulo_por_modo(sec["titulo"])}</h1><p class="abertura-pagina">{esc(ABERTURA_DESDOBRAMENTO[slug])}</p>'
                 f'<p class="ler-pdf ciencia"><a href="{prefixo}tese/{sec["slug"]}/">Ler no texto integral, com as notas</a></p></header>'
                 + doutrina_html(f"desdobramento {slug}", prefixo)
                 + saidas_html([("As famílias de plataforma", "../"), ("O caminho do jurista", f"{prefixo}doutrina/"), ("As situações, para operar", f"{prefixo}roteiro/")])
                 + "</article>")
        jsonld = {"@context": "https://schema.org", "@type": "WebPage", "name": sec["titulo"], "inLanguage": "pt-BR",
                  "url": f"{BASE}/plataformas/{slug}/", "isBasedOn": {"@type": "Thesis", "@id": BASE + "/#tese", "name": TITULO_TESE}}
        destino = pasta / slug
        destino.mkdir(exist_ok=True)
        primeiro_txt = html.unescape(re.sub(r"<[^>]+>", " ", next((b["html"] for b in sec["blocos"] if b["tipo"] == "p"), "")))
        (destino / "index.html").write_text(
            pagina(f'{sec["titulo"]} · Plataformas · Lex Plataformae', resumo(re.sub(r"\bp\. \d+\b", " ", primeiro_txt)), corpo, prefixo, f"plataformas/{slug}/", jsonld, superficie="../",
                   irmas=("Os desdobramentos", [(titulo_por_modo(POR_NUMERO[n2]["titulo"]), f"../{s2}/", s2 == slug) for n2, s2 in DESDOBRAMENTOS if n2 in POR_NUMERO])),
            encoding="utf-8")
        cartoes_desdob.append(f'<li><a class="cartao" href="{slug}/"><b>{titulo_por_modo(sec["titulo"])}</b><span class="ciencia">{esc(sec["n"])} · p. {sec["pagina_inicio"]} a {sec["pagina_fim"]}</span></a></li>')

    origem = "".join(f'<li><a href="../tese/{POR_NUMERO[n]["slug"]}/">{esc(n)} {esc(POR_NUMERO[n]["titulo"])}</a></li>' for n in LABORATORIO_ORIGEM if n in POR_NUMERO)
    corpo = (
        '<article class="folha leitura laboratorio">'
        f'<header class="folha-cabeca ext-cabeca"><p class="sobrelinha-ext">Plataformas</p><h1><span class="em-modo modo-0 modo-2">{esc(ext_texto("laboratorio", "titulo"))}</span>'
        '<span class="em-modo modo-1">Plataformas</span></h1></header>'
        f'<div class="pilha em-modo modo-0 modo-2"><section class="ext">{ext_html("laboratorio", "abertura", "../")}</section>'
        + figura("laboratorio", "../") + "</div>"
        + f'<div class="pilha doutrina em-modo modo-1 modo-2">{doutrina_html("laboratorio abertura", "../")}</div>'
        + f'<section class="bloco"><h2>Quatro famílias de plataforma</h2><ul class="grade-conceitos">{"".join(cartoes)}</ul></section>'
        + (f'<section class="bloco interno"><h2>Desdobramentos</h2><ul class="grade-conceitos">{"".join(cartoes_desdob)}</ul></section>' if cartoes_desdob else "")
        + f'<div class="pilha doutrina em-modo modo-1 modo-2">{doutrina_html("laboratorio fecho", "../")}</div>'
        f'<section class="ext limite em-modo modo-0 modo-2"><p class="rotulo-ext">{esc(EXTERNA.get("laboratorio", {}).get("limite", {}).get("pergunta") or "Até onde vai")}</p>{ext_html("laboratorio", "limite", "../")}</section>'
        f'<section class="ext duvida">{botao_desnudar(True)}</section>'
        + (f'<section class="bloco ciencia" id="origem"><h2>O laboratório de origem</h2><p>A tipologia foi densificada num laboratório de origem, com recorte de aplicação ilustrativa. As seções abaixo o desenvolvem no texto integral.</p>{locus_html("../")}<ul class="lista-simples">{origem}</ul></section>' if origem else "")
        + "</article>")
    desc = "As famílias de plataforma em que a tese testa o regime do OIC, cada uma em quatro passos. Mecanismo, vulnerabilidade central, evidência e consequência dogmática possível."
    jsonld = {"@context": "https://schema.org", "@type": "WebPage", "name": "Laboratório · Lex Plataformae", "inLanguage": "pt-BR",
              "url": BASE + "/plataformas/", "isBasedOn": {"@type": "Thesis", "@id": BASE + "/#tese", "name": TITULO_TESE}}
    desc = ext_texto("laboratorio", "abertura") or desc
    (pasta / "index.html").write_text(pagina(f'{ext_texto("laboratorio", "titulo") or "Laboratório"} · Plataformas · Lex Plataformae', desc, corpo, "../", "plataformas/", jsonld, camada="mista", imagem="laboratorio"), encoding="utf-8")


def paragrafos(sec):
    """Blocos de texto da seção, cada um com a página em que começa e a página em que termina."""
    pagina_atual = sec["pagina_inicio"]
    saida = []
    for b in sec["blocos"]:
        marcas = [int(x) for x in re.findall(r'id="p(\d+)"', b["html"])]
        if b["tipo"] == "marca":
            pagina_atual = marcas[-1] if marcas else pagina_atual
            continue
        m = re.match(r'\s*<span class="pg-marca" id="p(\d+)"', b["html"])
        inicio = int(m.group(1)) if m else pagina_atual
        fim = marcas[-1] if marcas else inicio
        saida.append({"bloco": b, "inicio": inicio, "fim": fim,
                      "ref": f"p. {inicio}" if inicio == fim else f"p. {inicio}-{fim}"})
        pagina_atual = fim
    return saida


_REF_BLOCO = {}


def ref_bloco(b):
    """A página e o endereço de um bloco do corpus, pela marca de página que o precede."""
    if not _REF_BLOCO:
        for sec in SECOES:
            for par in paragrafos(sec):
                _REF_BLOCO[id(par["bloco"])] = (par["ref"], sec["slug"], par["inicio"])
    return _REF_BLOCO.get(id(b))


def attrs_ref(b, prefixo, ref=None):
    """Atributos que levam a página e o endereço ao balão de referência. A página só aparece em Ciência ou ao passar o mouse."""
    r = ref_bloco(b)
    if not r:
        return ""
    texto, slug, inicio = r
    if ref:
        texto = ref
        inicio = int(re.match(r"p\. (\d+)", ref).group(1))
    return f' data-ref="{esc(texto)}" data-alvo="{prefixo}tese/{slug}/#p{inicio}"'


def citado(par, sec, prefixo, html_trecho=None, classe="citacao"):
    """Um parágrafo da tese em citação, com a âncora da página que leva ao trecho exato."""
    h = html_trecho if html_trecho is not None else par["bloco"]["html"]
    # Na Ciência, o trecho vem precedido de uma frase do site que diz o que ele faz ali. Revisão de voz de 05/11/2026.
    inicio = _plano(h).strip()
    mediacao = next((s["paragrafos"][0] for s in DOUTRINA.get("ciencia", []) if inicio.startswith(s["titulo"])), "")
    frase = f'<p class="mediacao">{esc(mediacao)}</p>' if mediacao else ""
    return frase + f'<blockquote class="{classe}"><p>{html_do_corpus(h, sec["slug"], prefixo)} {pg(par["ref"], prefixo, _plano(h)[:90])}</p></blockquote>'


def ref_do_pedaco(h, inicio):
    marcas = [int(x) for x in re.findall(r'id="p(\d+)"', h)]
    m = re.match(r'\s*<span class="pg-marca" id="p(\d+)"', h)
    comeco = int(m.group(1)) if m else inicio
    fim = marcas[-1] if marcas else comeco
    return f"p. {comeco}" if comeco == fim else f"p. {comeco}-{fim}"


def paragrafo_por_inicio(sec, inicio):
    return next((p for p in paragrafos(sec) if _plano(p["bloco"]["html"]).strip().startswith(inicio)), None)


# Método. O capítulo 2, que a tese apresenta como os elementos que tornam a investigação auditável (p. 47).
METODO = ["2.1", "2.2", "2.3", "2.4", "2.4.1", "2.4.2", "2.4.3", "2.5", "2.6", "2.7"]
METODO_LIGACOES = {"2.3": ("O laboratório de origem", "plataformas/#origem"), "2.6": ("As epígrafes", "epigrafes/")}



def gerar_linguagem_geometrica():
    """Como ler a linguagem geométrica. Página da Ciência, da entrega do GPT de 16/11/2026, por ordem do autor de 17/11/2026.
    Acréscimo posterior à tese, datado. As convenções e as legendas são as da entrega."""
    prefixo = "../"
    p = solidos.lpi_peca
    quatro = [("pi-cubo-expressao", "Cubo", "Expressão"), ("pi-esfera-solucao", "Esfera", "Solução técnica"),
              ("pi-cilindro-ornamento", "Cilindro", "Ornamento"), ("pi-piramide-distintividade", "Pirâmide", "Distintividade")]
    linhas = [("Contorno duplo", "Alcance da exclusividade examinada naquele exemplo."),
              ("Limite tracejado", "Controle contratual ou técnico da plataforma."),
              ("Faixa larga sem ponta", "Uso ou resultado funcional. Uma lacuna indica interrupção."),
              ("Seta fina com ponta", "Relação de identificação de origem."),
              ("Fundo da página", "Espaço neutro. Não significa automaticamente domínio público.")]
    corpo = (
        '<article class="folha leitura linguagem-geometrica">'
        '<header class="folha-cabeca"><p class="sobrelinha">Acréscimo posterior à tese · 15/11/2026, refeito em 16/11/2026</p>'
        '<h1>Como ler a linguagem geométrica</h1>'
        '<p class="abertura-pagina">As formas desta página são convenções de explicação, e não uma classificação geométrica proposta pela tese. '
        'Comece por uma distinção. A dimensão de um objeto, o alcance de uma exclusividade e o controle exercido pela plataforma são coisas diferentes.</p></header>'
        '<section class="bloco"><h2>As quatro formas</h2>'
        '<div class="lpi-grade lpi-4">' + "".join(
            f'<figure class="lpi-peca">{p(i, prefixo)[len("<figure class=\"lpi-peca\">"):-len("</figure>")].split("<figcaption")[0]}'
            f'<figcaption class="lpi-leg"><strong>{f}</strong> {d}</figcaption></figure>' for i, f, d in quatro) + '</div>'
        '<p>Reconhecer uma forma não permite concluir que exista proteção jurídica. A incidência de um direito depende do caso e de seus requisitos.</p></section>'
        '<section class="bloco"><h2>Linhas que dizem coisas diferentes</h2><dl class="lpi-linhas">'
        + "".join(f'<dt>{a}</dt><dd>{b}</dd>' for a, b in linhas) + '</dl></section>'
        '<section class="bloco"><h2>Um exemplo de leitura</h2>'
        '<p>O cubo mantém seu contorno duplo. O limite tracejado da plataforma cruza a faixa do uso, que aparece interrompida. A imagem distingue a proteção do objeto do controle sobre seu uso.</p>'
        + solidos.lpi_grupo(["pi-uso-continuo", "pi-uso-interrompido"], prefixo, False) + '</section>'
        '<section class="bloco"><h2>A armadura em sequência</h2>'
        + solidos.lpi_grupo(["pi-skin-objeto", "pi-skin-dimensoes", "pi-skin-controle"], prefixo, False) + '</section>'
        '<section class="bloco"><h2>Relações</h2>'
        + "".join(solidos.lpi_grupo([i], prefixo, False) for i in ("pi-quatro-solidos", "pi-esfera-tecnica", "pi-latifundio", "pi-escassez"))
        + '<p class="ler-pdf"><a href="' + prefixo + 'doutrina/propriedade-intelectual/">As peças no capítulo Propriedade intelectual</a></p></section>'
        '</article>')
    desc = "Como ler as formas, linhas e faixas da linguagem geométrica da propriedade intelectual. Acréscimo posterior à tese, de novembro de 2026."
    pasta = SAIDA / "linguagem-geometrica"
    pasta.mkdir(exist_ok=True)
    (pasta / "index.html").write_text(pagina("Como ler a linguagem geométrica · Lex Plataformae", desc, corpo, prefixo, "linguagem-geometrica/", None,
                                             camada="ciencia", superficie=prefixo), encoding="utf-8")


def gerar_metodo():
    cap = POR_NUMERO.get("2")
    if not cap or not all(n in POR_NUMERO for n in METODO):
        return
    prefixo = "../"
    auditavel = paragrafo_por_inicio(cap, "Aqui são reunidos")
    objeto = paragrafo_por_inicio(cap, "Para manter controlável")
    camadas_info = paragrafo_por_inicio(POR_NUMERO["2.4"], "Para preservar proporcionalidade")
    itens = []
    for n in METODO:
        sec = POR_NUMERO[n]
        primeiro = next(iter(paragrafos(sec)), None)
        # Cada link é uma faixa própria, com as páginas dentro da faixa da seção. Com os dois links e as páginas soltas no mesmo
        # parágrafo, as faixas passavam por cima do item seguinte. Revisão de legibilidade de 02/12/2026.
        ligacao = ""
        if n in METODO_LIGACOES:
            rotulo, caminho = METODO_LIGACOES[n]
            ligacao = f'<p class="ler-pdf"><a href="{prefixo}{caminho}">{esc(rotulo)} no site</a></p>'
        nivel = n.count(".")
        itens.append(
            f'<li class="parte-metodo nivel-{nivel}" id="m{n.replace(".", "-")}">'
            f'<h3><span class="num">{esc(n)}</span> {esc(sec["titulo"])}</h3>'
            + (citado(primeiro, sec, prefixo) if primeiro else "")
            + f'<p class="ler-pdf"><a href="{prefixo}tese/{sec["slug"]}/">Ler a seção <span class="faixa-pag">p. {sec["pagina_inicio"]} a {sec["pagina_fim"]}</span></a></p>{ligacao}</li>')
    corpo = (
        '<article class="folha leitura metodo">'
        f'<header class="folha-cabeca"><p class="sobrelinha">Capítulo 2 da tese · p. {cap["pagina_inicio"]} a {POR_NUMERO["2.7"]["pagina_fim"]}</p><h1>Método</h1>'
        '<p class="abertura-pagina">Como a tese foi feita, para que cada passo possa ser refeito por quem lê. '
        'A página traz a distinção entre objeto e instrumentos e cada parte do protocolo de observação, cada uma com o parágrafo que abre a sua seção.</p>'
        + (citado(auditavel, cap, prefixo, classe="citacao") if auditavel else "")
        + f'<p class="ler-pdf"><a href="{prefixo}tese/{cap["slug"]}/">Ler a abertura do capítulo na tese</a></p></header>'
        + (f'<section class="bloco"><h2>Objeto e instrumentos</h2>{citado(objeto, cap, prefixo)}'
           f'<p class="nota-camada">Os autores que a tese mobiliza como instrumentos estão organizados em <a href="{prefixo}fundamentos/">Fundamentos</a>.</p></section>' if objeto else "")
        + '<section class="bloco"><h2>O protocolo</h2><p class="nota-camada">Cada parte do capítulo 2 aparece com o primeiro parágrafo da seção, na ordem da tese.</p>'
        + f'<ol class="lista-metodo">{"".join(itens)}</ol></section>'
        + (f'<section class="bloco"><h2>As três camadas de informação</h2>{citado(camadas_info, POR_NUMERO["2.4"], prefixo)}</section>' if camadas_info else "")
        + "</article>")
    desc = "O desenho metodológico e o protocolo de observação da tese, capítulo 2, em texto literal. Estratégia, recorte, fontes, procedimentos de leitura e limites."
    jsonld = {"@context": "https://schema.org", "@type": "WebPage", "name": "Método · Lex Plataformae", "inLanguage": "pt-BR",
              "url": BASE + "/metodo/", "isBasedOn": {"@type": "Thesis", "@id": BASE + "/#tese", "name": TITULO_TESE}}
    pasta = SAIDA / "metodo"
    pasta.mkdir(exist_ok=True)
    (pasta / "index.html").write_text(pagina("Método da pesquisa · Lex Plataformae", desc, corpo, prefixo, "metodo/", jsonld, camada="ciencia", superficie=prefixo), encoding="utf-8")


# Fundamentos. Os capítulos 3 e 4, organizados pelos conjuntos de autores e pelas funções que a abertura de cada capítulo declara.
# A contagem de citações é mecânica, pelo sobrenome no texto e nas notas de cada seção.
AUTORES = [
    ("Jacques Ellul", r"\bEllul\b", "ELLUL"), ("Neil Postman", r"\bPostman\b", "POSTMAN"),
    ("Willem H. Vanderburg", r"\bVanderburg\b", "VANDERBURG"), ("Andrew Feenberg", r"\bFeenberg\b", "FEENBERG"),
    ("Yanis Varoufakis", r"\bVaroufakis\b", "VAROUFAKIS"), ("Ladislau Dowbor", r"\bDowbor\b", "DOWBOR"),
    ("Karl Marx", r"\bMarx\b", "MARX"), ("Mary Douglas", r"\bDouglas\b", "DOUGLAS"),
    ("Baron Isherwood", r"\bIsherwood\b", "ISHERWOOD"), ("Arjun Appadurai", r"\bAppadurai\b", "APPADURAI"),
    ("Igor Kopytoff", r"\bKopytoff\b", "KOPYTOFF"), ("Grant McCraken", r"\bMcCrac?ken\b", "MCCRACKEN"),
    ("Umberto Eco", r"\bEco\b", "ECO"), ("Guy Debord", r"\bDebord\b", "DEBORD"),
    ("Jean Baudrillard", r"\bBaudrillard\b", "BAUDRILLARD"), ("Julie E. Cohen", r"\bCohen\b", "COHEN"),
    ("Luis Alberto Warat", r"\bWarat\b", "WARAT"), ("Maurizio Gnerre", r"\bGnerre\b", "GNERRE"),
    ("Samuel D. Warren II", r"\bWarren\b", "WARREN"), ("Louis D. Brandeis", r"\bBrandeis\b", "BRANDEIS"),
    ("Byung-Chul Han", r"\bHan\b", "HAN"), ("Eros Roberto Grau", r"\bGrau\b", "GRAU"),
]
# Onde começa cada conjunto ou eixo na abertura do capítulo. No capítulo 3 a tese os chama de conjuntos.
EIXOS = {
    "3": {"abertura": ["O consumo digital", "Essa ambiência"], "lema": "Para descrever esse pano de fundo",
          "eixos": [("Da técnica ao ambiente de vida", "O primeiro reconstrói"), ("A economia política das plataformas", "O segundo conjunto"),
                    ("Da economia política à semiótica do consumo", "O terceiro conjunto")],
          "fecho": ["Desse percurso resulta"]},
    "4": {"abertura": ["A ordem econômica tecno-midiática"], "lema": None,
          "eixos": [(None, "Para tornar esse regime cognoscível"), (None, "Esse plano semiótico"), (None, "A assimetria que interessa"), (None, "O problema jurídico se adensa")],
          "fecho": ["Nesse contexto, a assimetria", "O objetivo, aqui"]},
}


def contar(padrao, slug):
    """Ocorrências do padrão no texto e nas notas da seção."""
    return len(re.findall(padrao, TEXTO_SECAO[slug])) + sum(len(re.findall(padrao, t)) for _, _, t in NOTAS_SECAO[slug])


def citacoes_do_autor(padrao):
    """Seções em que o sobrenome aparece, no texto ou nas notas, na ordem da tese."""
    return [(sec, n) for sec in SECOES if sec["slug"] != "referencias" for n in [contar(padrao, sec["slug"])] if n]


def referencias_do_autor(chave):
    ref = next((s for s in SECOES if s["slug"] == "referencias"), None)
    if not ref:
        return []
    padrao = re.compile(rf"^{re.escape(chave)},|; {re.escape(chave)},")
    return [b["html"] for b in ref["blocos"] if b["tipo"] == "p" and padrao.search(_plano(b["html"]).strip())]


def autores_no_trecho(texto, lista=None):
    lista = AUTORES if lista is None else lista
    # Sem acento na comparação, porque o texto integral grafa Tércio e a lista de referências, Tercio.
    plano = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    sem = lambda x: unicodedata.normalize("NFKD", x).encode("ascii", "ignore").decode()
    achados = [(plano.find(sem(nome)), nome, padrao, chave) for nome, padrao, chave in lista if sem(nome) in plano]
    return [(nome, padrao, chave) for _, nome, padrao, chave in sorted(achados)]


# A abertura do capítulo 3 grafa McCraken. A busca usa a grafia da tese, e o site mostra a da lista de referências (correção de 08/12/2026).
NOME_EXIBIDO = {"Grant McCraken": "Grant McCracken"}


def html_autor(nome, padrao, chave, prefixo):
    """Um autor nomeado na abertura de capítulo, com as seções que o citam e as obras na lista de referências."""
    nome = NOME_EXIBIDO.get(nome, nome)
    onde = citacoes_do_autor(padrao)
    lista_onde = ", ".join(f'<a href="{prefixo}tese/{s["slug"]}/">{esc(s["n"] or s["titulo"].capitalize())}</a> <span class="vezes">{n}×</span>' for s, n in onde)
    refs = "".join(f"<li>{h_ref}</li>" for h_ref in referencias_do_autor(chave))
    return (f'<div class="autor"><dt>{esc(nome)}</dt><dd><p class="onde"><span class="sobrelinha">Onde aparece no texto integral</span> {lista_onde}</p>'
            + (f'<ul class="refs" aria-label="Obras de {esc(nome)} na lista de referências">{refs}</ul>' if refs else "") + "</dd></div>")


def fichas_html(conc, prefixo):
    saida = ""
    for tipo, rotulo in (("conceito", "Nos conceitos"), ("roteiro", "Nos parâmetros"), ("bens", "Bens protegidos")):
        deste = [c for c in conc if c["tipo"] == tipo]
        if deste:
            saida += (f'<span class="cita"><span class="sobrelinha">{rotulo}</span> '
                      + ", ".join(f'<a href="{prefixo}conceitos/{c["id"]}/">{nome_html(c)}</a>' for c in em_ordem(deste)) + "</span>")
    return saida


def lista_secoes(num, prefixo, por_secao, autores, nota, extra=None):
    """As seções de um capítulo, com os autores da abertura que cada uma cita e as fichas que apontam para ela."""
    itens = []
    for sec in SECOES:
        if not (sec["n"] or "").startswith(num + "."):
            continue
        cont = sorted(((contar(padrao, sec["slug"]), nome) for nome, padrao, _ in autores), key=lambda x: -x[0])
        cont = [(n, nome) for n, nome in cont if n >= 2]
        cita = (f'<span class="cita"><span class="sobrelinha">Cita</span> ' + ", ".join(f'{esc(nome)} <span class="vezes">{n}×</span>' for n, nome in cont[:4]) + "</span>") if cont else ""
        mais = extra(sec) if extra else ""
        itens.append(f'<li class="nivel-{sec["n"].count(".")}"><a href="{prefixo}tese/{sec["slug"]}/"><span class="num">{esc(sec["n"])}</span> <span class="tit">{esc(sec["titulo"])}</span></a>'
                     f'<span class="pag">p. {sec["pagina_inicio"]} a {sec["pagina_fim"]}</span>{cita}{fichas_html(por_secao.get(sec["slug"], []), prefixo)}{mais}</li>')
    return (f'<nav class="secoes-cap" aria-label="Seções do capítulo {num}"><h3>As seções do capítulo</h3>'
            f'<p class="nota-camada">{nota}</p><ol>{"".join(itens)}</ol></nav>')


def gerar_fundamentos():
    if not all(n in POR_NUMERO for n in EIXOS):
        return
    prefixo = "../"
    por_secao = conceitos_por_secao()
    nao_exegese = paragrafo_por_inicio(POR_NUMERO["2"], "Nessa chave, a opção por uma abordagem não exegética")
    blocos_cap, mencionados = [], []
    for num, conf in EIXOS.items():
        cap = POR_NUMERO[num]
        pars = paragrafos(cap)
        abertura = "".join(citado(p, cap, prefixo) for inicio in conf["abertura"] for p in pars if _plano(p["bloco"]["html"]).strip().startswith(inicio))
        lema = ""
        cartoes = []
        for i, (rotulo, inicio) in enumerate(conf["eixos"]):
            par = next((p for p in pars if inicio in _plano(p["bloco"]["html"])), None)
            if not par:
                continue
            h = par["bloco"]["html"]
            if conf["lema"] and _plano(h).strip().startswith(conf["lema"]):
                corte = h.find(inicio)
                antes = h[:corte].strip()
                lema = citado({**par, "ref": ref_do_pedaco(antes, par["inicio"])}, cap, prefixo, antes)
                h = h[corte:]
                par = {**par, "ref": ref_do_pedaco(h, par["inicio"])}
            autores = autores_no_trecho(_plano(h))
            mencionados += [nome for nome, _, _ in autores]
            linhas = [html_autor(nome, padrao, chave, prefixo) for nome, padrao, chave in autores]
            titulo = rotulo or " · ".join(nome for nome, _, _ in autores)
            cartoes.append(f'<article class="eixo" id="eixo-{num}-{i + 1}" data-arq="abertura do capítulo {num} · texto literal e contagem mecânica">'
                           f'<h3>{esc(titulo)}</h3>{citado(par, cap, prefixo, h)}<dl class="autores">{"".join(linhas)}</dl></article>')
        fecho = "".join(citado(p, cap, prefixo) for inicio in conf["fecho"] for p in pars if _plano(p["bloco"]["html"]).strip().startswith(inicio))
        blocos_cap.append(
            f'<section class="bloco capitulo-fund" id="cap-{num}" aria-labelledby="titulo-cap-{num}">'
            f'<p class="sobrelinha">Capítulo {num} · p. {cap["pagina_inicio"]} a {cap["pagina_fim"]}</p>'
            f'<h2 id="titulo-cap-{num}"><a href="{prefixo}tese/{cap["slug"]}/">{esc(cap["titulo"])}</a></h2>'
            f'<div class="abertura-cap">{abertura}{lema}</div>'
            f'<div class="eixos">{"".join(cartoes)}</div>'
            f'<div class="fecho-cap">{fecho}</div>'
            + lista_secoes(num, prefixo, por_secao, AUTORES, "Autores da abertura citados ao menos duas vezes na seção, pela contagem do sobrenome, e fichas do site que apontam a seção como lugar do conceito.")
            + "</section>")
    indice = "".join(f'<li><a href="#cap-{n}">Capítulo {n} · {esc(POR_NUMERO[n]["titulo"])}</a></li>' for n in EIXOS)
    corpo = (
        '<article class="folha leitura fundamentos">'
        '<header class="folha-cabeca"><p class="sobrelinha">Capítulos 3 e 4 da tese</p><h1>Fundamentos</h1>'
        + f'<p class="abertura-pagina">Cada capítulo abre declarando os autores que mobiliza e a função de cada um. A página segue essa declaração, em texto literal. A distinção entre objeto e instrumentos está no <a href="{prefixo}metodo/">Método</a>.</p>'
        + (citado(nao_exegese, POR_NUMERO["2"], prefixo, classe="citacao") if nao_exegese else "")
        + f'<nav class="indice-roteiro" aria-label="Capítulos"><ol>{indice}</ol></nav></header>'
        + "".join(blocos_cap) + "</article>")
    desc = "Os capítulos 3 e 4 da tese, organizados pelos autores e funções que a abertura de cada capítulo declara, com as seções em que cada autor é citado e as obras da lista de referências."
    jsonld = {"@context": "https://schema.org", "@type": "WebPage", "name": "Fundamentos · Lex Plataformae", "inLanguage": "pt-BR",
              "url": BASE + "/fundamentos/", "isBasedOn": {"@type": "Thesis", "@id": BASE + "/#tese", "name": TITULO_TESE},
              "mentions": [{"@type": "Person", "name": NOME_EXIBIDO.get(nome, nome)} for nome in dict.fromkeys(mencionados)]}
    pasta = SAIDA / "fundamentos"
    pasta.mkdir(exist_ok=True)
    (pasta / "index.html").write_text(pagina("Fundamentos teóricos · Lex Plataformae", desc, corpo, prefixo, "fundamentos/", jsonld, camada="ciencia", superficie=prefixo), encoding="utf-8")


# Dispositivos. Artigos que a tese cita com o nome da lei na mesma frase. Remissões sem o nome da lei ficam de fora.
_DIPLOMA = (r"(?P<dip>CDC|Código de Defesa do Consumidor|Constituição(?: Federal| da República(?: Federativa do Brasil)?)?(?: de 1988)?"
            r"|Código Civil(?: de 2002)?|Código de Processo Civil|CPC|Lei n[ºo°]\.? ?[\d.]+/\d{4}|Decreto n[ºo°]\.? ?[\d.]+/\d{4})")
_NUM = r"\d+(?:-[A-Z])?\.?[ºo°]?"
_DET = (r"(?:\s*,?\s*(?:§\s*\d+\.?[ºo°]?|parágrafo único|caput|incisos?\s+[IVXLC]+(?:\s*(?:,|e|a)\s*[IVXLC]+)*"
        r"|[IVXLC]+\b(?:\s*(?:,|e|a)\s*[IVXLC]+\b)*|alínea\s+[a-z]))*")
PADRAO_DISPOSITIVO = re.compile(rf"\b(?:arts?\.|artigos?)\s*(?P<nums>{_NUM}(?:\s*(?:,|e|a)\s*{_NUM})*)(?P<det>{_DET})\s*,?\s*(?:d[oa]s?\s+|n[oa]s?\s+)?{_DIPLOMA}")
DIPLOMAS = [(r"CDC|Código de Defesa", "CDC", "Código de Defesa do Consumidor"), (r"Constituição", "Constituição", "Constituição Federal"),
            (r"Código Civil", "Código Civil", "Código Civil"), (r"CPC|Código de Processo", "CPC", "Código de Processo Civil")]


def _diploma(d):
    for padrao, curto, longo in DIPLOMAS:
        if re.match(padrao, d):
            return curto, longo
    d = re.sub(r"n[ºo°]\.? ?", "nº ", d)
    return d, d


_DISPOSITIVOS = {}


def dispositivos():
    """Para cada seção, os dispositivos citados. E o índice por lei e por artigo, com as seções."""
    if _DISPOSITIVOS:
        return _DISPOSITIVOS
    por_secao, indice = {}, {}
    for sec in SECOES:
        if sec["slug"] == "referencias":
            continue
        texto = TEXTO_SECAO[sec["slug"]] + " " + " ".join(t for _, _, t in NOTAS_SECAO[sec["slug"]])
        for m in PADRAO_DISPOSITIVO.finditer(texto):
            curto, longo = _diploma(m.group("dip"))
            det = re.sub(r"\s+", " ", re.sub(r"§\s*", "§ ", m.group("det"))).strip(" ,")
            nums = m.group("nums")
            if re.search(r"\sa\s", nums):
                itens = [(f"arts. {nums}", int(re.match(r"\d+", nums).group()), "")]
            else:
                lista = [x for x in re.split(r"\s*(?:,|\se\s)\s*", nums) if x]
                itens = [(f"art. {x}" + (f", {det}" if det and len(lista) == 1 else ""), int(re.match(r"\d+", x).group()), det if len(lista) == 1 else "") for x in lista]
            for rotulo, numero, d in itens:
                por_secao.setdefault(sec["slug"], {}).setdefault((curto, rotulo), 0)
                por_secao[sec["slug"]][(curto, rotulo)] += 1
                artigos = indice.setdefault(longo, {})
                artigos.setdefault((numero, d, rotulo), {}).setdefault(sec["slug"], 0)
                artigos[(numero, d, rotulo)][sec["slug"]] += 1
    _DISPOSITIVOS.update({"secao": por_secao, "indice": indice})
    return _DISPOSITIVOS


def dispositivos_da_secao_html(sec):
    d = dispositivos()["secao"].get(sec["slug"])
    if not d:
        return ""
    return ('<span class="cita"><span class="sobrelinha">Dispositivos</span> '
            + ", ".join(f'{esc(curto)}, {esc(rotulo)}' + (f' <span class="vezes">{n}×</span>' if n > 1 else "") for (curto, rotulo), n in d.items()) + "</span>")


# A lei na tela do técnico. Decisão do autor de 27/10/2026. Os artigos aparecem com o texto integral em rodapé,
# para que o técnico não precise abrir a lei. O texto vem das transcrições que a própria tese faz em nota,
# levantadas em estrutura/inventario-dispositivos-transcritos.json, e, para o que a tese cita sem transcrever,
# do site do Planalto, em estrutura/dispositivos-planalto.json, com data e marca de acréscimo posterior.
LEIS_ABNT = {
    "Brasil, [2022]": ("CDC", "Código de Defesa do Consumidor", "Lei nº 8.078, de 11 de setembro de 1990"),
    "Brasil, [2025]a": ("Constituição", "Constituição Federal", "Constituição da República Federativa do Brasil de 1988"),
    "Brasil, [2024]a": ("Código Civil", "Código Civil", "Lei nº 10.406, de 10 de janeiro de 2002"),
    "Brasil, [2025]b": ("CPC", "Código de Processo Civil", "Lei nº 13.105, de 16 de março de 2015"),
    "Brasil, [2026]a": ("Lei nº 13.709/2018", "Lei Geral de Proteção de Dados", "Lei nº 13.709, de 14 de agosto de 2018"),
    "Brasil, [2024]b": ("Lei nº 14.852/2024", "Marco legal da indústria de jogos eletrônicos", "Lei nº 14.852, de 3 de maio de 2024"),
    "Brasil, [2025]c": ("Lei nº 15.211/2025", "Estatuto Digital da Criança e do Adolescente", "Lei nº 15.211, de 17 de setembro de 2025"),
    "Brasil, [2025]d": ("Decreto nº 12.622/2025", "Decreto da autoridade de proteção de crianças e adolescentes em ambientes digitais", "Decreto nº 12.622, de 17 de setembro de 2025"),
    "Brasil, [2024]c": ("Lei nº 9.279/1996", "Lei de Propriedade Industrial", "Lei nº 9.279, de 14 de maio de 1996"),
    "Brasil, [2021]": ("Lei nº 9.610/1998", "Lei de Direitos Autorais", "Lei nº 9.610, de 19 de fevereiro de 1998"),
    "Brasil, [1998]": ("Lei nº 9.609/1998", "Lei do Software", "Lei nº 9.609, de 19 de fevereiro de 1998"),
}
ORDEM_LEIS = ["CDC", "Constituição", "Código Civil", "CPC", "Lei nº 13.709/2018", "Lei nº 14.852/2024", "Lei nº 15.211/2025",
              "Decreto nº 12.622/2025", "Lei nº 9.279/1996", "Lei nº 9.610/1998", "Lei nº 9.609/1998"]
NOME_LEI = {curto: (nome, oficial) for curto, nome, oficial in LEIS_ABNT.values()}
# Leis que só os acréscimos usam, logo depois do Código de Processo Civil na Legislação. O aviso de 29/11/2026 traz a Lei da Ação
# Civil Pública e o decreto que organiza o Sistema Nacional de Defesa do Consumidor, copiados do Planalto pelo navegador.
for _curto, _nome, _oficial in (("Decreto nº 2.181/1997", "Decreto do Sistema Nacional de Defesa do Consumidor", "Decreto nº 2.181, de 20 de março de 1997"),
                                ("Lei nº 7.347/1985", "Lei da Ação Civil Pública", "Lei nº 7.347, de 24 de julho de 1985")):
    if any(k[0] == _curto for k in LEIS_EXTRAS) and _curto not in ORDEM_LEIS:
        NOME_LEI[_curto] = (_nome, _oficial)
        ORDEM_LEIS.insert(ORDEM_LEIS.index("CPC") + 1, _curto)
# Notas que transcrevem um dispositivo sem trazer o número do artigo no próprio trecho.
ARTIGO_DA_NOTA = {"484": 5, "710": 54}
# Notas que transcrevem um artigo sem constar do inventário, porque o trecho não começa por "Art.". A 488 traz o caput do art. 1º do CDC.
NOTAS_EXTRAS = {"488": ("Brasil, [2022]", 1)}
_LEIS = {}


def _texto_cru(h):
    h = re.sub(r'<sup class="nota-ref">.*?</sup>', "", h)
    h = re.sub(r'<span class="pg-marca"[^>]*>.*?</span>', " ", h)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", h))).strip()


def leis():
    """Texto de cada artigo, por lei e número. Cada entrada traz as transcrições da tese e, se houver, o texto do Planalto."""
    if _LEIS:
        return _LEIS
    inv = json.loads((RAIZ / "estrutura" / "inventario-dispositivos-transcritos.json").read_text(encoding="utf-8"))
    notas = {str(n["n"]): (sec, n) for sec in SECOES for n in sec["notas"]}
    extras = [[POR_SLUG[next(sl for sl, ns in NOTAS_SECAO.items() if any(str(x[0]) == n for x in ns))]["n"], n, None, [str(a)], [chave], ""]
              for n, (chave, a) in NOTAS_EXTRAS.items()]
    for secao, nota, pagina_, arts, chaves, _ in inv + extras:
        chave = chaves[0] if chaves else "Brasil, [2022]"
        curto = LEIS_ABNT[chave][0]
        sec, n = notas[str(nota)]
        texto = _texto_cru(n["html"])
        trechos = re.findall(r"“([^”]+)”", texto)
        numeros = [int(a) for a in arts] or ([ARTIGO_DA_NOTA[str(nota)]] if str(nota) in ARTIGO_DA_NOTA else [])
        for a in numeros:
            proprios = [t for t in trechos if re.match(rf"\s*Art\. {a}\b", t)] or trechos
            for t in proprios:
                _LEIS.setdefault((curto, a), {"tese": [], "planalto": None})["tese"].append(
                    {"texto": t.strip(), "nota": str(nota), "pagina": n["pagina"], "slug": sec["slug"]})
    arq = RAIZ / "estrutura" / "dispositivos-planalto.json"
    if arq.exists():
        mapa = {"CDC": "CDC", "CF": "Constituição", "CC": "Código Civil"}
        dados = json.loads(arq.read_text(encoding="utf-8"))
        for d in dados["dispositivos"]:
            curto = mapa[d["sigla"]]
            inicio = int(re.match(r"\d+", d["artigo"]).group())
            _LEIS.setdefault((curto, inicio), {"tese": [], "planalto": None})["planalto"] = {
                "texto": d["texto"], "fonte": d["fonte"], "consulta": dados["consulta"], "artigo": d["artigo"], **({"data": d["data"]} if "data" in d else {})}
    return _LEIS


def texto_do_artigo(curto, numero, det=""):
    """O texto a mostrar para um artigo. Prefere a transcrição da tese que traz o inciso ou parágrafo citado, e senão a mais longa."""
    e = leis().get((curto, numero))
    if not e:
        return None
    if e["tese"]:
        partes = [x.strip() for x in re.split(r",", det) if x.strip()]

        def cobre(t):
            for parte in partes:
                m = re.match(r"§\s*(\d+)", parte)
                if m and not re.search(rf"§\s*{m.group(1)}\s*[º°o.]", t["texto"]):
                    return False
                m = re.match(r"(?:incisos?\s+)?([IVXLC]+)$", parte)
                if m and not re.search(rf"\b{m.group(1)}\s*[-–]", t["texto"]):
                    return False
            return True
        candidatos = [t for t in e["tese"] if cobre(t)] or e["tese"]
        return {"tipo": "tese", **max(candidatos, key=lambda t: len(t["texto"]))}
    if e["planalto"]:
        return {"tipo": "planalto", **e["planalto"]}
    return None


def html_texto_lei(t, prefixo):
    if t["tipo"] == "tese":
        return (f'<blockquote class="lei-texto" data-ref="p. {t["pagina"]}" data-alvo="{prefixo}tese/{t["slug"]}/#n{t["nota"]}"><p>“{esc(t["texto"])}”</p></blockquote>'
                f'<p class="lei-fonte ciencia">Redação transcrita na nota {esc(t["nota"])}, p. {t["pagina"]}.</p>')
    linhas = "".join(f"<p>{esc(l)}</p>" for l in t["texto"])
    return (f'<blockquote class="lei-texto planalto">{linhas}</blockquote>'
            f'<p class="lei-fonte acrescimo">Texto em vigor copiado do <a href="{esc(t["fonte"])}" rel="noopener">site do Planalto</a> em {t.get("data", "27/10/2026")}. Acréscimo posterior, fora da tese.</p>')


class _Leis:
    """Registro das notas de lei de uma página. Cada artigo citado ganha um número e o texto integral no rodapé."""

    def __init__(self, prefixo):
        self.prefixo, self.itens, self.chaves = prefixo, [], {}

    def nota(self, rotulo, artigos):
        norma = re.sub(r"\s+", " ", re.sub(r"§\s*", "§ ", rotulo.replace("Código de Defesa do Consumidor", "CDC"))).strip().lower()
        chave = (norma, tuple(t.get("nota") or t.get("artigo") for t in artigos))
        if chave not in self.chaves:
            self.itens.append((rotulo, artigos))
            self.chaves[chave] = len(self.itens)
        return self.chaves[chave]

    def html(self):
        if not self.itens:
            return ""
        lis = []
        for i, (rotulo, artigos) in enumerate(self.itens, 1):
            corpo = "".join(html_texto_lei(t, self.prefixo) for t in artigos)
            lis.append(f'<li id="lei-{i}"><p class="lei-rotulo">{esc(rotulo)} <a class="volta" href="#lei-r-{i}" aria-label="Voltar ao texto">↩</a></p>{corpo}</li>')
        return ('<section class="leis-pagina interno" aria-labelledby="leis-titulo"><h2 id="leis-titulo">A lei citada nesta página</h2>'
                f'<ol>{"".join(lis)}</ol></section>')


# Onde cada artigo aparece no site, para que a Legislação leve de volta às páginas que o usam. Auditoria de 04/11/2026.
LEI_USOS = {}
PAGINA_ATUAL = [None]


# Nos casos comentados, desde 16/12/2026, por ordem do autor, que achou as referências repetidas demais. Cada artigo aparece uma vez
# no rodapé, com o caput e só os incisos e parágrafos que a página cita, do texto em vigor, e a chamada numerada vem só na primeira menção.
# A citação composta (arts. 6º, III, e 31 do CDC) também conta.
_ITEM_LEI = rf"{_NUM}{_DET}"
PADRAO_LEI_CASO = re.compile(rf"\b(?:arts?\.|artigos?)\s*(?P<itens>{_ITEM_LEI}(?:\s*(?:,\s*e|,|e)\s+{_ITEM_LEI})*)\s*,?\s*d[oa]s?\s+{_DIPLOMA.replace('(?P<dip>', '(?P<dip>LGPD|')}")


def _linhas_do_artigo(linhas, dets):
    """O caput e as linhas dos incisos e parágrafos citados. Sem detalhe em alguma menção, o artigo inteiro."""
    if not all(dets):
        return linhas
    quer = {0}
    for det in dets:
        paragrafo = 0
        for parte in re.split(r"\s*,\s*|\s+e\s+", det):
            m = re.match(r"§\s*(\d+)", parte)
            if m or parte == "parágrafo único":
                padrao = rf"§\s*{m.group(1)}\s*[º°o.]" if m else r"Parágrafo único"
                paragrafo = next((i for i, l in enumerate(linhas) if re.match(padrao, l)), 0)
                quer.add(paragrafo)
            m = re.match(r"(?:incisos?\s+)?([IVXLC]+)$", parte)
            if m:
                quer |= {i for i in [next((i for i, l in enumerate(linhas) if i > paragrafo and re.match(rf"{m.group(1)}\s*[-–]", l)), None)] if i is not None}
    return [linhas[i] for i in sorted(quer)]


def com_lei_caso(corpo, prefixo):
    pedacos, fora, artigos = re.split(r"(<[^>]+>)", corpo), 0, {}
    salta = ("script", "style", "a", "sup", "title", "h1", "h2", "h3", "figcaption", "blockquote")

    def linhas_de(curto, n):
        d = LEIS_PLANALTO["leis"].get(curto, {}).get("arts", {}).get(n)
        if d:
            return d
        e = LEIS_EXTRAS.get((curto, int(n) if n.isdigit() else n))
        return list(e["texto"]) if e else None

    for i, pedaco in enumerate(pedacos):
        if pedaco.startswith("<"):
            m = re.match(r"<(/?)([a-zA-Z0-9]+)", pedaco)
            if m and m.group(2).lower() in salta and not pedaco.endswith("/>"):
                fora = max(0, fora + (-1 if m.group(1) else 1))
            continue
        if fora or "art" not in pedaco:
            continue

        def troca(m):
            curto = "Lei nº 13.709/2018" if m.group("dip") == "LGPD" else _diploma(m.group("dip"))[0]
            novos = []
            for it in re.finditer(rf"(?<![\d§])(?<!§ )({_NUM})({_DET})", m.group("itens")):
                n = re.match(r"\d+(?:-[A-Z])?", it.group(1)).group()
                linhas = linhas_de(curto, n)
                if not linhas:
                    print("AVISO  lei sem texto em", PAGINA_ATUAL[0] and PAGINA_ATUAL[0][0], curto, n)
                    continue
                det = re.sub(r"\s+", " ", re.sub(r"§\s*", "§ ", it.group(2))).strip(" ,")
                if (curto, n) not in artigos:
                    artigos[(curto, n)] = {"k": len(artigos) + 1, "dets": [], "linhas": linhas}
                    novos.append(artigos[(curto, n)]["k"])
                artigos[(curto, n)]["dets"].append(det)
                if PAGINA_ATUAL[0]:
                    caminho_atual, titulo_atual, camada_atual = PAGINA_ATUAL[0]
                    LEI_USOS.setdefault((curto, int(n) if n.isdigit() else n), {}).setdefault(caminho_atual, (titulo_atual, camada_atual))
            return m.group(0) + "".join(f'<sup class="lei-ref interno"><a href="#lei-{k}" id="lei-r-{k}">{k}</a></sup>' for k in novos)
        pedacos[i] = PADRAO_LEI_CASO.sub(troca, pedaco)
    if not artigos:
        return corpo
    lis = ""
    for (curto, n), a in artigos.items():
        nome = f"art. {n}{'º' if n.isdigit() and int(n) < 10 else ''} " + ("da " if re.match("Lei|Const", curto) else "do ") + ("LGPD" if curto == "Lei nº 13.709/2018" else curto)
        texto = "".join(f"<p>{esc(l)}</p>" for l in _linhas_do_artigo(a["linhas"], a["dets"]))
        lis += (f'<li id="lei-{a["k"]}"><p class="lei-rotulo">{esc(nome)} <a class="volta" href="#lei-r-{a["k"]}" aria-label="Voltar ao texto">↩</a></p>'
                f'<blockquote class="lei-texto planalto">{texto}</blockquote></li>')
    rodape = ('<section class="leis-pagina interno" aria-labelledby="leis-titulo"><h2 id="leis-titulo">A lei citada nesta página</h2>'
              f'<ol>{lis}</ol><p class="lei-fonte">Texto em vigor no site do Planalto. O artigo inteiro está na <a href="{prefixo}legislacao/">Legislação</a>.</p></section>')
    novo = "".join(pedacos)
    corte = novo.rfind("</article>")
    return novo[:corte] + rodape + novo[corte:] if corte >= 0 else novo + rodape


def com_lei(corpo, prefixo):
    """Acrescenta a nota de lei a cada artigo citado com o nome da lei na mesma frase, fora de links e scripts."""
    if PAGINA_ATUAL[0] and PAGINA_ATUAL[0][0].startswith("casos/"):
        return com_lei_caso(corpo, prefixo)
    registro = _Leis(prefixo)
    pedacos = re.split(r"(<[^>]+>)", corpo)
    fora = 0
    usados = set()
    salta = ("script", "style", "a", "sup", "title", "h1", "h2", "h3", "figcaption")
    for i, pedaco in enumerate(pedacos):
        # Trecho entre <!--sem-lei--> e <!--/sem-lei--> fica sem nota de lei. Serve às gavetas da Informação no aviso de 29/11/2026,
        # que já mostram o texto da lei e ficam escondidas na Doutrina, onde a nota deixaria a numeração com um buraco.
        if pedaco in ("<!--sem-lei-->", "<!--/sem-lei-->"):
            fora = max(0, fora + (1 if pedaco == "<!--sem-lei-->" else -1))
            continue
        if pedaco.startswith("<"):
            m = re.match(r"<(/?)([a-zA-Z0-9]+)", pedaco)
            if m and m.group(2).lower() in salta and not pedaco.endswith("/>"):
                fora = max(0, fora + (-1 if m.group(1) else 1))
            continue
        if fora or "art" not in pedaco:
            continue

        def troca(m):
            curto, _ = _diploma(m.group("dip"))
            nums = m.group("nums")
            det = re.sub(r"\s+", " ", re.sub(r"§\s*", "§ ", m.group("det"))).strip(" ,")
            def chave_num(x):
                s = re.match(r"\d+(?:-[A-Z])?", x).group()
                return int(s) if s.isdigit() else s
            if re.search(r"\sa\s", nums):
                numeros = [chave_num(nums)]
            else:
                numeros = [chave_num(x) for x in re.split(r"\s*(?:,|\se\s)\s*", nums) if x and re.match(r"\d+", x)]
            textos = [t for t in ((texto_do_artigo(curto, n, det if len(numeros) == 1 else "") if isinstance(n, int) else None) or LEIS_EXTRAS.get((curto, n)) for n in numeros) if t]
            if not textos:
                return m.group(0)
            if PAGINA_ATUAL[0]:
                caminho_atual, titulo_atual, camada_atual = PAGINA_ATUAL[0]
                for n in numeros:
                    LEI_USOS.setdefault((curto, n), {}).setdefault(caminho_atual, (titulo_atual, camada_atual))
            rotulo = re.sub(r"\s+", " ", m.group(0)).strip()
            k = registro.nota(rotulo, textos)
            ident = f"lei-r-{k}" if k not in usados else ""
            usados.add(k)
            return m.group(0) + f'<sup class="lei-ref interno"><a href="#lei-{k}"{f" id={chr(34)}{ident}{chr(34)}" if ident else ""}>{k}</a></sup>'
        pedacos[i] = PADRAO_DISPOSITIVO.sub(troca, pedaco)
    novo = "".join(pedacos)
    rodape = registro.html()
    if not rodape:
        return corpo
    corte = novo.rfind("</article>")
    return novo[:corte] + rodape + novo[corte:] if corte >= 0 else novo + rodape


# Texto oficial dos artigos da página de Legislação, copiado do site do Planalto pelo navegador do autor em 25/11/2026,
# por ordem do autor, que achou dispositivos duplicados e trechos cortados na página. Fica em estrutura/leis-planalto.json.
LEIS_PLANALTO = json.loads((RAIZ / "estrutura" / "leis-planalto.json").read_text(encoding="utf-8")) if (RAIZ / "estrutura" / "leis-planalto.json").exists() else {"leis": {}}
# Artigos longos de que a página traz só o caput e os incisos que o site usa.
SO_CITADOS = {("Constituição", 5): "Só o caput e os incisos que o site usa."}


def _linha_viva(l):
    """Tira as linhas que só guardam o lugar de um dispositivo revogado ou vetado."""
    resto = re.sub(r"\([^)]*\)", "", l)
    resto = re.sub(r"^(§\s*\d+[º°o]?|Parágrafo único\.?|[IVXLC]+|[a-z]\))\s*[-–.]?\s*", "", resto.strip())
    return bool(resto.strip(" .;-–"))


def _chave_art(n):
    m = re.match(r"(\d+)(.*)", str(n))
    return (int(m.group(1)), m.group(2))


def gerar_legislacao():
    """A página de legislação do técnico. Cada artigo que o site usa, uma vez só, com o texto oficial em vigor, por lei.
    As transcrições da tese ficam como remissão na Ciência, sem repetir o texto, desde 25/11/2026."""
    prefixo = "../"
    dados = leis()
    indice = dispositivos()["indice"]
    longo_para_curto = {"Código de Defesa do Consumidor": "CDC", "Constituição Federal": "Constituição", "Código Civil": "Código Civil", "Código de Processo Civil": "CPC"}
    citado_em = {}
    for longo, artigos in indice.items():
        curto = longo_para_curto.get(longo, longo)
        for (numero, _, _), secs in artigos.items():
            citado_em.setdefault((curto, numero), set()).update(secs)
    for (curto, numero), e in dados.items():
        for t in e["tese"]:
            citado_em.setdefault((curto, numero), set()).add(t["slug"])
    chaves = set(dados) | {k for k in LEIS_EXTRAS}
    for curto, v in LEIS_PLANALTO["leis"].items():
        for a in v["arts"]:
            chaves.add((curto, int(a) if a.isdigit() else a))
    grupos, nav = [], []
    for curto in ORDEM_LEIS:
        numeros = sorted({n for c, n in chaves if c == curto}, key=_chave_art)
        if not numeros:
            continue
        nome, oficial = NOME_LEI[curto]
        ancora_lei = "lei-" + re.sub(r"[^a-z0-9]+", "-", curto.lower()).strip("-")
        lei_pl = LEIS_PLANALTO["leis"].get(curto, {})
        itens = []
        for n in numeros:
            e = dados.get((curto, n), {"tese": [], "planalto": None})
            parcial = False
            faixa = e["planalto"] and " a " in e["planalto"]["artigo"]
            n_txt = str(n)
            rotulo = f"arts. {e['planalto']['artigo']}" if faixa else f"art. {n_txt}{'º' if isinstance(n, int) and n < 10 else ''}"
            if faixa:
                linhas, fonte, data = e["planalto"]["texto"], e["planalto"]["fonte"], e["planalto"].get("data", "27/10/2026")
            elif lei_pl.get("arts", {}).get(n_txt):
                linhas, fonte, data = lei_pl["arts"][n_txt], lei_pl["url"], LEIS_PLANALTO["consulta"]
            elif e["planalto"]:
                linhas, fonte, data = e["planalto"]["texto"], e["planalto"]["fonte"], e["planalto"].get("data", "27/10/2026")
            elif (curto, n) in LEIS_EXTRAS:
                x = LEIS_EXTRAS[(curto, n)]
                linhas, fonte, data = x["texto"], x["fonte"], x["data"]
                # Os artigos do aviso de 29/11/2026 vêm só com a parte que o site usa, com [...] no lugar do resto.
                parcial = x.get("parcial", False)
            else:
                linhas, fonte, data = [], None, None
            linhas = [l for l in linhas if _linha_viva(l)]
            textos = ""
            if linhas:
                nota_parte = SO_CITADOS.get((curto, n)) or ("Só a parte do artigo que o site usa." if parcial else "")
                textos = (f'<blockquote class="lei-texto planalto">{"".join(f"<p>{esc(l)}</p>" for l in linhas)}</blockquote>'
                          + (f'<p class="lei-fonte">{esc(nota_parte)}</p>' if nota_parte else "")
                          + f'<p class="lei-fonte acrescimo">Texto em vigor no <a href="{esc(fonte)}" rel="noopener">site do Planalto</a>, consultado em {data}.</p>')
            notas_tese = sorted({(t["nota"], t["pagina"], t["slug"]) for t in e["tese"]}, key=lambda x: int(x[0]))
            if notas_tese:
                textos += ('<p class="lei-fonte ciencia">Transcrito na tese ' + ("na nota " if len(notas_tese) == 1 else "nas notas ")
                           + ", ".join(f'<a href="{prefixo}tese/{sl}/#n{nt}">{nt}</a> (p. {pg})' for nt, pg, sl in notas_tese) + ".</p>")
            secs = sorted(citado_em.get((curto, n), []), key=lambda slug: SECOES.index(POR_SLUG[slug]))
            onde = ", ".join(f'<a href="{prefixo}tese/{slug}/">{esc(POR_SLUG[slug]["n"] or POR_SLUG[slug]["titulo"].capitalize())}</a>' for slug in secs)
            usos = LEI_USOS.get((curto, n), {})
            vistos, publicos, estudo = set(), [], []
            for c, (t, cam) in sorted(usos.items(), key=lambda x: x[1][0]):
                if t in vistos:
                    continue
                vistos.add(t)
                (estudo if cam == "ciencia" else publicos).append(f'<a href="{prefixo}{c}">{esc(t)}</a>')
            aparece = ""
            if publicos:
                aparece = ('<p class="lei-usos">Aparece em ' + ", ".join(publicos)
                           + ("" if not estudo else f'<span class="ciencia">, {", ".join(estudo)}</span>') + ".</p>")
            elif estudo:
                aparece = f'<p class="lei-usos ciencia">Aparece em {", ".join(estudo)}.</p>'
            ancora = f"{ancora_lei}-{n_txt.lower()}"
            itens.append(f'<li class="artigo-lei" id="{ancora}"><h3>{esc(rotulo)}</h3>{textos}{aparece}'
                         + (f'<p class="lei-fonte ciencia">Citado em {onde}.</p>' if onde else "") + "</li>")
        nav.append(f'<li><a href="#{ancora_lei}">{esc(nome)}</a></li>')
        grupos.append(f'<section class="bloco lei-grupo" id="{ancora_lei}" aria-labelledby="{ancora_lei}-titulo">'
                      f'<h2 id="{ancora_lei}-titulo">{esc(nome)}</h2><p class="lei-oficial">{esc(oficial)}</p><ol class="artigos-lei">{"".join(itens)}</ol></section>')
    corpo = ('<article class="folha leitura legislacao">'
             '<header class="folha-cabeca"><p class="sobrelinha">Para operar</p><h1>Legislação</h1>'
             '<p class="abertura-pagina">Os artigos de lei que o site usa, cada um uma vez, com o texto em vigor no site do Planalto, para não precisar abrir a lei. '
             'Cada artigo leva de volta às páginas em que é usado.</p></header>'
             f'<nav class="bloco indice-roteiro" aria-label="Leis"><h2>Por lei</h2><ol>{"".join(nav)}</ol></nav>'
             + "".join(grupos)
             + saidas_html([("As situações, para operar", f"{prefixo}roteiro/"), ("As diretrizes de controle", f"{prefixo}roteiro/diretrizes/"),
                            ("Seus direitos", f"{prefixo}direitos/")]) + "</article>")
    jsonld = {"@context": "https://schema.org", "@type": "WebPage", "name": "Legislação · Lex Plataformae", "inLanguage": "pt-BR",
              "url": BASE + "/legislacao/", "isBasedOn": {"@type": "Thesis", "@id": BASE + "/#tese", "name": TITULO_TESE},
              "mentions": [{"@type": "Legislation", "name": NOME_LEI[c][1]} for c in ORDEM_LEIS if any(k[0] == c for k in dados)]}
    pasta = SAIDA / "legislacao"
    pasta.mkdir(exist_ok=True)
    desc = "Os artigos de lei que a tese usa, com o texto integral, organizados por lei, para quem vai advogar."
    (pasta / "index.html").write_text(pagina("Legislação citada, com o texto integral dos artigos · Lex Plataformae", desc, corpo, prefixo, "legislacao/", jsonld, superficie=prefixo, lei=False), encoding="utf-8")


# Autores e referências. A lista de referências da tese entra no site como está, em Ciência, com a área de cada entrada.
# As citações do texto viram balões. Em Informação e Doutrina, os parênteses da referência dão lugar a um sinal discreto
# com o nome do autor, e a referência completa aparece ao passar o mouse ou tocar. Em Ciência, os parênteses ficam por extenso.
_MARCA_REF = r'<span class="pg-marca" id="p(\d+)"[^>]*>p\. \d+</span>'
_INICIO_ENTRADA = re.compile(r"^\s*(?:<strong>)?[A-Z0-9ÁÉÍÓÚÂÊÔÃÕÇÜ][A-Z0-9ÁÉÍÓÚÂÊÔÃÕÇÜ'’&\-\. ]*?[A-Z0-9ÁÉÍÓÚÂÊÔÃÕÇÜ…\.](?:</strong>)?[,.]")
AREA_INVENTARIO = {"Direito": "direito", "Economia política": "economia", "Técnica e mídia": "tecnica", "Antropologia do consumo": "antropologia",
                   "Semiótica e linguagem": "semiotica", "Poder e subjetividade": "poder", "Imprensa e comunidade (laboratório)": "laboratorio"}
# Autores que o inventário de 27/10/2026 não alcançou, porque a entrada vinha colada a outra na virada de página ou fora da caixa alta.
AREA_EXTRA = {"FREITAS": "direito", "BURAWOY": "laboratorio", "WILDE": "laboratorio"}
# Grafias da tese que divergem da lista de referências.
GRAFIAS = {"VICENT": "VINCENT", "MCCRAKEN": "MCCRACKEN"}
_REFS = []
_AUTORES = {}
ENTIDADES = {"BRASIL": "Brasil", "RIOT GAMES": "Riot Games", "LEAGUE OF LEGENDS WIKI": "League of Legends Wiki"}


def _chave_nome(t):
    t = re.sub(r"\s*(?:et al\.?|…|\.\.\.)\s*$", "", t.strip())
    t = t.upper().strip(" .,…")
    return GRAFIAS.get(t, t)


def _chave_titulo(t):
    """Entrada que começa pelo título é citada pela primeira palavra, como CRASHS… ou COMO…."""
    return _chave_nome(t.split()[0]) if t else t


# Erros de dado da lista de referências da tese, corrigidos no site com marca datada. Crítica de 09/11/2026.
# Cada correção diz onde a entrada começa, o trecho errado, o certo, a data e a nota. Em anos_citados ficam os anos que o
# texto da tese usa nas citações e que a entrada corrigida não traz mais, para a citação continuar achando a entrada.
# 04/12/2026, por ordem do autor. A tese cita Andrade, 2021, que é a dissertação de mestrado depositada no repositório da
# UNESP em 2021, e a lista trazia o livro que saiu dela, de 2022. A entrada passa à dissertação, com a nota.
CORRECOES_REFS = [
    {"inicio": "WARREN, Samuel D.; BRANDEIS, Louis D.", "errado": "[201-?]", "certo": "1890", "data": "09/11/2026",
     "nota": "A lista da tese registra [201-?].", "anos_citados": ["201-?"]},
    {"inicio": "ANDRADE, Victor Luiz Pereira de. Propriedade industrial na Constituição",
     "errado": "<strong>Propriedade industrial na Constituição:</strong> interesse social e desenvolvimento. Curitiba: Editora Juruá, 2022.",
     "certo": ("<strong>A constitucionalização da propriedade industrial:</strong> tendo em vista o interesse social e o desenvolvimento "
               "tecnológico e econômico do Brasil. 2021. 255 f. Dissertação (Mestrado em Direito) – Universidade Estadual Paulista (Unesp), "
               "Faculdade de Ciências Humanas e Sociais, Franca, 2021. Disponível em: http://hdl.handle.net/11449/216223. Acesso em: 4 dez. 2026."),
     "data": "04/12/2026",
     "nota": ("A lista da tese registra o livro que saiu desta dissertação, Propriedade industrial na Constituição (Curitiba, Juruá, 2022), "
              "e o texto da tese cita a dissertação, de 2021."),
     "anos_citados": []},
]


# Cópias arquivadas das referências da web, acréscimo de 24/11/2026, por ordem do autor. O site guarda só o link
# da cópia que o Internet Archive mantém, a mais próxima da data de acesso, porque a página é de terceiro.
# O inventário fica em estrutura/acervo/referencias.json, com a data de acesso, a natureza e o campo arquivo.
DATA_ACERVO = "24/11/2026"
_ACERVO = {}


def _url_chave(u):
    return re.sub(r"^https?://(www\.)?", "", u.replace("&amp;", "&")).rstrip("/").lower()


def acervo():
    if not _ACERVO:
        arq = RAIZ / "estrutura" / "acervo" / "referencias.json"
        if arq.exists():
            for x in json.loads(arq.read_text(encoding="utf-8")):
                if x.get("arquivo"):
                    _ACERVO[_url_chave(x["url"])] = x
    return _ACERVO


def copia_arquivada(url):
    """O link da cópia arquivada e a data dela, em dd/mm/aaaa, ou None."""
    x = acervo().get(_url_chave(url))
    if not x:
        return None
    ts = x["arquivo"]
    import datetime as _dt
    hora = _dt.datetime.strptime(ts[:14].ljust(14, "0"), "%Y%m%d%H%M%S") - _dt.timedelta(hours=3)  # o arquivo data em UTC, o site em Brasília
    return f'https://web.archive.org/web/{ts}/{x.get("endereco_copia") or x.get("endereco_atual") or x["url"]}', hora.strftime("%d/%m/%Y")


def link_copia(url, classe="copia-arquivada"):
    """O endereço atual, quando a página mudou de lugar, e a cópia arquivada."""
    c = copia_arquivada(url)
    if not c:
        return ""
    x = acervo().get(_url_chave(url), {})
    atual = (f'<a class="{classe}" href="{esc(x["endereco_atual"])}" rel="noopener">Endereço atual</a> ' if x.get("endereco_atual") else "")
    return atual + f'<a class="{classe}" href="{esc(c[0])}" rel="noopener">Cópia arquivada em {c[1]}</a>'


# Nas páginas da monografia e da dissertação, a citação se resolve na lista da própria obra, e não na da tese. 18/12/2026.
REF_OBRA = [None]
_REFS_OBRA = {}


def referencias():
    """As entradas da lista de referências da tese, na ordem e na forma da tese, separadas também quando a virada de página as colou.
    Com REF_OBRA ligado, as da monografia ou da dissertação."""
    if REF_OBRA[0]:
        return referencias_obra(REF_OBRA[0])
    if _REFS:
        return _REFS
    return _montar_refs(POR_SLUG.get("referencias"), _REFS)


def referencias_obra(nome):
    if nome not in _REFS_OBRA:
        corpus = json.loads((RAIZ / "dados" / f"corpus-{nome}.json").read_text(encoding="utf-8"))
        sec = next((x for x in corpus["secoes"] if x["slug"] == "referencias"), None)
        _REFS_OBRA[nome] = []
        _montar_refs(sec, _REFS_OBRA[nome])
    return _REFS_OBRA[nome]


def _montar_refs(ref, _REFS):
    if not ref:
        return _REFS
    inv = json.loads((RAIZ / "estrutura" / "inventario-autores.json").read_text(encoding="utf-8"))["autores"]
    area_sob = {_chave_nome(a["sob"]): AREA_INVENTARIO.get(a["area"], "laboratorio") for a in inv}
    nome_sob = {a["sob"]: a["nome"] for a in inv}
    pagina_ = ref["pagina_inicio"]
    for b in ref["blocos"]:
        pedacos = re.split(f"({_MARCA_REF})", b["html"])
        atual, i = None, 0
        while i < len(pedacos):
            p_ = pedacos[i]
            if re.fullmatch(_MARCA_REF, p_ or ""):
                pagina_ = int(pedacos[i + 1])
                seguinte = pedacos[i + 2] if i + 2 < len(pedacos) else ""
                if atual is not None and _texto_cru(atual["html"]).endswith(".") and _INICIO_ENTRADA.match(seguinte):
                    _REFS.append(atual)
                    atual = None
                elif atual is not None:
                    atual["html"] += p_
                i += 2
                continue
            if p_.strip():
                if atual is None:
                    atual = {"html": p_.strip(), "pagina": pagina_}
                else:
                    atual["html"] += p_
            i += 1
        if atual is not None:
            _REFS.append(atual)
    for n, e in enumerate(_REFS, 1):
        anos_citados = []
        for c in CORRECOES_REFS:
            if _texto_cru(e["html"]).startswith(c["inicio"]) and c["errado"] in e["html"]:
                e["html"] = (e["html"].replace(c["errado"], c["certo"])
                             + f' <span class="nota-par">Correção posterior de {c["data"]}. {esc(c["nota"])}</span>')
                anos_citados += c["anos_citados"]
        # A nota da correção não conta para o título nem para os anos da entrada, que vêm só da entrada corrigida.
        t = _texto_cru(re.sub(r'\s*<span class="nota-par">.*?</span>', "", e["html"]))
        e.update(n=n, texto=t, id=f"ref-{n}")
        m = re.match(r"^([A-Za-zÁÉÍÓÚÂÊÔÃÕÇÜáéíóúâêôãõçü'\-\. ]+?), (?=[A-ZÁÉÍÓÚ][a-zà-ú]|[A-Z]\.)", t)
        pessoa = bool(m) and not t.startswith(("BRASIL", "RIOT GAMES", "LEAGUE OF LEGENDS"))
        primeira_parte = re.match(r"^([^,.]+)", t).group(1)
        # Título inteiro em maiúsculas, como COMO COMPRAR RP BARATO..., também é entrada pelo título e se cita pela primeira
        # palavra (Como…, 2024a). Antes ela não era achada, e a citação abria outra entrada. Auditoria dos balões de 19/12/2026.
        titulo_na_frente = not pessoa and (primeira_parte != primeira_parte.upper() or len(primeira_parte.split()) > 5)
        e["chave"] = _chave_nome(m.group(1)) if pessoa else (_chave_titulo(primeira_parte) if titulo_na_frente else _chave_nome(primeira_parte))
        e["pessoa"] = pessoa
        e["anos"] = ({a + l for a, l in re.findall(r"\[?(\d{4}\??|\d{3}-\?)\]?([a-z]?)(?![\w])", t)} | {a + l for a, l in re.findall(r"\[?(\d{4}|\d{3}-\?)\]?([a-z]?)\b", t)}
                     | {a for a, l in re.findall(r"\[?(\d{4}|\d{3}-\?)\]?([a-z]?)\b", t)} | set(anos_citados))
        if pessoa:
            # O bloco dos autores termina no primeiro ponto que não fecha uma inicial, ou onde começa o título em negrito.
            negrito = len(_texto_cru(e["html"].split("<strong>")[0])) if "<strong>" in e["html"] else len(t)
            corte = next((mm.start() for mm in re.finditer(r"\. ", t) if not re.search(r"(?:\b[A-Z]|\bJR|\bJr)$", t[:mm.start()])), len(t))
            if negrito < corte:
                corte = t.rfind(".", 0, negrito + 1)
            # Prenome com mais de cinco palavras é sinal de que o título começou depois de uma inicial.
            ultimo = t[:corte].split(";")[-1]
            if "," in ultimo and len(ultimo.split(",", 1)[1].split()) > 5:
                base = len(t[:corte]) - len(ultimo)
                inicial = re.search(r"\b[A-Z]\.\s", ultimo.split(",", 1)[1])
                if inicial:
                    corte = base + len(ultimo.split(",", 1)[0]) + 1 + inicial.end() - 2
            bloco_autores, resto = t[:corte + 1], t[corte + 1:].strip()
            nomes = []
            for parte in re.split(r";\s*", re.sub(r"\s*\((?:org|coord|ed|orgs|coords|eds)\.\)", "", bloco_autores)):
                if "," in parte:
                    sob, dado = [x.strip() for x in parte.split(",", 1)]
                    dado = dado.rstrip(".") + ("." if re.search(r"\b[A-Z]\.?$", dado.rstrip(".")) else "")
                    etal = bool(re.search(r"\bet al\.?$", dado))
                    dado = re.sub(r"\s*\bet al\.?$", "", dado)
                    sob_ex = nome_sob.get(sob.upper()) or " ".join(w if w.lower() in ("de", "da", "do", "dos", "das", "e") else (w.capitalize() if not w.upper().startswith("JR") else "Jr.") for w in sob.lower().split())
                    nomes.append(f"{dado} {sob_ex}".strip() + (" et al." if etal else ""))
                elif parte.strip():
                    nomes.append(parte.strip())
            e["nomes"] = nomes
            titulo = re.split(r"\.\s+(?=In:|[A-Z0-9])", resto, maxsplit=1)[0].strip(" .")
            e["titulo"] = titulo
            e["area"] = area_sob.get(e["chave"]) or AREA_EXTRA.get(e["chave"], "laboratorio")
        else:
            e["nomes"] = []
            primeira, _, resto = t.partition(". ")
            entidade = primeira == primeira.upper() and len(primeira_parte.split()) <= 5
            e["titulo"] = (resto.split(". ")[0] if entidade and resto else primeira).strip(" .")
            e["area"] = "direito" if t.startswith("BRASIL") else "laboratorio"
            e["entidade"] = ENTIDADES.get(e["chave"], primeira.strip(" .")) if entidade else ""
        e["autoria"] = ((" e ".join([", ".join(e["nomes"][:-1]), e["nomes"][-1]]) if len(e["nomes"]) > 1 else e["nomes"][0])
                        if e["nomes"] else e.get("entidade", ""))
    return _REFS


def slug_autor(nome):
    import unicodedata
    t = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def autores_pessoas():
    """Cada primeiro autor pessoa da lista, com as entradas, a área e a página própria."""
    if _AUTORES:
        return _AUTORES
    for e in referencias():
        if not e["pessoa"]:
            continue
        a = _AUTORES.setdefault(e["chave"], {"chave": e["chave"], "entradas": [], "area": e["area"]})
        a["entradas"].append(e)
    for a in _AUTORES.values():
        primeiro = a["entradas"][0]["nomes"][0] if a["entradas"][0]["nomes"] else a["chave"].title()
        a["nome"] = re.sub(r"\s+et al\.$", "", primeiro)
        a["slug"] = slug_autor(a["nome"])
        # O próprio autor da tese aparece por último, na página do autor, e não ganha página entre os autores citados.
        a["proprio"] = a["chave"] == "ANDRADE" and a["nome"].startswith("Victor")
    return _AUTORES


def _autores_da_entrada(e):
    """Quantos autores a entrada traz, ou -1 quando ela termina em et al."""
    if any(n.endswith("et al.") for n in e.get("nomes", [])):
        return -1
    return len(e.get("nomes") or []) or 1


def _entrada_para(chave, ano, autores=None):
    candidatas = [e for e in referencias() if e["chave"] == chave]
    if not candidatas:
        return None
    ano_limpo = ano.replace("[", "").replace("]", "")
    do_ano = [e for e in candidatas if ano_limpo in e["anos"] or ano in e["anos"]]
    if do_ano:
        # Com duas entradas do mesmo autor no mesmo ano, vale a que tem os mesmos autores da citação. Andrade, 2021 é a obra
        # de um autor só, e não a de Andrade et al., do mesmo ano. Correção de 04/12/2026.
        if autores is not None and len(do_ano) > 1:
            iguais = [e for e in do_ano if _autores_da_entrada(e) == autores]
            if iguais:
                return iguais[0]
        return do_ano[0]
    # Entrada única do autor, mas de outro ano. Antes ela entrava no balão com título, e o balão mostrava obra que a
    # citação não indica (Martins, 2014 abria Flávio Martins, 2021), e o sobrenome nem sempre é da mesma pessoa.
    # Nas obras anteriores a citação fica sem balão. Na tese a entrada única continua, porque a lista foi conferida pelo autor
    # e a diferença é de edição (Unger, 2004 e a entrada de 2001). Auditoria dos balões de 19/12/2026.
    if len(candidatas) == 1:
        if REF_OBRA[0] and re.fullmatch(r"\d{4}[a-z]?", ano_limpo) and candidatas[0]["anos"]:
            return None
        return candidatas[0]
    # Ano simples sem nenhuma entrada do autor naquele ano. O balão ficaria com outra pessoa do mesmo sobrenome
    # (Silva, 2014 abria José Afonso da Silva). A citação fica sem balão. Auditoria dos balões de 19/12/2026.
    m_ano = re.fullmatch(r"(\d{4})[a-z]?", ano_limpo)
    if REF_OBRA[0] and m_ano and not any(x.startswith(m_ano.group(1)) for e in candidatas for x in e["anos"]):
        return None
    # A lista da tese às vezes não traz a letra que a citação usa, como em [202-?]h. O balão fica com a fonte, sem arriscar o título.
    base = candidatas[0]
    return {**base, "titulo": "", "id": base["id"], "incerta": True}


_ANO = r"(?<![\w-])(?:\[?\d{4}\??\]?[a-z]?|\[\d{3}-\?\][a-z]?)"


def unidades_citacao(conteudo, nome_antes=None):
    """As citações dentro de um parêntese, cada uma com a entrada da lista que ela indica."""
    achados, pendentes = [], []
    for tok in re.split(r";\s*", conteudo):
        tok = tok.strip()
        if not tok:
            continue
        m = re.match(rf"^(.*?)(?:,\s*|\s+)?({_ANO})(?:,\s*(.*))?$", tok)
        if m and re.search(r"\d", m.group(2)):
            nomes = m.group(1).strip(" ,")
            if " apud " in nomes:
                nomes = nomes.split(" apud ")[-1]
            principal = (pendentes[0] if pendentes else re.split(r",\s*| e ", nomes)[0]) if (nomes or pendentes) else nome_antes
            if principal and " apud " in principal:
                principal = principal.split(" apud ")[-1]
            # Quantos autores a citação nomeia, para separar a obra de um autor só da obra em coautoria do mesmo ano.
            if nomes and re.search(r"\bet al\b", nomes):
                autores = -1
            elif nomes or pendentes:
                autores = len(pendentes) + (len(re.split(r",\s*|\s+e\s+", nomes)) if nomes else 0)
            else:
                autores = None
            pendentes = []
            if not principal:
                continue
            e = _entrada_para(_chave_nome(principal), m.group(2), autores)
            if e:
                achados.append({"entrada": e, "pagina": (m.group(3) or "").strip()})
            continue
        if re.match(r"^\[?p\.|^\d", tok) and achados:
            achados[-1]["pagina"] = (achados[-1]["pagina"] + "; " + tok).strip("; ")
            continue
        if re.match(r"^[A-ZÁÉÍÓÚ][\wÀ-ú'\-\. ]{1,40}$", tok):
            pendentes.append(tok)
    return achados


_TRECHOS = {}
TRECHOS_USADOS = {}


def _paginas_citadas(txt):
    ps = []
    for a, b in re.findall(r"(\d+)(?:\s*[-–]\s*(\d+))?", txt or ""):
        a = int(a); b = int(b) if b else a
        if b < a and len(str(b)) < len(str(a)):
            b = int(str(a)[: len(str(a)) - len(str(b))] + str(b))
        ps.extend(range(a, min(b, a + 30) + 1))
    return ps


def trechos_banco():
    """As passagens integrais das obras citadas, do banco de notas e referências conferido pelo autor
    (`estrutura/acervo/trechos-banco.json`, saído de `ferramentas/extrair_banco.py`), por entrada da lista de referências.
    A obra se resolve pela mesma regra das citações do texto, com o ano da lista da tese. Feito em 10/12/2026."""
    if _TRECHOS:
        return _TRECHOS
    arq = RAIZ / "estrutura" / "acervo" / "trechos-banco.json"
    if not arq.exists():
        _TRECHOS[None] = []
        return _TRECHOS
    for t in json.loads(arq.read_text(encoding="utf-8"))["trechos"]:
        achados = unidades_citacao(f'{t["autores"]}, {t["ano"]}, {t["pagina"]}')
        if not achados or achados[0]["entrada"].get("incerta"):
            continue
        _TRECHOS.setdefault(achados[0]["entrada"]["id"], []).append(t)
    return _TRECHOS


def _trechos_para(e, pagina):
    lista = trechos_banco().get(e["id"]) or []
    ps = set(_paginas_citadas(pagina))
    if not ps:
        return []
    return [{"pagina": t["pagina"], "texto": t["texto"]}
            for t in lista if ps & set(t["paginas"])]


_PAG_DISSERTACAO = None


def _secao_dissertacao(pagina):
    """A seção e a âncora da dissertação para uma página citada, como p. 61-66."""
    global _PAG_DISSERTACAO
    if _PAG_DISSERTACAO is None:
        _PAG_DISSERTACAO = {}
        arq = RAIZ / "dados" / "corpus-dissertacao.json"
        if arq.exists():
            for sec in json.loads(arq.read_text(encoding="utf-8"))["secoes"]:
                for p_ in sec.get("paginas", []):
                    _PAG_DISSERTACAO.setdefault(p_, sec["slug"])
                # A página em que uma seção começa leva a essa seção, que é a que a citação costuma apontar.
                if sec.get("n"):
                    _PAG_DISSERTACAO[sec["pagina_inicio"]] = sec["slug"]
    m = re.search(r"\d+", pagina or "")
    if not m or int(m.group(0)) not in _PAG_DISSERTACAO:
        return None
    return f"{_PAG_DISSERTACAO[int(m.group(0))]}/#p{m.group(0)}"


def _dados_cita(achados, prefixo):
    itens = []
    for a in achados:
        e = a["entrada"]
        autor = autores_pessoas().get(e["chave"]) if e["pessoa"] and not REF_OBRA[0] else None
        if REF_OBRA[0]:
            # Na obra anterior, o balão leva à entrada da lista da própria obra.
            url = f'{prefixo}{REF_OBRA[0]}/referencias/#{e["id"]}'
        elif autor and autor.get("proprio") and "constitucionalização da propriedade industrial" in (e.get("titulo") or "").lower() and _secao_dissertacao(a["pagina"]):
            # A dissertação de 2021 está no site desde 18/12/2026. A citação leva ao trecho exato.
            url = f"{prefixo}dissertacao/{_secao_dissertacao(a['pagina'])}"
        elif autor and autor.get("proprio"):
            url = f"{prefixo}autor/"
        elif autor:
            url = f'{prefixo}autores/{autor["slug"]}/'
        else:
            url = f'{prefixo}referencias/#{e["id"]}'
        obra = ", ".join(x for x in (e["autoria"], e["titulo"]) if x)
        # As passagens não entram no data-cita, para não mudar as chaves da memória de tradução. Vão a dados/trechos.json,
        # pela obra e pela página, e o script as põe no balão. 10/12/2026.
        trechos = [] if REF_OBRA[0] else _trechos_para(e, a["pagina"])
        if trechos:
            TRECHOS_USADOS[f'{obra}|{a["pagina"]}'] = trechos
        itens.append({"autoria": e["autoria"], "obra": obra, "pagina": a["pagina"], "url": url, "area": e["area"], "pessoa": bool(e["pessoa"])})
    return itens


_NOME = r"[A-ZÁÉÍÓÚ][\wÀ-ú\-]+(?: Jr\.)?"


def _nome_antes(antes):
    """Na citação narrativa, como Douglas e Isherwood (1996, p. xxiv), o autor vem antes do parêntese. Vale o primeiro nome."""
    mm = re.search(rf"({_NOME})(?:,\s*{_NOME})*(?:\s+e\s+{_NOME})?(?: et al\.)?\s*$", antes)
    return mm.group(1) if mm else None


def com_autores(corpo, prefixo):
    """Marca as citações do texto. Fora de links, scripts e títulos. A cada parêntese com referência resolvida, um balão."""
    pedacos = re.split(r"(<[^>]+>)", corpo)
    fora = 0
    salta = ("script", "style", "a", "title", "h1", "h2", "h3", "figcaption", "button", "label")
    for i, pedaco in enumerate(pedacos):
        if pedaco.startswith("<"):
            m = re.match(r"<(/?)([a-zA-Z0-9]+)", pedaco)
            if m and m.group(2).lower() in salta and not pedaco.endswith("/>"):
                fora = max(0, fora + (-1 if m.group(1) else 1))
            continue
        if fora or "(" not in pedaco:
            continue

        def troca(m):
            conteudo = m.group(1)
            if not re.search(r"\d{3}", conteudo):
                return m.group(0)
            antes = pedaco[max(0, m.start() - 60):m.start()]
            nome_antes = None
            if re.match(rf"^\s*{_ANO}", conteudo):
                nome_antes = _nome_antes(antes)
            achados = unidades_citacao(conteudo, nome_antes)
            if not achados:
                return m.group(0)
            itens = _dados_cita(achados, prefixo)
            dados = esc(json.dumps(itens, ensure_ascii=False))
            area = itens[0]["area"]
            estilo = f' style="--area:var(--a-{area});--area-t:var(--a-{area}-t)"'
            sinal = "" if nome_antes else (
                f'<span class="cita-sinal" data-cita="{dados}"{estilo} aria-hidden="true">'
                # Pessoa aparece pelo sobrenome. Empresa, órgão ou site aparece pelo nome inteiro, que é como a citação o chama.
                + esc(" · ".join(dict.fromkeys((re.sub(r"^.* ", "", i_["autoria"]) if i_["pessoa"] else i_["autoria"]) if i_["autoria"] else "fonte" for i_ in itens[:2])))
                + ("" if len(itens) <= 2 else f" +{len(itens) - 2}") + "</span>")
            return f'{sinal}<span class="cita-grupo" data-cita="{dados}"{estilo}>{m.group(0)}</span>'
        pedacos[i] = re.sub(r"\(([^()<>]{3,400})\)", troca, pedaco)
    return "".join(pedacos)


_CITACOES = []


def citacoes_do_corpus():
    """Cada citação resolvida do texto integral, com a frase em que aparece, a página e o endereço exato."""
    if _CITACOES:
        return _CITACOES
    marca = re.compile(r'<span class="pg-marca" id="p(\d+)"[^>]*>[^<]*</span>')
    fronteira = re.compile(r'(?<=[a-zà-ú\)”"\]])[.?!]\s+(?=[A-ZÁÉÍÓÚ“"])')

    def frases(texto):
        cortes = [0] + [m.end() for m in fronteira.finditer(texto)] + [len(texto)]
        return [(cortes[k], cortes[k + 1]) for k in range(len(cortes) - 1)]

    def registra(texto, paginas, sec, ancora_de):
        for m in re.finditer(r"\(([^()]{3,400})\)", texto):
            conteudo = m.group(1)
            if not re.search(r"\d{3}", conteudo):
                continue
            nome_antes = _nome_antes(texto[max(0, m.start() - 60):m.start()]) if re.match(rf"^\s*{_ANO}", conteudo) else None
            achados = unidades_citacao(conteudo, nome_antes)
            if not achados:
                continue
            ini, fim = next(((a, b) for a, b in frases(texto) if a <= m.start() < b), (0, len(texto)))
            pagina_ = next((pg_ for pos, pg_ in reversed(paginas) if pos <= ini), paginas[0][1] if paginas else sec["pagina_inicio"])
            pagina_fim = next((pg_ for pos, pg_ in reversed(paginas) if pos < fim), pagina_)
            ref = f"p. {pagina_}" if pagina_fim == pagina_ else f"p. {pagina_}-{pagina_fim}"
            for a in achados:
                _CITACOES.append({"entrada": a["entrada"]["id"], "chave": a["entrada"]["chave"], "pessoa": a["entrada"]["pessoa"],
                                  "frase": texto[ini:fim].strip(), "pagina": pagina_, "ref": ref, "slug": sec["slug"], "ancora": ancora_de(pagina_),
                                  "secao": sec["n"] or sec["titulo"]})

    for sec in SECOES:
        if sec["slug"] == "referencias":
            continue
        for b in sec["blocos"]:
            if b["tipo"] == "marca":
                continue
            r = ref_bloco(b)
            inicio = r[2] if r else sec["pagina_inicio"]
            h = re.sub(r'<sup class="nota-ref">.*?</sup>', "", b["html"])
            texto, paginas, pos = "", [(0, inicio)], 0
            for parte in re.split(r'(<span class="pg-marca" id="p\d+"[^>]*>[^<]*</span>)', h):
                mm = marca.match(parte)
                if mm:
                    paginas.append((len(texto), int(mm.group(1))))
                    continue
                texto += html.unescape(re.sub(r"<[^>]+>", "", parte))
            texto = re.sub(r"\s+", " ", texto)
            registra(texto, paginas, sec, lambda pg_: f"#p{pg_}")
        for n in sec["notas"]:
            registra(_texto_cru(n["html"]), [(0, n["pagina"])], sec, lambda pg_, n=n: f'#n{n["n"]}')
    return _CITACOES


ORDEM_AREAS = ["direito", "economia", "tecnica", "antropologia", "semiotica", "poder", "laboratorio"]


def chip_area(area):
    return f'<span class="chip-area"{estilo_area(area)}>{esc(AREA_NOME[area])}</span>'


def ficha_citacao(c, nome, area, prefixo, autoria=None, obra=None):
    """Um balão de autor em forma de ficha. O nome pequeno em cima, o trecho da tese e a página."""
    return (f'<figure class="ficha"{estilo_area(area)}>' + (f'<figcaption class="autor">{esc(nome)}</figcaption>' if nome else "") +
            f'<blockquote data-ref="{esc(c["ref"])}" data-alvo="{prefixo}tese/{c["slug"]}/{c["ancora"]}"><p>{esc(c["frase"])}</p></blockquote>'
            f'<p class="ref"><a href="{prefixo}tese/{c["slug"]}/{c["ancora"]}">{esc(c["ref"])} · {esc(c["secao"])}</a></p></figure>')


def _primeira_pagina(t):
    return t["paginas"][0] if t["paginas"] else 0


def passagens_do_autor(a):
    """As passagens integrais das obras do autor que a tese cita, do banco conferido pelo autor, por obra e página.
    Ficam em português nas três línguas (translate="no"), porque são texto de terceiro. Acréscimo de 10/12/2026."""
    blocos = []
    for e in a["entradas"]:
        lista = sorted(trechos_banco().get(e["id"]) or [], key=_primeira_pagina)
        if not lista:
            continue
        obra = esc(", ".join(x for x in (e["autoria"], e["titulo"]) if x))
        itens = "".join(f'<li><blockquote class="passagem" lang="pt" translate="no"><p>“{esc(t["texto"])}”</p></blockquote>'
                        f'<p class="passagem-pg" translate="no">{obra}, {esc(t["pagina"])}.</p></li>' for t in lista)
        # Texto de terceiro não ganha nota de lei nem conta como uso do artigo na Legislação.
        blocos.append(f'<!--sem-lei--><ol class="passagens">{itens}</ol><!--/sem-lei-->')
    if not blocos:
        return ""
    return (f'<section class="bloco"><h2>As passagens citadas</h2>'
            f'<p class="nota-camada">Cada passagem é a que a tese usa, conferida na obra, inteira. Os mesmos trechos abrem no balão de cada citação. {marca_acrescimo("10/12/2026", "Passagens integrais acrescentadas depois da tese, a partir do banco de notas e referências conferido pelo autor.")}</p>'
            + "".join(blocos) + '</section>')


def gerar_autores():
    """As páginas de autor, em Ciência. Uma por primeiro autor pessoa da lista de referências, com as obras e cada trecho que o cita."""
    autores = autores_pessoas()
    cits = citacoes_do_corpus()
    por_chave = {}
    for c in cits:
        if c["pessoa"]:
            por_chave.setdefault(c["chave"], []).append(c)
    declarados = {chave: nome for nome, _, chave in AUTORES + AUTORES_5}
    raiz = SAIDA / "autores"
    raiz.mkdir(exist_ok=True)
    grupos = {}

    def mesma_area(autor):
        return sorted((x for x in autores.values() if x["area"] == autor["area"] and not x.get("proprio")), key=lambda x: x["nome"])

    for chave, a in autores.items():
        if a.get("proprio"):
            continue
        grupos.setdefault(a["area"], []).append(a)
        prefixo = "../../"
        lista = por_chave.get(chave, [])
        vistos, fichas, autorias = set(), [], []
        for c in lista:
            k = (c["frase"], c["slug"])
            if k in vistos:
                continue
            vistos.add(k)
            e = next(x for x in a["entradas"] if x["id"] == c["entrada"])
            autorias.append((c, e))
        # Na página do próprio autor, o nome no balão só aparece quando a autoria muda de uma obra para outra.
        varias = len({e["autoria"] for _, e in autorias}) > 1
        for c, e in autorias:
            nome_balao = e["autoria"] if varias and e["autoria"] != a["nome"] else None
            fichas.append(ficha_citacao(c, nome_balao, a["area"], prefixo, obra=", ".join(x for x in (e["autoria"], e["titulo"]) if x)))
        autoria_unica = autorias[0][1]["autoria"] if autorias and not varias and autorias[0][1]["autoria"] != a["nome"] else None
        obras = "".join(f'<li id="{e["id"]}">{html_do_corpus(e["html"], "referencias", prefixo)}</li>' for e in a["entradas"])
        declarado = ""
        papel = ""
        if chave in declarados or chave.replace(" JR", " JR.") in declarados:
            cap = "fundamentos/" if any(chave.startswith(k.rstrip(".")) for _, _, k in AUTORES) else "dogmatica/"
            declarado = f'<p class="nota-camada">A abertura de capítulo que declara a função deste autor está em <a href="{prefixo}{cap}">{"Fundamentos" if cap.startswith("f") else "Dogmática"}</a>.</p>'
            # O parágrafo de abertura de capítulo que nomeia o autor diz o papel dele no argumento.
            padrao_nome = next((pd for _, pd, k in AUTORES + AUTORES_5 if k.rstrip(".") == chave.rstrip(".") or k == chave.replace(" JR", " JR.")), None)
            for numero_cap in ("3", "4", "5"):
                sec_cap = POR_NUMERO.get(numero_cap)
                if not (sec_cap and padrao_nome) or papel:
                    continue
                for par in paragrafos(sec_cap):
                    if par["bloco"]["tipo"] == "p" and re.search(padrao_nome, _plano(par["bloco"]["html"])):
                        papel = (f'<section class="bloco"><h2>O papel no argumento</h2>{citado(par, sec_cap, prefixo)}</section>')
                        break
        por_secao = {}
        for c in lista:
            por_secao[c["slug"]] = por_secao.get(c["slug"], 0) + 1
        maiores = sorted(por_secao, key=lambda x: -por_secao[x])[:3]
        # A abertura é uma linha de dados, com o número de trechos, a área e as seções em que mais aparece. Uma frase de molde
        # repetida em noventa páginas soava como máquina. Revisão de rótulos de 05/11/2026.
        links_onde = [f'<a href="{prefixo}tese/{x}/" title="{esc(POR_SLUG[x]["titulo"])}">{esc(POR_SLUG[x]["n"] or POR_SLUG[x]["titulo"])}</a>' for x in maiores if x in POR_SLUG]
        onde = ", ".join(links_onde[:-1]) + (" e " if len(links_onde) > 1 else "") + (links_onde[-1] if links_onde else "")
        area_txt = "Fontes do objeto e do laboratório" if a["area"] == "laboratorio" else AREA_NOME.get(a["area"], a["area"])
        dados_autor = [f'{len(fichas)} {"trecho" if len(fichas) == 1 else "trechos"} na tese' if fichas else 'Na lista de referências', esc(area_txt)]
        if onde:
            dados_autor.append(f'{"mais presente em" if len(maiores) > 1 else "em"} {onde}')
        abertura_autor = f'<p class="abertura-pagina dados-autor">{" · ".join(dados_autor)}</p>'
        corpo = (f'<article class="folha leitura autor-citado"{estilo_area(a["area"])}>'
                 f'<nav class="trilha" aria-label="Você está em"><a href="../">Autores</a></nav>'
                 f'<header class="folha-cabeca"><p class="sobrelinha">{chip_area(a["area"])}</p><h1>{esc(a["nome"])}</h1>{abertura_autor}{declarado}</header>'
                 + papel +
                 f'<section class="bloco"><h2>Na lista de referências</h2><ul class="refs-autor">{obras}</ul></section>'
                 + passagens_do_autor(a) +
                 f'<section class="bloco"><h2>Onde aparece no texto integral</h2><p class="nota-camada">Na ordem da tese{f", todos de {esc(autoria_unica)}" if autoria_unica else ""}.</p>'
                 f'<div class="fichas">{"".join(fichas)}</div></section></article>')
        jsonld = {"@context": "https://schema.org", "@type": "ProfilePage", "url": f'{BASE}/autores/{a["slug"]}/',
                  "mainEntity": {"@type": "Person", "name": a["nome"]}, "isPartOf": {"@type": "Thesis", "@id": BASE + "/#tese", "name": TITULO_TESE}}
        destino = raiz / a["slug"]
        destino.mkdir(parents=True, exist_ok=True)
        a["citacoes"] = len(fichas)
        (destino / "index.html").write_text(
            pagina(f'{a["nome"]} · Autores · Lex Plataformae', (f'{a["nome"]} na tese. As obras da lista de referências e ' + ('o trecho em que a tese o cita.' if len(fichas) == 1 else f'os {len(fichas)} trechos em que a tese o cita.') if fichas else f'{a["nome"]} na tese. As obras da lista de referências.'),
                   corpo, prefixo, f'autores/{a["slug"]}/', jsonld, camada="ciencia", superficie=prefixo,
                   irmas=(f'Também em {area_txt}', [(esc(x["nome"]), f'../{x["slug"]}/', x is a) for x in mesma_area(a)])), encoding="utf-8")
    secoes = []
    for area in ORDEM_AREAS:
        lista = sorted(grupos.get(area, []), key=lambda a: -a.get("citacoes", 0))
        if not lista:
            continue
        itens = "".join(f'<li><a href="{a["slug"]}/">{esc(a["nome"])}</a> ' + (f'<span class="vezes">{a["citacoes"]}</span>' if a.get("citacoes") else "") + '</li>' for a in lista)
        secoes.append(f'<section class="bloco area-autores"{estilo_area(area)}><h2>{esc(AREA_NOME[area])}</h2><ul class="lista-autores">{itens}</ul></section>')
    corpo = ('<article class="folha leitura autores-indice"><header class="folha-cabeca"><h1>Autores</h1>'
             '<p>Os autores da lista de referências, pela área em que a tese os mobiliza. O número ao lado de cada nome conta os trechos em que a tese cita o autor com nome e ano. Nos Fundamentos e na Dogmática o número mede outra coisa. Ali ele conta cada vez que o sobrenome aparece na seção, no texto e nas notas.</p></header>'
             + "".join(secoes) + "</article>")
    jsonld = {"@context": "https://schema.org", "@type": "CollectionPage", "url": BASE + "/autores/", "name": "Autores · Lex Plataformae"}
    (raiz / "index.html").write_text(pagina("Autores citados, por área · Lex Plataformae", "Os autores que a tese cita, por área, com os trechos em que aparecem.",
                                            corpo, "../", "autores/", jsonld, camada="ciencia", superficie="../"), encoding="utf-8")


def gerar_referencias():
    """A lista de referências da tese, como está, com a área e as citações de cada entrada. As ampliações do site ficam à parte, com data."""
    prefixo = "../"
    cont = {}
    for c in citacoes_do_corpus():
        cont[c["entrada"]] = cont.get(c["entrada"], 0) + 1
    autores = autores_pessoas()
    itens = []
    for e in referencias():
        autor = autores.get(e["chave"]) if e["pessoa"] else None
        destino = ""
        if autor and autor.get("proprio"):
            destino = f'<a href="{prefixo}autor/">Sobre o autor</a>'
        elif autor:
            destino = f'<a href="{prefixo}autores/{autor["slug"]}/">Página do autor</a>'
        n = cont.get(e["id"], 0)
        copias = " ".join(dict.fromkeys(link_copia(u) for u in re.findall(r'https?://[^\s<>"]+?(?=\.?(?:\s|<|$))', re.sub(r"<[^>]+>", " ", e["html"])) if link_copia(u)))
        meta = f'{chip_area(e["area"])} ' + (f'<span class="vezes">{n} {"citação" if n == 1 else "citações"}</span> ' if n else "") + f'{destino}' + (f' {copias}' if copias else "")
        itens.append(f'<li id="{e["id"]}"{estilo_area(e["area"])}><p class="entrada">{html_do_corpus(e["html"], "referencias", prefixo)}</p><p class="meta-ref">{meta}</p></li>')
    corpo = ('<article class="folha leitura referencias"><header class="folha-cabeca"><h1>Referências</h1>'
             f'<p>A lista de referências da tese, na ordem e na forma em que está no <a href="{prefixo}tese/referencias/">texto integral</a>, '
             'com a área de cada entrada e o número de vezes em que o texto a cita.</p></header>'
             f'<section class="bloco"><h2>A lista da tese</h2><ol class="lista-referencias">{"".join(itens)}</ol></section>'
             f'<section class="bloco acrescimo" id="copias-arquivadas" data-arq="acréscimo posterior · {DATA_ACERVO}"><h2>Cópias arquivadas</h2>'
             f'<p>Endereço da web some ou muda de conteúdo com o tempo. Por isso, desde {DATA_ACERVO}, cada entrada com endereço traz o link da cópia que o Internet Archive guarda, a mais próxima da data de acesso, e a data dessa cópia. '
             'Quando a cópia é posterior ao acesso, ela mostra a página como estava naquele dia. Quando a página mudou de endereço, a entrada traz também o endereço atual, e a cópia é a do endereço novo. '
             'O site não hospeda essas páginas, porque são de terceiros, e guarda só o caminho até a cópia. O texto das leis que a tese cita sem transcrever está na <a href="' + prefixo + 'legislacao/">Legislação</a>.</p></section>'
             f'<section class="bloco" id="ampliacoes"><h2>Ampliações</h2><p>O que o site acrescentar à teoria depois da tese entra aqui, com data e marca de acréscimo posterior.</p><ul class="partes-curtas"><li><a href="{prefixo}alem-do-consumo/#o-que-e">Objeto Imaterial de Fruição Governada (OIFG), 15/11/2026. Fontes, o Código Civil e a doutrina dos bens digitais de Zampier Lacerda, já presente na lista da tese.</a></li>' + (f'<li><a href="{prefixo}saida-responsavel/#nota">Autometria, a régua das escolhas do fornecedor, e saída responsável, 24/11/2026. Fontes, o art. 473 do Código Civil e o art. 51, XI, do CDC, além das passagens da tese que a página indica.</a></li>' if SAIDA_RESP else '') + '</ul></section>'
             "</article>")
    jsonld = {"@context": "https://schema.org", "@type": "WebPage", "url": BASE + "/referencias/", "name": "Referências · Lex Plataformae",
              "isBasedOn": {"@type": "Thesis", "@id": BASE + "/#tese", "name": TITULO_TESE}}
    pasta = SAIDA / "referencias"
    pasta.mkdir(exist_ok=True)
    (pasta / "index.html").write_text(pagina("Referências bibliográficas · Lex Plataformae", "A lista de referências da tese, com a área de cada entrada e as citações.",
                                             corpo, prefixo, "referencias/", jsonld, camada="ciencia", superficie=prefixo), encoding="utf-8")


def gerar_objeto_instrumentos():
    """O movimento metodológico da tese entre objeto e instrumentos, em Ciência. O objeto sem cor, as lentes na cor de cada área,
    a qualificação no vermelho do Direito e os conceitos da tese no azul Klein."""
    prefixo = "../"
    cap = POR_NUMERO.get("2")
    if not cap:
        return
    trechos = "".join(citado(par, cap, prefixo) for inicio in ("Para manter controlável", "Quando um conceito é mobilizado")
                      for par in [paragrafo_por_inicio(cap, inicio)] if par)
    onde = {}
    for parte in PERCURSO:
        for b in parte["blocos"]:
            if b["tipo"] == "termo":
                onde.setdefault(b["arg"], parte)
    def termo_link(nome, classe=""):
        parte = onde.get(nome)
        alvo = f'{prefixo}caminho/{parte["slug"]}/#termo-{slug_derivado(nome)}' if parte else None
        rotulo = f'<span class="{classe}">{esc(nome)}</span>' if classe else esc(nome)
        return f'<li><a href="{alvo}">{rotulo}</a></li>' if alvo else f"<li>{rotulo}</li>"
    autores = [a for a in autores_pessoas().values() if not a.get("proprio")]
    cont = {}
    for c in citacoes_do_corpus():
        if c["pessoa"]:
            cont[c["chave"]] = cont.get(c["chave"], 0) + 1
    def autores_da_area(area, limite=12):
        lista = sorted((a for a in autores if a["area"] == area), key=lambda a: -cont.get(a["chave"], 0))[:limite]
        return "".join(f'<li><a href="{prefixo}autores/{a["slug"]}/">{esc(a["nome"])}</a></li>' for a in lista)
    lentes = []
    for area in ("tecnica", "economia", "antropologia", "semiotica", "poder"):
        termos = sorted(t for t, ar in AREA_TERMO.items() if ar == area)
        lentes.append(f'<section class="lente"{estilo_area(area)}><h3>{esc(AREA_NOME[area])}</h3>'
                      f'<p class="rotulo-ext rotulo-dado">Instrumentos no caminho</p><ul class="termos-lista">{"".join(termo_link(t) for t in termos)}</ul>'
                      f'<p class="rotulo-ext rotulo-dado">Autores</p><ul class="autores-lista">{autores_da_area(area)}</ul></section>')
    juridicos = sorted(t for t, ar in AREA_TERMO.items() if ar == "direito")
    nove = "".join(f'<li><a class="chapado" href="{prefixo}conceitos/{c["id"]}/">{nome_html(c)}</a></li>' for c in [EIXO] + em_ordem([x for x in conceitos_do_atlas() if x is not EIXO]))
    dez = "".join(f'<li><a href="{prefixo}{caminho_derivado(t)}"><span class="nome-derivado">{esc(t)}</span></a></li>' for t in sorted(DERIVADOS))
    corpo = (
        '<article class="folha leitura objeto-instrumentos">'
        '<header class="folha-cabeca"><h1>Objeto e instrumentos</h1>'
        '<p class="abertura-pagina">O que a pesquisa estuda e como chega às conclusões, em uma página. O ponto de partida é o regime da plataforma observado dentro de um jogo, '
        'e cada área do conhecimento ajuda a ler o que se vê ali, antes da qualificação jurídica.</p>' + ROTULO_LITERAL + trechos + '</header>'
        '<div class="movimento-geral" aria-label="O movimento">'
        f'<div{estilo_area("laboratorio")}><small>Objeto</small><b>O regime da plataforma, visto no laboratório</b></div>'
        '<div style="--area:var(--a-economia)"><small>Lente</small><b>A área que o lê</b></div>'
        f'<div{estilo_area("direito")}><small>Qualificação</small><b>A categoria jurídica</b></div>'
        '<div style="--area:var(--tese-linha)"><small>Conceito</small><b>O nome que o regime dá ao fenômeno</b></div></div>'
        f'<section class="bloco etapa"{estilo_area("laboratorio")}><h2>O objeto</h2>'
        f'<p>O laboratório de origem e as famílias de plataforma estão em <a href="{prefixo}plataformas/">Plataformas</a>. '
        f'Um termo vem do próprio jogo. Nerf é como os jogadores chamam a mudança que enfraquece um personagem, uma habilidade ou um item.</p><ul class="termos-lista">{termo_link("Nerf")}</ul>'
        f'<p class="rotulo-ext">Fontes do laboratório</p><ul class="autores-lista">{autores_da_area("laboratorio", 8)}</ul></section>'
        f'<section class="bloco etapa"><h2>As lentes</h2><div class="lentes">{"".join(lentes)}</div></section>'
        f'<section class="bloco etapa"{estilo_area("direito")}><h2>A qualificação</h2><p class="rotulo-ext">Categorias jurídicas no caminho</p>'
        f'<ul class="termos-lista">{"".join(termo_link(t) for t in juridicos)}</ul><p class="rotulo-ext">Autores</p><ul class="autores-lista">{autores_da_area("direito", 16)}</ul></section>'
        '<section class="bloco etapa tese-etapa"><h2>A tese</h2><p class="rotulo-ext">Os nove conceitos</p>'
        f'<ul class="conceitos-lista">{nove}</ul><p class="rotulo-ext">Os dez conceitos derivados</p><ul class="termos-lista">{dez}</ul></section>'
        "</article>")
    jsonld = {"@context": "https://schema.org", "@type": "WebPage", "url": BASE + "/objeto-e-instrumentos/", "name": "Objeto e instrumentos · Lex Plataformae",
              "isBasedOn": {"@type": "Thesis", "@id": BASE + "/#tese", "name": TITULO_TESE}}
    pasta = SAIDA / "objeto-e-instrumentos"
    pasta.mkdir(exist_ok=True)
    (pasta / "index.html").write_text(pagina("Objeto e instrumentos · Lex Plataformae", "O movimento da tese entre o objeto e as lentes de outras áreas, até a qualificação jurídica e os conceitos da tese.",
                                             corpo, prefixo, "objeto-e-instrumentos/", jsonld, camada="ciencia", superficie=prefixo), encoding="utf-8")


# Dogmática. Os capítulos 5 e 6, pela abertura de cada um. A do capítulo 5 nomeia autores e a função de cada um, como as dos capítulos 3 e 4.
DOGMATICA = ["5", "6"]
AUTORES_5 = [
    ("Rizzatto Nunes", r"\bNunes\b", "NUNES"), ("Karl Larenz", r"\bLarenz\b", "LARENZ"),
    ("Tercio Sampaio Ferraz Jr.", r"\bFerraz\b", "FERRAZ JR."), ("Humberto Ávila", r"\bÁvila\b", "ÁVILA"),
    ("Claudia Lima Marques", r"\bMarques\b", "MARQUES"), ("Ricardo Morishita Wada", r"\bWada\b", "WADA"),
    ("Miguel Reale", r"\bReale\b", "REALE"), ("Roberto Mangabeira Unger", r"\bUnger\b", "UNGER"),
]
ORDEM_DIPLOMAS = ["Código de Defesa do Consumidor", "Constituição Federal", "Código Civil", "Código de Processo Civil"]


def gerar_dogmatica():
    if not all(n in POR_NUMERO for n in DOGMATICA + ["2.2"]):
        return
    prefixo = "../"
    por_secao = conceitos_por_secao()
    base = paragrafo_por_inicio(POR_NUMERO["2.2"], "A base normativa mobilizada")
    blocos_cap, mencionados = [], []
    for num in DOGMATICA:
        cap = POR_NUMERO[num]
        partes = []
        for i, par in enumerate(paragrafos(cap)):
            t = _plano(par["bloco"]["html"])
            autores = autores_no_trecho(t, AUTORES_5)
            mencionados += [nome for nome, _, _ in autores]
            nomeados = nomeados_html(termos_em(t), prefixo)
            if autores:
                partes.append(f'<article class="eixo" id="eixo-{num}-{i + 1}" data-arq="abertura do capítulo {num} · texto literal e contagem mecânica">'
                              f'<h3>{esc(" · ".join(nome for nome, _, _ in autores))}</h3>{citado(par, cap, prefixo)}'
                              f'<dl class="autores">{"".join(html_autor(nome, padrao, chave, prefixo) for nome, padrao, chave in autores)}</dl>{nomeados}</article>')
            else:
                partes.append(f'<div class="paragrafo-anotado">{citado(par, cap, prefixo)}{nomeados}</div>')
        nota = ("Autores da abertura do capítulo 5 citados ao menos duas vezes na seção, pela contagem do sobrenome, fichas do site que apontam a seção "
                "como lugar do conceito e dispositivos citados com o nome da lei.")
        blocos_cap.append(
            f'<section class="bloco capitulo-fund" id="cap-{num}" aria-labelledby="titulo-cap-{num}">'
            f'<p class="sobrelinha">Capítulo {num} · p. {cap["pagina_inicio"]} a {cap["pagina_fim"]}</p>'
            f'<h2 id="titulo-cap-{num}"><a href="{prefixo}tese/{cap["slug"]}/">{esc(cap["titulo"])}</a></h2>'
            f'<div class="eixos">{"".join(partes)}</div>'
            + lista_secoes(num, prefixo, por_secao, AUTORES_5, nota, dispositivos_da_secao_html)
            + "</section>")
    # Índice dos dispositivos, em toda a tese.
    indice = dispositivos()["indice"]
    leis = sorted(indice, key=lambda l: (ORDEM_DIPLOMAS.index(l) if l in ORDEM_DIPLOMAS else len(ORDEM_DIPLOMAS), l))
    grupos = []
    for lei in leis:
        linhas = []
        for (numero, det, rotulo), secs in sorted(indice[lei].items(), key=lambda x: (x[0][0], x[0][1])):
            onde = ", ".join(f'<a href="{prefixo}tese/{slug}/">{esc(POR_SLUG[slug]["n"] or POR_SLUG[slug]["titulo"].capitalize())}</a>'
                             + (f' <span class="vezes">{n}×</span>' if n > 1 else "")
                             for slug, n in sorted(secs.items(), key=lambda x: SECOES.index(POR_SLUG[x[0]])))
            linhas.append(f'<li><span class="artigo">{esc(rotulo)}</span> <span class="onde">{onde}</span></li>')
        grupos.append(f'<div class="lei"><h3>{esc(lei)}</h3><ul class="artigos">{"".join(linhas)}</ul></div>')
    total = sum(n for lei in indice.values() for secs in lei.values() for n in secs.values())
    disp = (f'<section class="bloco dispositivos" id="dispositivos" data-arq="extração mecânica · artigo e lei na mesma frase">'
            f'<h2>Dispositivos citados</h2><p class="nota-camada">Os artigos que a tese cita com o nome da lei na mesma frase, em toda a tese, com as seções em que aparecem. '
            f'São {total} remissões a artigo. As remissões sem o nome da lei ficam de fora.</p>{"".join(grupos)}</section>')
    indice_cap = "".join(f'<li><a href="#cap-{n}">Capítulo {n} · {esc(POR_NUMERO[n]["titulo"])}</a></li>' for n in DOGMATICA) + '<li><a href="#dispositivos">Dispositivos citados</a></li>'
    corpo = (
        '<article class="folha leitura fundamentos dogmatica">'
        '<header class="folha-cabeca"><p class="sobrelinha">Capítulos 5 e 6 da tese</p><h1>Dogmática</h1>'
        + f'<p class="abertura-pagina">A página segue a abertura de cada capítulo, em texto literal. Os autores que a abertura do capítulo 5 nomeia aparecem com as seções que os citam e com as obras da lista de referências. Os conceitos de cada trecho levam ao <a href="{prefixo}conceitos/">vocabulário</a>.</p>'
        + (citado(base, POR_NUMERO["2.2"], prefixo) if base else "")
        + f'<nav class="indice-roteiro" aria-label="Partes da página"><ol>{indice_cap}</ol></nav></header>'
        + "".join(blocos_cap) + disp + "</article>")
    desc = "Os capítulos 5 e 6 da tese, pela abertura de cada um, com os autores declarados, os conceitos de cada trecho e o índice dos dispositivos legais citados."
    jsonld = {"@context": "https://schema.org", "@type": "WebPage", "name": "Dogmática · Lex Plataformae", "inLanguage": "pt-BR",
              "url": BASE + "/dogmatica/", "isBasedOn": {"@type": "Thesis", "@id": BASE + "/#tese", "name": TITULO_TESE},
              "mentions": [{"@type": "Person", "name": NOME_EXIBIDO.get(nome, nome)} for nome in dict.fromkeys(mencionados)]
              + [{"@type": "Legislation", "name": lei} for lei in leis]}
    pasta = SAIDA / "dogmatica"
    pasta.mkdir(exist_ok=True)
    (pasta / "index.html").write_text(pagina("Dogmática jurídica · Lex Plataformae", desc, corpo, prefixo, "dogmatica/", jsonld, camada="ciencia", superficie=prefixo), encoding="utf-8")


_NOMEACOES = {}


def nomeacoes():
    """Para cada conceito, as páginas das camadas em que a tese o nomeia, com a contagem mecânica."""
    if _NOMEACOES:
        return _NOMEACOES

    def anota(contagem, camada, rotulo, caminho, detalhe=None):
        for cid, n in contagem.items():
            _NOMEACOES.setdefault(cid, {}).setdefault(camada, []).append((rotulo, caminho, detalhe or f"{n}×"))

    d = diretrizes()
    if d:
        por_conceito = {}
        for n, ordinal, blocos in d["itens"]:
            for cid in termos_em(texto_de(blocos)):
                por_conceito.setdefault(cid, []).append(ordinal)
        for cid, ordinais in por_conceito.items():
            detalhe = (", ".join(ordinais[:-1]) + " e " + ordinais[-1] if len(ordinais) > 1 else ordinais[0]) + (" diretrizes" if len(ordinais) > 1 else " diretriz")
            anota({cid: 1}, "Roteiro", "Diretrizes de controle de arquitetura e governança", "roteiro/diretrizes/", detalhe)
    if POR_NUMERO.get("7.1.4"):
        anota(termos_em(texto_de(POR_NUMERO["7.1.4"]["blocos"])), "Roteiro", "Cidadania digital e limites ao poder privado", "roteiro/limites/")
    for num, slug in FAMILIAS:
        if num in POR_NUMERO:
            blocos = POR_NUMERO[num]["blocos"] + (POR_NUMERO["7.2.7.1"]["blocos"] if num == "7.2.7" and "7.2.7.1" in POR_NUMERO else [])
            anota(termos_em(texto_de(blocos)), "Laboratório", POR_NUMERO[num]["titulo"], f"plataformas/{slug}/")
    for num, slug in DESDOBRAMENTOS:
        if num in POR_NUMERO:
            anota(termos_em(texto_de(POR_NUMERO[num]["blocos"])), "Laboratório", POR_NUMERO[num]["titulo"], f"plataformas/{slug}/")
    return _NOMEACOES


def usos_por_secao():
    """Para cada seção da tese, as páginas das camadas que trazem o seu texto ou se ancoram nela."""
    usos = {}

    def junta(num, camada, rotulo, caminho):
        if num in POR_NUMERO:
            lista = usos.setdefault(POR_NUMERO[num]["slug"], [])
            if (camada, rotulo, caminho) not in lista:
                lista.append((camada, rotulo, caminho))

    junta("1", "A tese", "O plano da tese", "tese/#plano")
    junta("2", "Método", "Abertura do capítulo e objeto e instrumentos", "metodo/")
    junta("2", "Fundamentos", "O uso não exegético dos conceitos", "fundamentos/")
    for num in METODO:
        junta(num, "Método", "O protocolo", f"metodo/#m{num.replace('.', '-')}")
    junta("2.2", "Dogmática", "A base normativa", "dogmatica/")
    for cap in DOGMATICA:
        junta(cap, "Dogmática", f"Abertura do capítulo {cap}", f"dogmatica/#cap-{cap}")
        for sec in SECOES:
            if (sec["n"] or "").startswith(cap + "."):
                junta(sec["n"], "Dogmática", f"Seções do capítulo {cap}", f"dogmatica/#cap-{cap}")
    for slug in dispositivos()["secao"]:
        if POR_SLUG[slug]["n"]:
            junta(POR_SLUG[slug]["n"], "Dogmática", "Dispositivos citados", "dogmatica/#dispositivos")
    for cap in EIXOS:
        junta(cap, "Fundamentos", f"Abertura do capítulo {cap}", f"fundamentos/#cap-{cap}")
        for sec in SECOES:
            if (sec["n"] or "").startswith(cap + "."):
                junta(sec["n"], "Fundamentos", f"Seções do capítulo {cap}", f"fundamentos/#cap-{cap}")
    junta("1", "Laboratório", "O laboratório de origem", "plataformas/#origem")
    junta("2.6", "Epígrafes", "As nove epígrafes", "epigrafes/")
    junta("5.1.2.3", "Roteiro", "O portão de entrada", "roteiro/#isto-e-um-objeto-imaterial-de-consumo")
    junta("7.1", "Roteiro", "Partes do Roteiro", "roteiro/")
    junta("7.1.1", "Roteiro", "Por que a ordem importa", "roteiro/")
    for letra, (num, _) in ROTEIRO_MAPA.items():
        if num:
            junta(num, "Roteiro", f"Bloco {letra} do enquadramento", f"roteiro/#{letra}")
    junta("7.1.2", "Roteiro", "Os onze blocos de enquadramento", "roteiro/")
    junta("7.1", "Roteiro", "Parâmetros", "roteiro/parametros/")
    junta("7.1.1", "Roteiro", "Parâmetros", "roteiro/parametros/")
    for letra, (num, _) in ROTEIRO_MAPA.items():
        if num:
            junta(num, "Roteiro", "Parâmetros", f"roteiro/parametros/#parametro-{letra}")
    junta("7.1.3", "Roteiro", "As dez diretrizes de controle", "roteiro/diretrizes/")
    junta("7.1.4", "Roteiro", "Cidadania digital e limites", "roteiro/limites/")
    junta("7", "Laboratório", "O teste", "plataformas/")
    junta("7.2", "Laboratório", "A sequência de cada família", "plataformas/")
    for num, slug in FAMILIAS:
        if num in POR_NUMERO:
            junta(num, "Laboratório", "Família de plataforma", f"plataformas/{slug}/")
    junta("7.2.7.1", "Laboratório", "Subcaso da administração de confiança", "plataformas/administracao-de-confianca/#quando-o-rumor-entra-no-fornecimento")
    for num, slug in DESDOBRAMENTOS:
        junta(num, "Laboratório", "Desdobramento da tipologia", f"plataformas/{slug}/")
    junta("7.3", "Laboratório", "O que as famílias mostram", "plataformas/")
    for num in LABORATORIO_ORIGEM:
        junta(num, "Laboratório", "O laboratório de origem", "plataformas/#origem")
    for p in D["percursos"].values():
        alvo = destino_pagina(p["trecho"]["ref"], "", p["trecho"]["texto"])
        m = re.match(r"tese/([^/]+)/", alvo or "")
        if m:
            sec = next((s for s in SECOES if s["slug"] == m.group(1)), None)
            if sec and sec["n"]:
                junta(sec["n"], "Atlas", "Três leituras da tese", "conceitos/#leituras-titulo")
    return usos


def gerar_estilo():
    modelo = (RAIZ / "prototipo" / "modelo.html").read_text(encoding="utf-8")
    css = re.search(r"<style>(.*?)</style>", modelo, re.S).group(1)
    fontes = """@font-face { font-family: "Archivo"; font-style: normal; font-display: swap; font-weight: 100 900; font-stretch: 62% 125%; src: url(fontes/archivo-latin-wdth-normal.woff2) format("woff2"); }
@font-face { font-family: "Newsreader"; font-style: normal; font-display: swap; font-weight: 200 800; src: url(fontes/newsreader-latin-opsz-normal.woff2) format("woff2"); }
@font-face { font-family: "Newsreader"; font-style: italic; font-display: swap; font-weight: 200 800; src: url(fontes/newsreader-latin-opsz-italic.woff2) format("woff2"); }
@font-face { font-family: "IBM Plex Mono"; font-style: normal; font-display: swap; font-weight: 400; src: url(fontes/ibm-plex-mono-latin-400-normal.woff2) format("woff2"); }
@font-face { font-family: "IBM Plex Mono"; font-style: normal; font-display: swap; font-weight: 500; src: url(fontes/ibm-plex-mono-latin-500-normal.woff2) format("woff2"); }
/* Fontes sob a SIL Open Font License 1.1. Licenças em assets/fontes. */
html { -webkit-text-size-adjust: 100%; }
body { margin: 0; }
img { max-width: 100%; }
"""
    extra = (RAIZ / "site" / "extra.css").read_text(encoding="utf-8")
    # As cores vêm de estrutura/cores.json, por ferramentas/cores/gerar_css.py, e entram por último.
    extra += "\n" + (RAIZ / "site" / "cores.css").read_text(encoding="utf-8")
    assets = SAIDA / "assets"
    (assets / "fontes").mkdir(parents=True, exist_ok=True)
    # O degrau Despir vale também sem JavaScript. body.desnudo passa a casar ainda com o terceiro degrau marcado.
    estilo = (fontes + css + "\n" + extra).replace("body.desnudo", ":is(body.desnudo, body:has(#nivel-2:checked))")
    (assets / "estilo.css").write_text(estilo, encoding="utf-8")
    for arq in (RAIZ / "ferramentas" / "fontes").iterdir():
        shutil.copy(arq, assets / "fontes" / arq.name)
    shutil.copy(RAIZ / "site" / "atlas.js", assets / "atlas.js")
    (assets / "quadros").mkdir(parents=True, exist_ok=True)
    for q in sorted((RAIZ / "site" / "quadros").glob("*.webp")):
        shutil.copy(q, assets / "quadros" / q.name)
    if ILUSTRACOES_DIR.exists():
        (assets / "ilustracoes").mkdir(exist_ok=True)
        for arq in ILUSTRACOES_DIR.iterdir():
            if arq.suffix in EXTENSOES:
                shutil.copy(arq, assets / "ilustracoes" / arq.name)
    if (RAIZ / "site" / "cartoes").exists():
        (assets / "cartoes").mkdir(exist_ok=True)
        for arq in (RAIZ / "site" / "cartoes").glob("*.png"):
            shutil.copy(arq, assets / "cartoes" / arq.name)
        # Cartões das traduções, inglesa e, desde 07/12/2026, hispânica.
        for lingua in ("en", "es"):
            if (RAIZ / "site" / "cartoes" / lingua).exists():
                (assets / "cartoes" / lingua).mkdir(exist_ok=True)
                for arq in (RAIZ / "site" / "cartoes" / lingua).glob("*.png"):
                    shutil.copy(arq, assets / "cartoes" / lingua / arq.name)


def gerar_auxiliares():
    (SAIDA / "CNAME").write_text("lexplataformae.com.br\n", encoding="utf-8")
    (SAIDA / ".nojekyll").write_text("", encoding="utf-8")
    # O favicon e o ícone de tela inicial, com o símbolo do autor, na raiz do site. Saem de ferramentas/simbolo.py. 03/12/2026.
    for nome in ("favicon.ico", "favicon.svg", "apple-touch-icon.png"):
        if (RAIZ / "site" / "simbolo" / nome).exists():
            shutil.copy(RAIZ / "site" / "simbolo" / nome, SAIDA / nome)
    # Chave do IndexNow, que avisa o Bing (e quem usa o índice dele) de cada página mudada. A ação pages.yml manda
    # a lista depois de publicar. 13/12/2026.
    (SAIDA / f"{INDEXNOW_CHAVE}.txt").write_text(INDEXNOW_CHAVE, encoding="utf-8")
    (SAIDA / "robots.txt").write_text(
        "# O conteúdo deste site é para ser lido por pessoas, buscadores e modelos de IA.\n"
        # Os relatos do mural ficam fora dos buscadores, por ordem do autor de 13/12/2026. Cada grupo repete a regra,
        # porque o robô que acha o próprio nome lê só o grupo dele.
        "# Os relatos do mural ficam fora dos buscadores. A página do mural se indexa.\n"
        "User-agent: *\nAllow: /\nDisallow: /mural/relatos.txt\n\n"
        + "".join(f"User-agent: {b}\nAllow: /\nDisallow: /mural/relatos.txt\n\n" for b in ("GPTBot", "ClaudeBot", "Claude-Web", "anthropic-ai", "Google-Extended", "CCBot", "PerplexityBot", "Applebot-Extended"))
        + f"Sitemap: {BASE}/sitemap.xml\n", encoding="utf-8")
    urls = [BASE + "/conceitos/", BASE + "/doutrina/"] + [f'{BASE}/doutrina/{c["slug"]}/' for c in CURSO] + [BASE + "/instrumentos/", BASE + "/", BASE + "/caminho/", BASE + "/direitos/", BASE + "/problemas/", BASE + "/do-fato-ao-pedido/", BASE + "/epigrafes/"] + ([BASE + "/como-reclamar/"] if COMO_RECLAMAR else []) + ([BASE + "/alem-do-consumo/"] if ALEM else []) + ([BASE + "/saida-responsavel/", BASE + "/conceitos/autometria/"] if SAIDA_RESP else []) + [BASE + "/regime/"] + ([BASE + "/aviso/"] if AVISO else []) + ([BASE + "/casos/"] + [f'{BASE}/casos/{c["meta"]["slug"]}/' for c in CASOS] if CASOS_CAPA else []) + ([BASE + "/siga/"] + [f"{BASE}/siga/{x}/" for x in SIGA] if SIGA else []) + ([BASE + "/linguagem-geometrica/"] if (SAIDA / "linguagem-geometrica").exists() else []) + [f"{BASE}/problemas/{s}/" for s in PROBLEMAS] + [f'{BASE}/caminho/{parte["slug"]}/' for parte in PERCURSO] + [url_conceito(c["id"]) for c in D["conceitos"]] + [BASE + "/tese/"] + [f'{BASE}/tese/{x["slug"]}/' for x in SECOES] + [f"{BASE}/direitos/{l}/" for l in LETRAS_DIREITOS] + [f"{BASE}/doutrina/{x}/2/" for x in CURSO_EM_DUAS] + [f"{BASE}/roteiro/{l}/" for l in "abcdefghijk" if (SAIDA / "roteiro" / l).exists()] + [BASE + "/roteiro/", BASE + "/roteiro/parametros/", BASE + "/roteiro/diretrizes/", BASE + "/roteiro/limites/", BASE + "/plataformas/", BASE + "/fundamentos/", BASE + "/metodo/", BASE + "/dogmatica/", BASE + "/legislacao/", BASE + "/autores/", BASE + "/referencias/", BASE + "/objeto-e-instrumentos/", BASE + "/autor/"] + [f'{BASE}/autores/{a["slug"]}/' for a in autores_pessoas().values() if not a.get("proprio")] + [f"{BASE}/plataformas/{slug}/" for _, slug in FAMILIAS + DESDOBRAMENTOS] + [f"{BASE}/{c}" for c in paginas_derivadas() if f"{BASE}/{c}" not in [url_conceito(x["id"]) for x in D["conceitos"]]] + OBRAS_URLS
    urls += [BASE + "/quem-investiga/"] + [f"{BASE}/quem-investiga/{i}/" for i in INVESTIGADORES]
    urls += gerar_projeto.urls(sys.modules[__name__])
    urls += gerar_ciencia.urls(sys.modules[__name__])
    urls += gerar_para_levar.urls(sys.modules[__name__])
    urls += gerar_demonstracao.urls(sys.modules[__name__])
    urls += gerar_observatorio.urls(sys.modules[__name__])
    urls += gerar_colunas.urls(sys.modules[__name__])
    (SAIDA / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
    linhas = [
        "# Lex Plataformae",
        "",
        "> Atlas do regime jurídico do Objeto Imaterial de Consumo (OIC) sob a Lex Plataformae, a partir da tese de doutorado "
        "de Victor Luiz Pereira de Andrade (Victor L. P. Andrade), UNESP, Franca, 2026. A tese foi aprovada por unanimidade, com distinção e "
        "recomendação de publicação, conforme a ata da defesa, de 30/03/2026. Toda citação do site é transcrição literal "
        "da tese, com a página indicada. Acréscimos posteriores à tese são marcados e datados. Pesquisa realizada com apoio da CAPES, Código de Financiamento 001.",
        "",
        "Os nove conceitos se articulam no regime do OIC. Nas palavras da tese, " + "“" + (lambda q: q["texto"] if q else "")(next((q for q in (campo(EIXO, "Como integra os demais") or {"citacoes": []})["citacoes"] if q["ref"] == "p. 719"), None)) + "” (p. 719)",
        "",
        "## Caminho",
        "",
        "A primeira vista do site conta a tese inteira a partir da compra de uma skin, em linguagem simples, com os trechos literais da tese por baixo de cada bloco.",
        "",
    ] + [f"- [{parte['titulo']}]({BASE}/caminho/{parte['slug']}/): {parte['resumo']}" for parte in PERCURSO] + [
        "",
        "## Seus direitos",
        "",
        f"- [Seus direitos]({BASE}/direitos/): o que a plataforma deve e o que o consumidor pode pedir, em linguagem simples, uma situação por bloco, com os trechos literais da tese por baixo.",
    ] + [f"- [{DIREITOS[l]['titulo']}]({BASE}/direitos/#{l})" for l in LETRAS_DIREITOS] + [
        "",
        "## Epígrafes musicais",
        "",
        f"- [Por que nove canções?]({BASE}/epigrafes/): o método das epígrafes, pela seção 2.6 da tese, com a função de cada uma e o que cada canção anuncia. Só no modo Ciência.",
        "",
        "## Por problema",
        "",
        f"- [{TITULO_PROBLEMAS}]({BASE}/problemas/): problemas comuns de quem compra itens, contas e acessos digitais, cada um com os blocos do percurso e os direitos que se aplicam.",
        f"- [Do fato ao pedido]({BASE}/do-fato-ao-pedido/): os mesmos problemas lidos por quem opera o Direito, cada um levado às situações do regime e aos capítulos da Doutrina.",
    ] + [f"- [{p['titulo']}]({BASE}/problemas/{p['slug']}/)" for p in PROBLEMAS.values()] + [
        "",
        "## Conceitos",
        "",
    ]
    for c in [EIXO] + em_ordem([x for x in conceitos_do_atlas() if x is not EIXO]):
        can = canonica(c)
        linhas.append(f"- [{c['nome']}]({url_conceito(c['id'])}): {can['texto']} ({can['ref']})")
    # Ampliações posteriores à tese, que até 24/11/2026 não apareciam no llms.txt. Revisão integral de 24/11/2026.
    linhas += ["", "## Ampliações posteriores à tese", "", "Acréscimos feitos depois da defesa, marcados e datados no site. Não estão no texto da tese de 2026."]
    if ALEM:
        linhas.append(f"- [{ALEM['titulo']}]({BASE}/alem-do-consumo/): o Objeto Imaterial de Fruição Governada (OIFG), gênero civil de que o OIC é a espécie consumerista, para quem depende de uma plataforma sem ser consumidor. Acréscimo de 15/11/2026.")
    if SAIDA_RESP:
        linhas.append(f"- [{SAIDA_RESP['titulo']}]({BASE}/saida-responsavel/): a autometria, critério pelo qual os deveres do fornecedor se medem pelas escolhas que ele mesmo fez, com a régua da vinculação contratual e a da vinculação material no encerramento do serviço. Acréscimo de 24/11/2026.")
    if AVISO:
        linhas.append(f"- [{AVISO['titulo']}]({BASE}/aviso/): o estado da teoria, tese de doutorado em Direito defendida na UNESP em 30/03/2026, aprovada por unanimidade, com distinção e recomendação de publicação, e ainda não aplicada plenamente pelos tribunais, com os requisitos de incidência do OIC, a preferência pela tutela coletiva e o papel do Ministério Público e do Procon. Acréscimo de 29/11/2026.")
    if CASOS_CAPA:
        linhas.append(f"- [Casos comentados]({BASE}/casos/): notícias sobre plataformas e aparelhos conectados, com o fato confirmado separado da versão que circula e a leitura pelo direito brasileiro. Seção de 25/11/2026.")
        linhas += [f"  - [{c['titulo']}]({BASE}/casos/{c['meta']['slug']}/): {c['meta'].get('resumo', '')} Caso de {_data_curta(c['meta']['data'])}." for c in CASOS]
        linhas.append(f"- [{INVESTIGA['titulo']}]({BASE}/quem-investiga/): pessoas que publicam denúncias sobre aplicativos e o caso em que cada denúncia foi examinada, sempre como hipótese até confirmação. Acréscimo de 16/12/2026.")
    if COMO_RECLAMAR:
        linhas.append(f"- [{COMO_RECLAMAR['titulo']}]({BASE}/como-reclamar/): Procon, consumidor.gov.br, Juizado e prazos, com o texto das leis. Acréscimo de 08/11/2026.")
    if SIGA:
        linhas.append(f"- [Qual destas é a sua história?]({BASE}/siga/): caminhos por objeto de cada família de plataforma, com casos documentados depois da tese. Acréscimo de 17/11/2026, com o caminho do selo de verificado acrescentado em 03/12/2026.")
    linhas += ["", "## Obras anteriores à tese", "", "Integradas na íntegra em 18/12/2026, em edição revista de 19/12/2026, ligadas à tese e aos casos.",
               f"- [As três obras]({BASE}/obras/): a genealogia entre a monografia, a dissertação e a tese.",
               f"- [Indicações de procedência]({BASE}/monografia/): monografia de graduação, UNESP, 2018. Origem da titularidade líquida e da microrregulação privada.",
               f"- [A constitucionalização da P.I.]({BASE}/dissertacao/): dissertação de mestrado, UNESP, 2021, sobre o art. 5º, XXIX, da Constituição. Origem da cláusula finalística e da garantia institucional."]
    linhas += [f"- [{x['nome']}]({BASE}/conceitos/{x['id']}/): conceito de {gerar_obras.OBRAS[x['obra']]['curto']}." for x in gerar_obras.FICHAS]
    linhas += ["", "## Conceitos complementares e instrumentais", "", f"- [Conceitos por área]({BASE}/instrumentos/): índice dos termos do percurso, com links para as explicações em contexto. Instrumentos e categorias jurídicas por área, derivados e vocabulário do objeto em grupos próprios."]
    linhas += ["", "## Conceitos derivados", "", "Dez conceitos que a tese nomeia ao lado dos nove, cada um com página própria na voz do site. Os trechos literais que os sustentam ficam à vista no modo Ciência."]
    linhas += [f"- [{t}]({BASE}/{caminho_derivado(t)})" for t in sorted(DERIVADOS)]
    linhas += ["", "## Situações", "", f"- [Situações]({BASE}/roteiro/): as onze situações do quadro do 7.1.2 da tese, com hipótese de incidência, dever de fornecimento, prova mínima, qualificação jurídica e consequência institucional, na voz do site. O texto literal fica à vista no modo Ciência.",
               f"- [Parâmetros]({BASE}/roteiro/parametros/): os dez enunciados operacionais do 7.1.1 da tese, em sequência, cada um ligado à situação do quadro que prepara, na voz do site, com o texto integral no modo Ciência.",
               f"- [Diretrizes de controle]({BASE}/roteiro/diretrizes/): as dez diretrizes do 7.1.3 para o controle de arquitetura e governança, na voz do site, com o texto integral no modo Ciência.",
               f"- [Cidadania digital e limites]({BASE}/roteiro/limites/): o 7.1.4, sobre os limites ao poder privado de plataforma, na voz do site, com o texto integral no modo Ciência."]
    linhas += ["", "## Plataformas", "", f"- [Plataformas]({BASE}/plataformas/): as famílias de plataforma em que a tese testa o regime do OIC, cada uma em quatro passos, na voz do site, com o texto integral no modo Ciência."]
    linhas += [f"- [{POR_NUMERO[n]['titulo']}]({BASE}/plataformas/{slug}/): seção {n} da tese" for n, slug in FAMILIAS if n in POR_NUMERO]
    linhas += [f"- [{POR_NUMERO[n]['titulo']}]({BASE}/plataformas/{slug}/): seção {n} da tese, desdobramento da tipologia" for n, slug in DESDOBRAMENTOS if n in POR_NUMERO]
    linhas += ["", "## Legislação", "", f"- [Legislação]({BASE}/legislacao/): os artigos de lei que a tese transcreve ou cita, com o texto integral, por lei. O que a tese cita sem transcrever vem do site do Planalto, com data e marca de acréscimo posterior."]
    linhas += ["", "## Método, fundamentos e dogmática", "",
               f"- [Dogmática]({BASE}/dogmatica/): os capítulos 5 e 6 da tese, pela abertura de cada um, com os autores declarados, os conceitos de cada trecho e o índice dos dispositivos legais citados com o nome da lei.",
               f"- [Fundamentos]({BASE}/fundamentos/): os capítulos 3 e 4 da tese, organizados pelos autores e funções que a abertura de cada capítulo declara, com as seções em que cada autor é citado e as obras da lista de referências.",
               f"- [Método]({BASE}/metodo/): o desenho metodológico e o protocolo de observação do capítulo 2, em texto literal.",
               f"- [Objeções e limites do regime]({BASE}/objecoes/): as objeções mais comuns ao regime do OIC, os cinco limites de exclusão e os casos em que a conduta da plataforma é legítima, com a resposta ancorada na tese. Em linguagem simples no modo Informação, como Quando a plataforma tem razão?.",
               f"- [Atlas dos conceitos]({BASE}/atlas/): os conceitos nas três leituras da tese, lado a lado, com a definição de cada um e as páginas do site em que ele opera, gerado do atlas.json. Só no modo Ciência.",
               f"- [Caderno de pesquisa]({BASE}/caderno/): a linha do tempo da pesquisa depois da defesa, com o problema de origem, o acréscimo e o que segue aberto em cada entrada. Só no modo Ciência."]
    linhas += ["", "## A tese, seção por seção", "", f"- [Sumário, resumo e plano da tese]({BASE}/tese/): texto integral da tese em HTML, com a página impressa marcada e as notas ao fim de cada seção."]
    linhas += [f"- [{rotulo_secao(x)}]({BASE}/tese/{x['slug']}/): p. {x['pagina_inicio']} a {x['pagina_fim']}" for x in SECOES]
    linhas += ["", "## Tese", "", f"- [Tese completa em PDF]({BASE}/tese/{PDF_NOME}): {TITULO_TESE}. Doutorado em Direito, UNESP, 2026.",
               f"- [Autor]({BASE}/autor/): Victor L. P. Andrade, a referência completa da tese e a trajetória do trabalho.",
               "", "## Dados", "", f"- [atlas.json]({BASE}/dados/atlas.json): conceitos, definições, critérios delimitadores, seções e leituras, em JSON.", ""]
    (SAIDA / "llms.txt").write_text("\n".join(linhas), encoding="utf-8")
    (SAIDA / "dados").mkdir(exist_ok=True)
    shutil.copy(RAIZ / "dados" / "atlas.json", SAIDA / "dados" / "atlas.json")
    shutil.copy(RAIZ / "dados" / "epigrafes.json", SAIDA / "dados" / "epigrafes.json")
    (SAIDA / "tese").mkdir(exist_ok=True)
    # publicar_pdf_tese deixou de rodar em 08/12/2026. O PDF português fica só no Repositório da UNESP.
    corpo = ('<article class="folha"><header class="folha-cabeca"><p class="sobrelinha">Página não encontrada</p>'
             '<h1>Este endereço não existe</h1></header><p>A página que você procurou não está aqui, ou mudou de lugar. '
             '<a href="/">Volte ao começo</a> e siga pelo menu.</p></article>')
    (SAIDA / "404.html").write_text(pagina("Página não encontrada · Lex Plataformae", "Página não encontrada.", corpo, "/", "404.html", camada="externa"), encoding="utf-8")


# Perfis do autor, informados por ele em 27/10/2026. O ORCID fica para outro momento.
AUTOR_LATTES = "https://lattes.cnpq.br/3172009565979544"
AUTOR_LINKEDIN = "https://www.linkedin.com/in/victorlpandrade/"


def ocorrencias_do_nome(nome):
    """As seções do texto integral que usam o nome, no corpo e nas notas, com a contagem."""
    padrao = re.compile(re.escape(nome).replace(r"\ ", r"\s+").replace(r"\-", r"-\s*"), re.I)
    achados = []
    for sec in SECOES:
        n = len(padrao.findall(TEXTO_SECAO[sec["slug"]])) + sum(len(padrao.findall(t)) for _, _, t in NOTAS_SECAO[sec["slug"]])
        if n:
            achados.append((sec, n))
    return achados


PERGUNTA_TERMO = json.loads((RAIZ / "conteudo" / "perguntas-termos.json").read_text(encoding="utf-8"))


def gerar_instrumentos():
    """Índice de consulta por área, sem destacar as explicações do seu contexto."""
    prefixo = "../"
    termos = {}
    inventario = []
    for parte in PERCURSO:
        for bloco in parte["blocos"]:
            if bloco["tipo"] != "termo":
                continue
            nome = bloco["arg"]
            if nome not in AREA_TERMO and nome not in DERIVADOS:
                raise ValueError(f"Termo sem classificação de área ou derivação: {nome}")
            if not bloco["citacoes"] or not bloco["paragrafos"]:
                raise ValueError(f"Termo sem explicação ou fonte: {nome}")
            termos.setdefault(nome, []).append(parte)
            inventario.append({"nome": nome, "area": AREA_TERMO.get(nome), "derivado": nome in DERIVADOS,
                               "percurso": parte["slug"], "ancora": "termo-" + slug_derivado(nome),
                               "fontes": bloco["citacoes"]})
    def item(nome):
        # O link leva a pergunta que o próprio termo responde, e não o título da parte do caminho, que nem sempre fala dele.
        # Revisão dos botões-pergunta, por ordem do autor de 11/11/2026.
        pergunta_ = PERGUNTA_TERMO.get(nome)
        if not pergunta_:
            raise ValueError(f"Termo sem pergunta em conteudo/perguntas-termos.json: {nome}")
        p_ = termos[nome][0]
        return (f'<li><a href="{prefixo}caminho/{p_["slug"]}/#termo-{slug_derivado(nome)}">'
                f'<span class="termo-nome">{esc(nome)}</span><span class="termo-pergunta">{esc(pergunta_)}</span></a></li>')
    areas = [a for a in AREA_NOME if any(AREA_TERMO.get(n) == a for n in termos)]
    indice = "".join(f'<li{estilo_area(a)}><a class="chip-area" href="#{a}">{esc(AREA_NOME[a])}</a></li>' for a in areas)
    grupos = "".join(f'<section class="instrumentos-area" id="{a}"{estilo_area(a)}><h2>{esc(AREA_NOME[a])}</h2>'
                      f'<ul class="instrumentos-lista">{"".join(item(n) for n in sorted(termos) if AREA_TERMO.get(n) == a)}</ul></section>' for a in areas)
    derivados = "".join(item(n) for n in sorted(termos) if n in DERIVADOS)
    corpo = ('<article class="folha instrumentos-pagina"><header class="folha-cabeca"><h1><span class="em-modo modo-0">Palavras que vêm de outros campos</span>'
             '<span class="em-modo modo-1 modo-2">Conceitos por área do conhecimento</span></h1>'
             '<p>Escolha uma área e siga o link de cada conceito para ler a explicação no caminho da skin.</p></header>'
             f'<nav aria-label="Áreas dos conceitos"><ul class="instrumentos-indice">{indice}<li><a href="#derivados">Conceitos derivados</a></li></ul></nav>'
             + grupos + f'<section class="instrumentos-area derivados" id="derivados"><h2>Conceitos derivados</h2><ul class="instrumentos-lista">{derivados}</ul></section>'
             f'<nav class="acoes" aria-label="Outros caminhos"><a href="{prefixo}conceitos/">O vocabulário</a>'
             f'<a class="ciencia" href="{prefixo}objeto-e-instrumentos/">Objeto e instrumentos</a></nav></article>')
    pasta = SAIDA / "instrumentos"
    pasta.mkdir(exist_ok=True)
    (pasta / "index.html").write_text(pagina("Conceitos por área do conhecimento · Lex Plataformae",
        "Encontre os conceitos complementares, instrumentais e derivados e leia cada explicação no contexto do caminho da skin.",
        corpo, prefixo, "instrumentos/", camada="mista"), encoding="utf-8")
    (RAIZ / "estrutura" / "instrumentos-no-percurso.json").write_text(json.dumps(inventario, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def gerar_derivados():
    """Uma página para cada conceito derivado que a tese nomeia e que ainda não tem ficha.

    O texto da página é o literal da tese. A explicação simples fica no percurso, onde o termo aparece em contexto.
    """
    prefixo = "../../"
    onde = {}
    for parte in PERCURSO:
        for b in parte["blocos"]:
            if b["tipo"] == "termo" and b["arg"] in DERIVADOS:
                onde.setdefault(b["arg"], (parte, b))
    nomes = sorted(DERIVADOS)
    for nome in nomes:
        if nome in FICHA_DERIVADO or nome not in onde:
            continue
        slug = slug_derivado(nome)
        parte, bloco = onde[nome]
        no_percurso = f'{prefixo}caminho/{parte["slug"]}/#termo-{slug}'
        achados = ocorrencias_do_nome(nome)
        lista = "".join(f'<li><a href="{prefixo}tese/{sec["slug"]}/">{esc(rotulo_secao(sec))}</a> <span class="vezes">{n}×</span></li>' for sec, n in achados)
        corpo = (
            '<article class="folha leitura derivado-pagina">'
            f'<header class="folha-cabeca"><p class="sobrelinha">Conceito derivado<span class="ciencia"> · ao lado dos nove</span></p>'
            f'<h1>{esc(nome)}</h1>'
            f'<p class="abertura-pagina">A explicação em palavras simples está no caminho da skin, em <a href="{no_percurso}">{esc(PERGUNTA_TERMO.get(nome, parte["titulo"]))}</a></p></header>'
            f'<div class="pilha doutrina">{doutrina_html(f"derivado {nome}", prefixo)}{no_curso_html(capitulo_curso(slug=CURSO_CONCEITO.get(slug)), prefixo)}</div>'
            + (f'<section class="bloco ciencia" data-arq="contagem mecânica do nome no corpo e nas notas"><h2>Onde o texto integral usa o nome</h2><ul class="secoes-lista">{lista}</ul></section>' if lista else "")
            + f'<p class="ver-nove"><a href="{prefixo}conceitos/">Os nove conceitos</a></p>'
            '</article>')
        url = f"{BASE}/{caminho_derivado(nome)}"
        com_nome = [q["texto"] for q in bloco["citacoes"] if nome.lower() in q["texto"].lower()]
        primeiro = (com_nome or [q["texto"] for q in bloco["citacoes"]] or [nome])[0]
        jsonld = {"@context": "https://schema.org", "@type": "DefinedTerm", "@id": url, "name": nome, "description": primeiro, "url": url,
                  "inLanguage": "pt-BR", "inDefinedTermSet": {"@type": "DefinedTermSet", "@id": BASE + "/#atlas", "name": "Atlas Lex Plataformae"},
                  "author": {"@type": "Person", "name": "Victor Luiz Pereira de Andrade"}}
        destino = SAIDA / "conceitos" / slug
        destino.mkdir(parents=True, exist_ok=True)
        (destino / "index.html").write_text(
            pagina(f"{nome} · Conceitos · Lex Plataformae", primeiro, corpo, prefixo, caminho_derivado(nome), jsonld,
                   superficie=f'{prefixo}caminho/{parte["slug"]}/',
                   irmas=("Os outros nove derivados", [(f'<span class="nome-derivado">{esc(t)}</span>', f'{prefixo}{caminho_derivado(t)}', False) for t in nomes if t != nome])), encoding="utf-8")


def paginas_derivadas():
    return sorted({caminho_derivado(t) for t in DERIVADOS})


def gerar_autor():
    """A camada mais interna. Quem chega aqui fica sabendo, por último, que tudo deriva de uma tese de doutorado."""
    prefixo = "../"
    corpo = (
        '<article class="folha autor-pagina">'
        # O símbolo do autor abre a coluna de texto, logo acima do parágrafo que traz o nome. Quem chega pelo selo encontra
        # aqui o desenho ao lado do nome. Vem depois do título, e a disposição o desce para a coluna. Acréscimo de 03/12/2026.
        '<header class="folha-cabeca ext-cabeca"><p class="sobrelinha-ext">Sobre</p><h1 class="so-leitor">Victor L. P. Andrade</h1>'
        f'{simbolo.svg(56, "simbolo-autor", "Símbolo do autor")}</header>'
        # Texto do autor, de 25/11/2026.
        '<section class="ext"><p>O conteúdo deste site se deriva da tese de doutorado em Direito apresentada pelo <b>Dr. Victor L. P. Andrade</b> '
        'ao Programa de Pós-graduação em Direito da Universidade Estadual Paulista (UNESP), Faculdade de Ciências Humanas e Sociais, '
        'sob orientação da <b>Prof.ª Dr.ª Luciana Lopes Canavez</b>.</p>'
        # A referência como a própria tese a registra nas folhas de resumo (p. 10 a 12 do PDF), com o título em negrito. 22/11/2026.
        '<p class="referencia">ANDRADE, Victor Luiz Pereira de. <b>Do regime jurídico do Objeto Imaterial de Consumo (OIC) sob a Lex Plataformae</b>: '
        'a tutela da vulnerabilidade semiótica do consumidor à luz da ordem constitucional e econômica do Brasil. 2026. 829p. '
        'Tese (Doutorado em Direito) - Universidade Estadual Paulista “Júlio de Mesquita Filho”, Faculdade de Ciências Humanas e Sociais, Franca, 2026.</p>'
        f'<p class="acoes"><a class="botao" href="{prefixo}tese/{PDF_NOME}">Ler a tese completa em PDF</a> <a href="{prefixo}tese/">Ler seção por seção</a></p></section>'
        + doutrina_html("autor", prefixo)
        # Sobre este projeto, texto aprovado pelo autor em 10/12/2026. Substitui o parágrafo do financiamento e o do uso de IA.
        # O financiamento da CAPES vale só para a pesquisa da tese. O site é custeado pelo próprio pesquisador.
        + '<section class="ext financiamento"><h2>Sobre este projeto</h2>'
          '<p>O Lex Plataformae é um projeto autoral e independente. Não há instituição, empresa ou equipe por trás dele. '
          'O site é concebido, escrito e mantido pelo próprio pesquisador e custeado exclusivamente com recursos próprios, sem financiamento externo.</p>'
          '<p>A tese de doutorado que deu origem ao site foi defendida na UNESP em 2026 e contou com financiamento da CAPES. '
          'Esse apoio se limitou à pesquisa. O site não tem vínculo com a UNESP nem com a CAPES, que não respondem por seu conteúdo ou manutenção.</p>'
          '<p>O projeto foi executado com auxílio de ferramentas de inteligência artificial no desenvolvimento do código, na tradução, '
          'na revisão textual e no apoio editorial. A concepção do projeto, a seleção do conteúdo e todas as afirmações jurídicas '
          'são de responsabilidade exclusiva do pesquisador.</p></section>'
        # Por ordem do autor de 25/11/2026, sem o título Fim do caminho e sem frases. Só os dois botões.
        + '<section class="ext fim-percurso">'
        f'<p class="acoes"><a class="botao" href="{AUTOR_LATTES}" rel="me noopener">Currículo Lattes</a> '
        f'<a class="botao" href="{AUTOR_LINKEDIN}" rel="me noopener">LinkedIn</a></p></section>'
        + "</article>")
    jsonld = {"@context": "https://schema.org", "@type": "ProfilePage", "url": BASE + "/autor/",
              "mainEntity": {"@type": "Person", "name": "Victor Luiz Pereira de Andrade", "alternateName": "Victor L. P. Andrade",
                             "sameAs": [AUTOR_LATTES, AUTOR_LINKEDIN]},
              "about": {"@type": "Thesis", "@id": BASE + "/#tese", "name": TITULO_TESE}}
    pasta = SAIDA / "autor"
    pasta.mkdir(exist_ok=True)
    (pasta / "index.html").write_text(
        pagina("Victor L. P. Andrade · Lex Plataformae", "Sobre o autor. A tese de doutorado de onde vem tudo o que está no site.",
               corpo, prefixo, "autor/", jsonld, camada="externa", imagem="autor"), encoding="utf-8")


# Cobertura por modo. Cada citação dos textos de cada modo volta à seção da tese de onde vem.
FONTES_MODO = {
    "Informação": ["conteudo/percurso.md", "conteudo/camada-externa.md", "conteudo/direitos.md", "conteudo/problemas.md"],
    "Doutrina": ["conteudo/operar.md", "conceitos/ficha-canonica-v0.md", "conteudo/doutrina.md"],
}


def _norm_cob(t):
    t = unicodedata.normalize("NFC", t)
    for a, b in (("“", '"'), ("”", '"'), ("‘", "'"), ("’", "'"), ("\xad", "")):
        t = t.replace(a, b)
    t = re.sub(r'(?<=[A-Za-zÀ-úºª,;:"\.])\d{1,3}(?=[\s,\.;:])', "", t)
    return re.sub(r"\s+", " ", t).strip().lower()


def secao_da_citacao(texto, ref, textos):
    """A seção em que o trecho está. Procura o texto e, se não achar, usa a página."""
    pedacos = [f.strip() for f in re.split(r"\[\s*(?:\.\.\.|…)\s*\]", texto) if len(f.strip()) > 12]
    alvo = _norm_cob(max(pedacos, key=len) if pedacos else texto)[:70]
    achadas = [x for x in SECOES if alvo and alvo in textos[x["slug"]]]
    if not achadas:
        m = re.match(r"p\. (\d+)", ref or "")
        if m:
            pag = int(m.group(1))
            achadas = [x for x in SECOES if x["pagina_inicio"] <= pag <= x["pagina_fim"]]
    return max(achadas, key=lambda x: len(x["n"] or "")) if achadas else None


def cobertura_por_modo():
    textos = {x["slug"]: _norm_cob(TEXTO_SECAO[x["slug"]] + " " + " ".join(t for _, _, t in NOTAS_SECAO[x["slug"]])) for x in SECOES}
    contagem = {}
    for modo, arqs in FONTES_MODO.items():
        for arq in arqs:
            caminho = RAIZ / arq
            if not caminho.exists():
                continue
            for m in re.finditer(r"^>!? (.+?) \((p\. [\d\-]+|Resumo)\)\s*$", caminho.read_text(encoding="utf-8"), re.M):
                sec = secao_da_citacao(m.group(1), m.group(2), textos)
                if sec:
                    contagem.setdefault(sec["slug"], {}).setdefault(modo, 0)
                    contagem[sec["slug"]][modo] += 1
    # Seções que a Doutrina traz em texto integral.
    integral = set()
    return contagem, integral


def gerar_cobertura():
    """Escreve estrutura/cobertura.md, com o lugar de cada seção da tese nas camadas do site.
    O autor determinou em 27/10/2026 que tudo o que está na tese será trazido para a estrutura do site.
    Este mapa mostra o caminho percorrido e o que falta."""
    por_secao, usos = conceitos_por_secao(), usos_por_secao()
    por_modo, integral = cobertura_por_modo()
    linhas = ["# Cobertura da tese nas camadas do site", "",
              "Arquivo gerado por `ferramentas/gerar_site.py`. Não editar à mão.", "",
              "Toda seção está no corpus, em texto integral. Esta tabela mostra em que outras camadas cada seção já tem lugar. "
              "Seção sem camada ainda não foi trazida para a estrutura.", "",
              "As colunas Informação e Doutrina contam os trechos literais que os textos de cada modo condensam e que vêm da seção. "
              "Informação conta o percurso, as ideias e Seus direitos. Doutrina conta o Guia para operar e as fichas, e marca com integral "
              "as seções que a Doutrina traz inteiras, como as situações, as diretrizes e as plataformas.", "",
              "| Seção | Título | Páginas | Informação | Doutrina | Camadas |", "|---|---|---|---|---|---|"]
    com, sem = 0, []
    for sec in SECOES:
        if sec["slug"] == "referencias":
            continue
        camadas = []
        if por_secao.get(sec["slug"]):
            camadas.append("Fichas (" + ", ".join(c["nome"] for c in em_ordem(por_secao[sec["slug"]])) + ")")
        for camada, rotulo, _ in usos.get(sec["slug"], []):
            item = f"{camada} ({rotulo})"
            if item not in camadas:
                camadas.append(item)
        if camadas:
            com += 1
        else:
            sem.append(sec)
        titulo = sec["titulo"].replace("|", "/")
        pm = por_modo.get(sec["slug"], {})
        dout = "integral" if (sec["n"] or "") in integral else str(pm.get("Doutrina", 0))
        linhas.append(f'| {sec["n"] or "-"} | {titulo} | {sec["pagina_inicio"]} a {sec["pagina_fim"]} | {pm.get("Informação", 0)} | {dout} | {"; ".join(camadas) or "corpus apenas"} |')
    total = com + len(sem)
    sem_info = [x for x in SECOES if x["slug"] != "referencias" and not por_modo.get(x["slug"], {}).get("Informação")]
    sem_dout = [x for x in SECOES if x["slug"] != "referencias" and not por_modo.get(x["slug"], {}).get("Doutrina") and (x["n"] or "") not in integral]
    linhas[6:6] = [f"{com} de {total} seções já têm lugar em alguma camada. Faltam {len(sem)}.", "",
                   f"Na Informação, {total - len(sem_info)} de {total} seções têm algum trecho condensado. Na Doutrina, {total - len(sem_dout)} de {total}.", ""]
    (RAIZ / "estrutura").mkdir(exist_ok=True)
    (RAIZ / "estrutura" / "cobertura.md").write_text("\n".join(linhas) + "\n", encoding="utf-8")
    print(f"Cobertura  {com} de {total} seções com lugar numa camada, {total - len(sem_info)} na Informação e {total - len(sem_dout)} na Doutrina")


# A fermata fecha cada parte do percurso, como suspensão antes da pergunta seguinte. Identidade de 10/11/2026.
FERMATA = ('<div class="fermata" aria-hidden="true"><svg viewBox="0 0 64 34" width="48" height="26">'
           '<path d="M4 30 A28 28 0 0 1 60 30" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"/>'
           '<circle cx="32" cy="24" r="4.2" fill="currentColor"/></svg></div>')

# Endereços antigos, renomeados em 10/11/2026 com o menu unificado. Cada um leva ao novo, para não quebrar link de fora.
ENDERECOS_ANTIGOS = {"curso": "doutrina", "laboratorio": "plataformas", "percurso": "caminho"}


def gerar_redirecionamentos():
    for velho, novo in ENDERECOS_ANTIGOS.items():
        for arq in (SAIDA / novo).rglob("index.html"):
            rel = arq.parent.relative_to(SAIDA / novo).as_posix()
            destino = f"/{novo}/" + (rel + "/" if rel != "." else "")
            alvo = SAIDA / velho / rel / "index.html"
            alvo.parent.mkdir(parents=True, exist_ok=True)
            alvo.write_text(f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Mudou de endereço</title>'
                            f'<meta name="robots" content="noindex"><link rel="canonical" href="{BASE}{destino}">'
                            f'<meta http-equiv="refresh" content="0; url={destino}"></head>'
                            f'<body><p>Esta página mudou para <a href="{destino}">{BASE}{destino}</a>.</p></body></html>', encoding="utf-8")


# Revisão expansiva dos casos, de 18/12/2026, por ordem do autor. Cada caso leva aos conceitos, à doutrina, às situações,
# às famílias de plataforma e aos direitos que o explicam, pela mesma lista `paginas` de AMPLIACOES que põe o caso nessas páginas.
# A relação entre caso e conceito é leitura contemporânea à tese e não depende de página que a afirme.
TIPO_LEITURA = [("conceitos/", "Conceito", "modo-0 modo-1 modo-2"), ("direitos/", "Seu direito", "modo-0"), ("roteiro/", "Situação", "modo-1 modo-2"),
                ("doutrina/", "Doutrina", "modo-1 modo-2"), ("plataformas/", "Plataformas", "modo-1 modo-2")]
NOME_NA_PROSA = {"oic": r"\bOIC\b", "recomposicao-funcional": r"recomposição funcional", "funcao-social-da-pi": r"função social da propriedade intelectual"}


def _rotulo_destino(caminho):
    from bs4 import BeautifulSoup
    m = re.fullmatch(r"conceitos/([a-z0-9-]+)/", caminho)
    if m and m.group(1) in POR_ID:
        return POR_ID[m.group(1)]["nome"]
    arq = SAIDA / caminho / "index.html"
    if not arq.exists():
        return None
    h1 = BeautifulSoup(arq.read_text(encoding="utf-8"), "html.parser").find("h1")
    if h1 is None:
        return None
    modo = "modo-0" if caminho.startswith("plataformas/") else "modo-1"
    alvo = next((x for x in h1.find_all(["span", "a"]) if modo in (x.get("class") or [])), None)
    return " ".join((alvo or h1).get_text(" ").split())


def ligar_casos():
    from bs4 import BeautifulSoup
    for c in CASOS:
        slug = c["meta"]["slug"]
        reg = next((a for a in AMPLIACOES if a["href"] == f"casos/{slug}/"), None)
        arq = SAIDA / "casos" / slug / "index.html"
        if not reg or not arq.exists():
            continue
        prefixo = "../../"
        itens, nomes = [], {}
        for raiz, tipo, modos in TIPO_LEITURA:
            for destino in reg["paginas"]:
                if not destino.startswith(raiz):
                    continue
                rotulo = _rotulo_destino(destino)
                if not rotulo:
                    continue
                if raiz == "conceitos/":
                    nomes[destino] = rotulo
                obra = next((x["obra"] for x in gerar_obras.FICHAS if destino == f'conceitos/{x["id"]}/'), None)
                etiqueta = gerar_obras.selo(obra, tipo).replace('class="selo-obra', 'class="leitura-tipo selo-obra') if obra else f'<span class="leitura-tipo">{tipo}</span>'
                itens.append(f'<li class="em-modo {modos}"><a href="{prefixo}{destino}">{etiqueta} {esc(rotulo)}</a></li>')
        html = arq.read_text(encoding="utf-8")
        if itens:
            bloco = ('<aside class="ext caso-leituras" aria-label="Para entender este caso" data-arq="acréscimo posterior · leituras ligadas ao caso">'
                     '<p class="rotulo-ext">Para entender este caso</p><ul class="partes-curtas">' + "".join(itens) + "</ul></aside>")
            html = html.replace('<nav class="ext saidas"', bloco + '<nav class="ext saidas"', 1)
        # Na Doutrina e na Ciência, a primeira menção de cada conceito na prosa leva à página dele.
        sopa = BeautifulSoup(html, "html.parser")
        feitos = set()
        for sec in sopa.select("article.caso-pagina section.em-modo"):
            if "modo-0" in sec.get("class", []):
                continue
            for p in sec.find_all("p", recursive=False):
                for no in list(p.find_all(string=True)):
                    if no.find_parent("a"):
                        continue
                    for destino, rotulo in nomes.items():
                        if destino in feitos:
                            continue
                        cid = destino.split("/")[1]
                        padrao = NOME_NA_PROSA.get(cid, re.escape(rotulo.split(" (")[0]))
                        m = re.search(padrao, str(no), re.I)
                        if not m:
                            continue
                        t = str(no)
                        a = sopa.new_tag("a", href=prefixo + destino)
                        a["class"] = "conceito-na-prosa"
                        a.string = t[m.start():m.end()]
                        no.replace_with(t[:m.start()], a, t[m.end():])
                        feitos.add(destino)
                        break
        arq.write_text(str(sopa), encoding="utf-8")


def main():
    if SAIDA.exists():
        shutil.rmtree(SAIDA)
    SAIDA.mkdir()
    gerar_estilo()
    gerar_inicio()
    gerar_percurso()
    gerar_direitos()
    gerar_regime()
    gerar_curso()
    gerar_problemas()
    gerar_fato_pedido()
    gerar_como_reclamar()
    gerar_alem_do_consumo()
    gerar_saida_responsavel()
    gerar_autometria()
    gerar_aviso()
    gerar_casos()
    gerar_investiga()
    gerar_projeto.gerar(sys.modules[__name__])
    # Etapa 4 do plano de 09/12/2026, Ciência em movimento. Caderno de pesquisa, objeções e limites e atlas.
    gerar_ciencia.gerar(sys.modules[__name__])
    gerar_para_levar.gerar(sys.modules[__name__])
    # Etapa 6 do plano de 09/12/2026, demonstração interativa.
    gerar_demonstracao.gerar(sys.modules[__name__])
    gerar_observatorio.gerar(sys.modules[__name__])
    gerar_colunas.gerar(sys.modules[__name__])
    gerar_siga()
    gerar_epigrafes()
    for c in D["conceitos"]:
        gerar_conceito(c)
    gerar_tese()
    gerar_roteiro()
    gerar_parametros()
    gerar_diretrizes()
    gerar_limites()
    gerar_laboratorio()
    gerar_fundamentos()
    gerar_metodo()
    gerar_linguagem_geometrica()
    gerar_dogmatica()
    gerar_autores()
    gerar_referencias()
    gerar_objeto_instrumentos()
    gerar_instrumentos()
    gerar_derivados()
    gerar_obras.gerar(sys.modules[__name__])
    gerar_autor()
    gerar_legislacao()
    gerar_busca()
    gerar_feed_casos()
    gerar_auxiliares()
    gerar_redirecionamentos()
    ligar_casos()
    paginas = len(list(SAIDA.rglob("*.html")))
    print(f"{paginas} páginas geradas em docs/")
    prontas = sum(1 for i in ILUSTRACOES if arquivo_ilustracao(i))
    print(f"Ilustrações  {len(ILUSTRACOES)} previstas, {prontas} com arquivo, {len(ILUSTRACOES_USADAS)} com lugar no site")
    for i in sorted(set(ILUSTRACOES) - ILUSTRACOES_USADAS):
        print(f"Ilustração sem lugar no site  {i}")
    (SAIDA / "dados").mkdir(exist_ok=True)
    # Cada passagem uma vez (t), e cada citação (c) com os índices das suas passagens.
    unicos, idx, cits = [], {}, {}
    for chave, lista in TRECHOS_USADOS.items():
        for t in lista:
            k = (t["pagina"], t["texto"])
            if k not in idx:
                idx[k] = len(unicos)
                unicos.append([t["pagina"], t["texto"]])
            cits.setdefault(chave, []).append(idx[k])
    (SAIDA / "dados" / "trechos.json").write_text(json.dumps({"t": unicos, "c": cits}, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"Passagens integrais  {len(TRECHOS_USADOS)} citações com o trecho da obra no balão")
    gerar_cobertura()
    # A versão inglesa sai das páginas portuguesas prontas, pela memória de tradução em traducao/. 10/11/2026.
    import subprocess, sys as _sys
    subprocess.run([_sys.executable, str(RAIZ / "ferramentas" / "en" / "gerar_en.py")], check=True)
    # A versão hispânica sai do mesmo jeito, pela memória em traducao/es/, depois da inglesa. 07/12/2026.
    subprocess.run([_sys.executable, str(RAIZ / "ferramentas" / "es" / "gerar_es.py")], check=True)
    apontar_pdf_ao_repositorio()
    selo_jurisdicao()
    marcar_titulos_busca()
    indexar_busca()


# Aviso de origem das versões traduzidas. 09/12/2026, por ordem do autor. O site é brasileiro, feito sob a lei brasileira
# e sobre ela, e a tradução não pode ser lida fora desse contexto. Duas peças, nas versões inglesa e hispânica.
# O selo fica fixo no cabeçalho, ao lado das línguas, e abre o aviso inteiro sem script (details). A linha acima do
# título acompanha cada página, para quem chega direto pelo link ou recorta o conteúdo. Entra no fim, sobre as páginas
# prontas, pela mesma razão de apontar_pdf_ao_repositorio.
SELO_JURISDICAO = {
    "en": {
        "selo": "Brazilian law", "curto": "BR",
        "titulo": "A Brazilian website",
        "texto": ("This is a Brazilian website. Its content was produced in Brazil, under and about Brazilian law. "
                  "This version is a translation, and the Portuguese original prevails. "
                  "Nothing here is legal advice for any other jurisdiction."),
        "original": "Read the Portuguese original",
        "linha": "Brazilian legal scholarship · Original in Portuguese",
    },
    "es": {
        "selo": "Derecho brasileño", "curto": "BR",
        "titulo": "Un sitio web brasileño",
        "texto": ("Este es un sitio web brasileño. Su contenido fue producido en Brasil, bajo y sobre el derecho brasileño. "
                  "Esta versión es una traducción, y prevalece el original en portugués. "
                  "Nada aquí constituye asesoramiento jurídico para otras jurisdicciones."),
        "original": "Leer el original en portugués",
        "linha": "Doctrina jurídica brasileña · Original en portugués",
    },
}


def selo_jurisdicao():
    from bs4 import BeautifulSoup
    import html as _h
    n = 0
    for lingua, t in SELO_JURISDICAO.items():
        for arq in (SAIDA / lingua).rglob("*.html"):
            s = arq.read_text(encoding="utf-8")
            if "selo-jurisdicao" in s or "<header class=\"topo\"" not in s:
                continue
            sopa = BeautifulSoup(s, "lxml")
            topo = sopa.select_one("header.topo")
            pt = topo.select_one('a.idioma[hreflang="pt-BR"]')
            original = pt["href"] if pt else BASE + "/"
            selo = BeautifulSoup(
                f'<details class="selo-jurisdicao"><summary title="{_h.escape(t["titulo"])}">'
                f'<span class="selo-longo">{t["selo"]}</span><span aria-hidden="true" class="selo-curto">{t["curto"]}</span></summary>'
                f'<div class="selo-balao" role="note"><p class="selo-titulo">{t["titulo"]}</p><p>{_h.escape(t["texto"])}</p>'
                f'<p><a href="{_h.escape(original)}" hreflang="pt-BR" lang="pt-BR">{t["original"]}</a></p></div></details>',
                "html.parser")
            primeiro = topo.select_one("a.idioma")
            if primeiro:
                primeiro.insert_before(selo)
            else:
                topo.append(selo)
            h1 = sopa.select_one("main h1")
            if h1:
                linha = sopa.new_tag("p")
                linha["class"] = ["linha-jurisdicao"]
                linha["data-pagefind-ignore"] = ""
                linha.string = t["linha"]
                h1.insert_before(linha)
            arq.write_text(str(sopa), encoding="utf-8")
            n += 1
    print(f"Aviso de origem  {n} páginas traduzidas")


def marcar_titulos_busca():
    """Etapa 3 do plano de 09/12/2026. Quando o título tem uma variante por modo, a busca toma só a primeira, para o resultado
    não mostrar o título repetido e colado. A marca entra no fim, sobre as três versões prontas, pela mesma razão de
    apontar_pdf_ao_repositorio, porque a memória de tradução tem por chave o HTML exato de cada segmento."""
    n = 0
    for arq in SAIDA.rglob("*.html"):
        s = arq.read_text(encoding="utf-8")
        novo = re.sub(r'(<h1[^>]*>)<(span|a) class="em-modo', r'\1<\2 data-pagefind-meta="title" class="em-modo', s, count=1)
        if novo != s:
            arq.write_text(novo, encoding="utf-8")
            n += 1
    print(f"Busca  título único em {n} páginas")


def indexar_busca():
    """Índice da busca, pelo Pagefind, sobre as três línguas prontas. Sem Node no computador, a busca fica com o índice anterior."""
    import subprocess, shutil as _sh
    if not _sh.which("npx"):
        print("Busca  npx não encontrado, índice não refeito")
        return
    # O índice sai inteiro de novo a cada geração, para não sobrar fragmento de página que mudou.
    _sh.rmtree(SAIDA / "pagefind", ignore_errors=True)
    r = subprocess.run(["npx", "-y", "pagefind@1.3.0", "--site", str(SAIDA)], capture_output=True, text=True)
    print("Busca  " + (r.stdout.strip().splitlines() or ["sem saída"])[-1] if r.returncode == 0 else "Busca  falhou\n" + r.stderr[-2000:])


def apontar_pdf_ao_repositorio():
    """O PDF português não é servido pelo site. Todo link para ele passa a apontar para o Repositório da UNESP,
    o registro da obra quando o link é geral e o arquivo na página certa quando traz #page. 08/12/2026, por ordem do autor.

    A troca é feita no fim, sobre as três versões prontas, porque a memória de tradução tem por chave o HTML exato
    de cada segmento. Mudar o link na origem faria os segmentos caírem para o português no inglês e no espanhol."""
    alvo = re.compile(r'(?:' + re.escape(BASE) + r')?(?:\.\./|\./|/)*(?:tese/)?' + re.escape(PDF_NOME) + r'(?:#page=(\d+))?')

    def trocar(m):
        return f"{PDF_REPOSITORIO}#page={m.group(1)}" if m.group(1) else REPOSITORIO_TESE

    trocados = 0
    for arq in SAIDA.rglob("*"):
        if arq.suffix not in (".html", ".txt", ".json", ".xml") or not arq.is_file():
            continue
        texto = arq.read_text(encoding="utf-8")
        if PDF_NOME not in texto:
            continue
        arq.write_text(alvo.sub(trocar, texto), encoding="utf-8")
        trocados += 1
    for velho in SAIDA.rglob(PDF_NOME):
        velho.unlink()
    print(f"PDF da tese apontado ao Repositório da UNESP em {trocados} arquivos")


if __name__ == "__main__":
    main()
