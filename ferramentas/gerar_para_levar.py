"""Páginas da Etapa 5 do plano de ação de 09/12/2026, Instrumentos para levar.

Índice em para-levar/ e sete instrumentos, um por público.
Consumidor. O organizador do ocorrido, que monta a reclamação fundamentada no próprio aparelho e leva o relato ao mural.
Quem opera o direito. A ficha de qualificação do OIC, a matriz de provas, o roteiro de incidência para o magistrado
e a matriz de investigação para o Ministério Público.
Pesquisador e professor. Referências em BibTeX e RIS, dados abertos e casos para aula.
Quem constrói plataformas. A autoavaliação de governança, ligada ao caminho da plataforma.

Nenhuma frase de conteúdo nasce aqui. Os instrumentos remontam o que o site já tem (Seus direitos, o Guia para operar das
Situações, os problemas, o aviso e a saída responsável), com os mesmos trechos, à vista só na Ciência. O que nasce aqui são
os rótulos e as instruções de uso. Nada do que a pessoa escreve nos formulários sai do aparelho dela, salvo quando ela mesma
leva o relato ao mural, que tem o próprio formulário e o próprio aceite.
O módulo recebe o gerador do site (g) e não repete nada dele.
"""
import json

DATA = "09/12/2026"
BASE_DIR = "para-levar/"

INSTRUMENTOS = [
    # (slug, título, resumo, público)
    ("organizador", "Organizador do ocorrido", "Põe em ordem o que aconteceu, o que guardar e o que pedir, e monta a reclamação para mandar à empresa ou ao Procon.", "consumidor"),
    ("ficha-oic", "Ficha de qualificação do OIC", "Os quatro elementos que precisam estar presentes juntos e os cinco limites que afastam o regime, para marcar caso a caso.", "direito"),
    ("matriz-de-provas", "Matriz de provas", "As onze situações lado a lado com o que precisa ser demonstrado e onde costuma estar a prova.", "direito"),
    ("guia-julgador", "Guia de incidência para o julgador", "A sequência que torna o conflito decidível e, em cada situação, o fundamento e o que conferir antes de decidir.", "direito"),
    ("matriz-mp", "Matriz de investigação para o Ministério Público", "O que indica um padrão, que registros pedir e o que uma representação útil leva, situação por situação.", "direito"),
    ("pesquisa", "Para pesquisar e ensinar", "A referência da tese e do site em BibTeX e RIS, os dados abertos e os casos para discutir em aula.", "pesquisa"),
    ("autoavaliacao", "Autoavaliação de governança", "Os deveres de quem governa uma plataforma, um a um, para conferir onde o serviço já atende e onde pode mudar.", "plataforma"),
]

PUBLICOS = [
    ("consumidor", "Para quem passou por isso"),
    ("direito", "Para quem opera o direito"),
    ("pesquisa", "Para quem pesquisa e ensina"),
    ("plataforma", "Você constrói plataformas?"),
]


def _cits(lista, *palavras, n=2):
    """Os trechos de uma lista que trazem alguma das palavras, na ordem, até n."""
    achados = [q for q in lista if any(p in q["texto"].lower() for p in palavras)]
    return achados[:n]


def _cabeca(g, titulo, lema, prefixo, sobre=True):
    volta = f'<p class="sobrelinha-ext"><a href="{prefixo}{BASE_DIR}">Instrumentos para levar</a></p>' if sobre else ""
    return (volta + f'<header class="folha-cabeca ext-cabeca"><h1>{g.esc(titulo)}</h1>'
            f'<p class="folha-lema">{g.esc(lema)}</p></header>')


def _acoes(g, extra=""):
    return ('<div class="acoes levar-acoes"><button type="button" class="botao imprimir-botao" hidden>Imprimir esta página</button>'
            + extra + "</div>")


def _escrever(g, caminho, titulo, descricao, corpo, tipo="WebPage", irmas=True, camada="mista"):
    destino = g.SAIDA / caminho
    destino.mkdir(parents=True, exist_ok=True)
    prefixo = "../" * caminho.strip("/").count("/") + "../"
    ld = {"@context": "https://schema.org", "@type": tipo, "name": titulo.split(" · ")[0], "inLanguage": "pt-BR", "url": f"{g.BASE}/{caminho}",
          "isBasedOn": g.BASE + "/#tese", "license": g.LICENCA_URL, "dateModified": "2026-12-09"}
    lista = None
    if irmas:
        lista = ("Instrumentos para levar", [(g.esc(t), f"{prefixo}{BASE_DIR}{s}/", caminho == f"{BASE_DIR}{s}/") for s, t, _, _ in INSTRUMENTOS])
    (destino / "index.html").write_text(
        g.pagina(titulo, descricao, corpo, prefixo, caminho, ld, camada=camada, lei=False, irmas=lista,
                 superficie=None if camada == "mista" else f"{prefixo}{BASE_DIR}"), encoding="utf-8")


# ---------- índice ----------

def gerar_indice(g):
    prefixo = "../"
    grupos = []
    for pub, nome in PUBLICOS:
        itens = "".join(f'<li><a href="{s}/"><span class="parte-titulo">{g.esc(t)}</span><span class="parte-resumo">{g.esc(r)}</span></a></li>'
                        for s, t, r, p in INSTRUMENTOS if p == pub)
        modo = {"direito": " interno", "pesquisa": " ciencia"}.get(pub, "")
        grupos.append(f'<section class="familia levar-grupo{modo}"><h2 class="rotulo-ext" id="{pub}">{g.esc(nome)}</h2>'
                      f'<ul class="partes problemas-lista">{itens}</ul></section>')
    corpo = ('<article class="folha levar-pagina">'
             + _cabeca(g, "Instrumentos para levar", "Materiais prontos para usar fora do site, em casa, no escritório, na sala de aula ou na empresa.", prefixo, sobre=False)
             + '<section class="ext abertura-problema"><p>Cada instrumento junta o que o site já explica numa forma que se imprime, se copia ou se preenche. '
               'Nenhum substitui a leitura da página de onde vem, e cada um leva a ela.</p></section>'
             + "".join(grupos)
             + g.saidas_html([("O regime em uma página", f"{prefixo}regime/"), ("Do fato ao pedido", f"{prefixo}do-fato-ao-pedido/"),
                              ("Como reclamar", f"{prefixo}como-reclamar/"), ("O projeto", f"{prefixo}o-projeto/")])
             + "</article>")
    _escrever(g, BASE_DIR, "Instrumentos para levar · fichas, matrizes e modelos sobre plataformas digitais · Lex Plataformae",
              "Organizador do ocorrido, ficha de qualificação, matriz de provas, guias para julgadores e para o Ministério Público, referências e autoavaliação.",
              corpo, tipo="CollectionPage", irmas=False)


# ---------- consumidor ----------

def gerar_organizador(g):
    prefixo = "../../"
    opcoes, guardar = [], []
    for nome, slugs in g.FAMILIAS_PROBLEMAS:
        ops = []
        for slug in slugs:
            p = g.PROBLEMAS.get(slug)
            if not p:
                continue
            ops.append(f'<option value="{slug}">{g.esc(p["titulo"])}</option>')
            c = p["campos"].get("guardar")
            sit = [(l, g.SITUACOES.get(l, l)) for l in p["direitos"]]
            dados = {"titulo": p["titulo"], "situacoes": [{"t": t, "u": f"{g.BASE}/direitos/{l}/"} for l, t in sit],
                     "pagina": f"{g.BASE}/problemas/{slug}/"}
            if c:
                guardar.append(f'<section class="org-guardar" data-problema="{slug}" data-info="{g.esc(json.dumps(dados, ensure_ascii=False))}">'
                               f'<p class="org-titulo"><a href="{prefixo}problemas/{slug}/">{g.esc(p["titulo"])}</a></p>'
                               f'<p class="rotulo-dado">{g.esc(c["pergunta"])}</p>'
                               + "".join(f"<p>{g.esc(x)}</p>" for x in c["paragrafos"]) + g.expansao(c["citacoes"], prefixo) + "</section>")
        if ops:
            opcoes.append(f'<optgroup label="{g.esc(nome)}">{"".join(ops)}</optgroup>')
    preserva = g.OPERAR.get("i", {}).get("citacoes", [])
    preserva = _cits(preserva, "preservação", "registros decisivos", n=1)

    def campo(rotulo, nome, linhas=None, ajuda=""):
        aj = f'<span class="ajuda" id="org-{nome}-ajuda">{ajuda}</span>' if ajuda else ""
        d = f' aria-describedby="org-{nome}-ajuda"' if ajuda else ""
        e = (f'<textarea id="org-{nome}" name="{nome}" rows="{linhas}"{d}></textarea>' if linhas
             else f'<input id="org-{nome}" name="{nome}" type="text"{d}>')
        return f'<p class="campo-form"><label for="org-{nome}">{rotulo}</label>{aj}{e}</p>'

    form = (f'<form class="form-organizador" autocomplete="off" data-mural="{prefixo}conte/#enviar">'
            f'<p class="campo-form"><label for="org-problema">Qual destes chega mais perto do que aconteceu?</label>'
            f'<select id="org-problema" name="problema"><option value="">Escolha um problema</option>{"".join(opcoes)}</select></p>'
            + campo("Empresa", "empresa", ajuda="A empresa dona da plataforma, como aparece para você.")
            + campo("Plataforma ou serviço", "plataforma", ajuda="O jogo, o aplicativo, a loja ou o site.")
            + campo("Quando começou?", "quando", ajuda="A data ou o período, como você lembra.")
            + campo("O que aconteceu?", "ocorrido", linhas=7, ajuda="Em ordem, com as datas que lembrar.")
            + campo("O que você já tentou?", "tentativas", linhas=4, ajuda="Suporte, chat, e-mail, protocolo, Procon.")
            + campo("Como está hoje?", "situacao", linhas=3)
            + campo("O que você quer que a empresa faça?", "pedido", linhas=4, ajuda="Devolver o acesso, restaurar o item, explicar o motivo, devolver o dinheiro.")
            + '<p class="caixa-form"><input type="checkbox" id="org-registros" name="registros" value="1" checked>'
              '<label for="org-registros">Pedir também que a empresa preserve e mostre os registros da minha conta ligados ao caso</label></p>'
            + '<p><button type="submit" class="botao">Montar a reclamação</button></p></form>')
    saida = ('<section class="ext org-saida" hidden><h2 class="pergunta-secao" id="reclamacao">A sua reclamação</h2>'
             '<p>O texto abaixo pode ser corrigido à vontade antes de copiar. Ele serve para o canal da empresa, para o Procon e para o consumidor.gov.br.</p>'
             '<p class="campo-form"><label for="org-texto">Texto da reclamação</label><textarea id="org-texto" rows="18"></textarea></p>'
             '<div class="acoes"><button type="button" class="botao org-copiar">Copiar o texto</button>'
             '<button type="button" class="botao org-mural">Levar o relato ao mural</button>'
             f'<a class="botao" href="{prefixo}como-reclamar/">Onde reclamar</a></div>'
             '<p class="org-status" role="status" aria-live="polite"></p></section>')
    script = ("<script>(function(){var f=document.querySelector('.form-organizador');if(!f)return;var sel=f.querySelector('#org-problema');"
              "var gs=document.querySelectorAll('.org-guardar');var aviso=document.querySelector('.org-escolha');"
              "function mostrar(){var v=sel.value;gs.forEach(function(s){s.hidden=!!v&&s.dataset.problema!==v});if(aviso)aviso.hidden=!v}"
              "sel.addEventListener('change',mostrar);mostrar();"
              "function val(n){var e=f.elements[n];return e?(e.type==='checkbox'?e.checked:e.value.trim()):''}"
              "f.addEventListener('submit',function(e){e.preventDefault();var info=null;gs.forEach(function(s){if(s.dataset.problema===sel.value)info=JSON.parse(s.dataset.info)});"
              "var L=[];L.push('Reclamação'+(val('empresa')?' contra '+val('empresa'):'')+(val('plataforma')?', '+val('plataforma'):''));L.push('');"
              "if(info){L.push('Assunto. '+info.titulo);L.push('')}"
              "if(val('quando')){L.push('Desde quando. '+val('quando'));L.push('')}"
              "if(val('ocorrido')){L.push('O que aconteceu');L.push(val('ocorrido'));L.push('')}"
              "if(val('tentativas')){L.push('O que já tentei');L.push(val('tentativas'));L.push('')}"
              "if(val('situacao')){L.push('Como está hoje');L.push(val('situacao'));L.push('')}"
              "L.push('O que peço');if(val('pedido'))L.push(val('pedido'));"
              "if(val('registros'))L.push('Peço também que a empresa preserve e me apresente os registros da minha conta relacionados a este caso, como histórico de compras, avisos, punições e mudanças, porque eles ficam em poder dela.');"
              "L.push('');L.push('Peço resposta por escrito, com o motivo de cada decisão.');"
              "if(info&&info.situacoes.length){L.push('');L.push('Para entender os direitos envolvidos');info.situacoes.forEach(function(s){L.push(s.t+'. '+s.u)});L.push(info.pagina)}"
              "var o=document.querySelector('.org-saida');o.hidden=false;var t=document.getElementById('org-texto');t.value=L.join('\\n');o.querySelector('h2').focus&&o.scrollIntoView({behavior:'smooth'})});"
              "var st=document.querySelector('.org-status');"
              "document.querySelector('.org-copiar').addEventListener('click',function(){var t=document.getElementById('org-texto');t.select();"
              "(navigator.clipboard?navigator.clipboard.writeText(t.value):Promise.reject()).then(function(){st.textContent='Texto copiado.'},function(){try{document.execCommand('copy');st.textContent='Texto copiado.'}catch(x){st.textContent='Selecione o texto e copie.'}})});"
              "document.querySelector('.org-mural').addEventListener('click',function(){"
              "var d={empresa:val('empresa'),plataforma:val('plataforma'),ocorrido:(val('quando')?'Desde '+val('quando')+'. ':'')+val('ocorrido'),tentativas:val('tentativas'),situacao:val('situacao')};"
              "try{sessionStorage.setItem('lexp-organizador',JSON.stringify(d))}catch(x){}location.href=f.dataset.mural})"
              "})()</script>")
    corpo = ('<article class="folha levar-pagina organizador-pagina">'
             + _cabeca(g, "Organizador do ocorrido", "O que aconteceu, o que guardar e o que pedir, num texto só.", prefixo)
             + '<section class="ext abertura-problema"><p>O organizador põe a sua história na ordem que uma reclamação precisa e mostra que registros vale guardar no seu tipo de problema. '
               'Tudo fica no seu aparelho. Nada do que você escreve aqui é enviado, e o texto some quando a página fecha.</p></section>'
             + f'<section class="ext"><h2 class="pergunta-secao" id="contar">O que aconteceu com você?</h2>{form}</section>'
             + saida
             + f'<section class="ext"><h2 class="pergunta-secao" id="guardar">O que vale guardar?</h2>'
               f'<p class="org-escolha" hidden>Abaixo está o que vale guardar no problema escolhido. Para ver todos de novo, basta voltar à primeira opção da lista.</p>'
               + "".join(guardar) + "</section>"
             + f'<section class="ext"><h2 class="pergunta-secao" id="registros">Por que pedir os registros?</h2>'
               '<p>Muito do que decide um conflito com plataforma fica guardado com a própria empresa, como o histórico da conta, as mudanças e as punições. '
               'Por isso a reclamação pode pedir que ela preserve e mostre esses registros.</p>' + g.expansao(preserva, prefixo) + "</section>"
             + _acoes(g)
             + g.saidas_html([("Como reclamar", f"{prefixo}como-reclamar/"), ("Compartilhe sua experiência", f"{prefixo}conte/"),
                              ("Isso já vale na Justiça?", f"{prefixo}aviso/"), (g.TITULO_PROBLEMAS, f"{prefixo}problemas/")])
             + "</article>" + script)
    _escrever(g, BASE_DIR + "organizador/", "Organizador do ocorrido · monte a sua reclamação contra uma plataforma digital · Lex Plataformae",
              "Ponha em ordem o que aconteceu, veja o que guardar e monte a reclamação para a empresa, o Procon ou o consumidor.gov.br.", corpo)


# ---------- quem opera o direito ----------

ELEMENTOS = [
    ("econômico-funcional", "Há um núcleo de utilidade identificável, prometido e fruído como adquirido, que a oferta e o modo de uso permitem reconstruir."),
    ("estrutural", "A utilidade se realiza como posição de fruição sustentada no tempo, e não como evento que se esgota."),
    ("infraestrutural", "A utilidade depende de condições que a plataforma governa por execução contínua, como acesso, permanência, visibilidade, circulação e sanção."),
    ("de relevância jurídica", "É possível degradar o feixe de modo persistente e substantivo sem cortar o acesso por inteiro."),
]
LIMITES = [
    "Acesso pontual, sem posição de fruição sustentada.",
    "Plataforma que funciona só como canal ou vitrine, sem governar a utilidade adquirida.",
    "Mudança só de aparência, quando o valor simbólico é acessório ao núcleo do feixe.",
    "Variação ordinária do serviço, como atualização, ajuste de interface, medida antiabuso e moderação regular.",
    "Conflito cujo núcleo é outro, que o CDC comum já resolve, como vício pontual, cobrança indevida ou oferta descumprida.",
]


def _secao_aviso(g, campo_):
    for s in (g.AVISO or {}).get("secoes", []):
        if s["campo"] == campo_:
            return s
    return None


def gerar_ficha(g):
    prefixo = "../../"
    req = _secao_aviso(g, "requisitos")
    cits_a = g.OPERAR.get("a", {}).get("citacoes", [])
    el = "".join(f'<li class="ficha-item"><input type="checkbox" id="el-{k}" data-grupo="el"><label for="el-{k}"><b>Elemento {g.esc(n)}.</b> {g.esc(t)}</label></li>'
                 for k, (n, t) in enumerate(ELEMENTOS, 1))
    li = "".join(f'<li class="ficha-item"><input type="checkbox" id="li-{k}" data-grupo="li"><label for="li-{k}"><b>Limite {k}.</b> {g.esc(t)}</label></li>'
                 for k, t in enumerate(LIMITES, 1))
    script = ("<script>(function(){var r=document.querySelector('.ficha-leitura');if(!r)return;var cs=document.querySelectorAll('.ficha-oic input');"
              "function ler(){var el=0,li=0;cs.forEach(function(c){if(c.checked){c.dataset.grupo==='el'?el++:li++}});"
              "r.textContent=li?'Um limite marcado afasta o regime do OIC. O caso segue pela proteção comum do consumidor ou, fora do consumo, pelo Código Civil.':"
              "(el===4?'Os quatro elementos estão presentes e nenhum limite incide. A qualificação abre os filtros seguintes do regime, mas não decide o caso sozinha.':"
              "'Faltam '+(4-el)+' dos quatro elementos. Eles precisam estar presentes ao mesmo tempo.')}"
              "cs.forEach(function(c){c.addEventListener('change',ler)});ler();r.hidden=false})()</script>")
    corpo = ('<article class="folha levar-pagina ficha-pagina">'
             + _cabeca(g, "Ficha de qualificação do OIC", "Os quatro elementos cumulativos e os cinco limites, para marcar caso a caso.", prefixo)
             + '<section class="ext abertura-problema"><p>A incidência do regime se decide por elementos que se podem verificar, todos presentes ao mesmo tempo, e por uma borda negativa que impede o regime de invadir conflitos que já têm resposta. '
               'A ficha serve para conferir os dois lados antes de qualificar o objeto.</p></section>'
             + '<form class="ficha-oic" onsubmit="return false">'
             + f'<section class="ext"><h2 class="pergunta-secao" id="elementos">Os quatro elementos estão presentes?</h2><ol class="ficha-lista">{el}</ol>'
             + (g.expansao(req["citacoes"][:3], prefixo) if req else "") + "</section>"
             + f'<section class="ext"><h2 class="pergunta-secao" id="limites">Algum limite afasta o regime?</h2><ol class="ficha-lista">{li}</ol>'
             + g.expansao(_cits(cits_a, "limite", n=5), prefixo) + "</section></form>"
             + '<p class="ficha-leitura ext" role="status" aria-live="polite" hidden></p>'
             + f'<section class="ext"><h2 class="pergunta-secao" id="depois">E depois da qualificação?</h2>'
               '<p>Qualificado o objeto, a controvérsia não pode ser encerrada pela alegação de mera prestação de serviço ou de simples licença. Os filtros seguintes dizem que dever a plataforma tinha, que prova se exige e que resposta cabe, e estão nas onze situações.</p>'
             + g.expansao(_cits(cits_a, "filtros subsequentes", n=1), prefixo)
             + f'<p>Fora da categoria, a proteção continua. A relação de consumo segue pelo CDC comum, e quem depende da plataforma sem ser consumidor tem o regime do Código Civil, explicado em <a href="{prefixo}alem-do-consumo/">Além do consumo</a>.</p></section>'
             + _acoes(g, f'<a class="botao" href="{prefixo}roteiro/">As onze situações</a>')
             + g.saidas_html([("Matriz de provas", "../matriz-de-provas/"), ("Guia de incidência para o julgador", "../guia-julgador/"),
                              ("O que você comprou, afinal?", f"{prefixo}doutrina/")])
             + "</article>" + script)
    _escrever(g, BASE_DIR + "ficha-oic/", "Ficha de qualificação do OIC · elementos e limites do regime · Lex Plataformae",
              "Os quatro elementos cumulativos do Objeto Imaterial de Consumo e os cinco limites que afastam o regime, numa ficha para marcar e imprimir.", corpo, camada="interna")


def _tabela(g, colunas, linhas, classe):
    cab = "".join(f'<th scope="col">{g.esc(c)}</th>' for c in colunas)
    corpo = ""
    for l, celulas in linhas:
        corpo += (f'<tr><th scope="row"><a href="../../roteiro/{l}/">{g.esc(g.SITUACOES.get(l, l))}</a></th>'
                  + "".join(f"<td>{''.join(f'<p>{g.esc(p)}</p>' for p in c)}</td>" for c in celulas) + "</tr>")
    return f'<div class="tabela-rolagem"><table class="{classe}"><thead><tr><th scope="col">Situação</th>{cab}</tr></thead><tbody>{corpo}</tbody></table></div>'


def gerar_matriz_provas(g):
    prefixo = "../../"
    linhas, cits = [], []
    for l in g.LETRAS_DIREITOS:
        o = g.OPERAR.get(l, {})
        linhas.append((l, [o.get("demonstrar", []), g.DIREITOS[l].get("mostrar", [])]))
        cits += _cits(o.get("citacoes", []), "prova mínima", n=1)
    i_cits = _cits(g.OPERAR.get("i", {}).get("citacoes", []), "registros decisivos", "preservação", n=1)
    corpo = ('<article class="folha levar-pagina matriz-pagina">'
             + _cabeca(g, "Matriz de provas", "O que demonstrar em cada situação, e com que registros.", prefixo)
             + '<section class="ext abertura-problema"><p>Cada situação tem uma prova mínima, que é o que basta para o caso andar. '
               'A matriz põe as onze lado a lado, com o que o operador precisa demonstrar e com os registros que o consumidor costuma ter à mão.</p></section>'
             + '<section class="ext"><h2 class="pergunta-secao" id="matriz">O que demonstrar em cada situação?</h2>'
             + _tabela(g, ["O que demonstrar", "O que o consumidor costuma ter"], linhas, "matriz-tabela")
             + g.expansao(cits, prefixo) + "</section>"
             + '<section class="ext"><h2 class="pergunta-secao" id="com-a-empresa">E a prova que fica com a empresa?</h2>'
               '<p>Logs, históricos de versão, transações, parâmetros de interface e comunicações de mudança tendem a ficar com o fornecedor. '
               'Por isso a operação do regime vem acompanhada de pedidos de preservação e de exibição da documentação mínima do fornecimento.</p>'
             + g.expansao(i_cits, prefixo)
             + f'<p><a href="{prefixo}roteiro/i/">Como provar quando a prova está com a plataforma</a></p></section>'
             + _acoes(g)
             + g.saidas_html([("Ficha de qualificação do OIC", "../ficha-oic/"), ("Matriz de investigação para o Ministério Público", "../matriz-mp/"),
                              ("Do fato ao pedido", f"{prefixo}do-fato-ao-pedido/")])
             + "</article>")
    _escrever(g, BASE_DIR + "matriz-de-provas/", "Matriz de provas · o que demonstrar em conflitos com plataformas · Lex Plataformae",
              "As onze situações do regime lado a lado, com o que precisa ser demonstrado e os registros que o consumidor costuma ter.", corpo, camada="interna")


def gerar_roteiro_magistrado(g):
    prefixo = "../../"
    rep = _secao_aviso(g, "representacao")
    seq = _cits(rep["citacoes"], "sequência reiterável", n=1) if rep else []
    blocos = []
    for l in g.LETRAS_DIREITOS:
        o = g.OPERAR.get(l, {})
        blocos.append(f'<li class="regime-dever"><h3><a href="{prefixo}roteiro/{l}/">{g.esc(g.SITUACOES.get(l, l))}</a></h3>'
                      f'<p class="rotulo-dado">{g.esc(g.CAMPOS_OPERAR["fundamento"])}</p>' + "".join(f"<p>{g.esc(x)}</p>" for x in o.get("fundamento", []))
                      + f'<p class="rotulo-dado">{g.esc(g.CAMPOS_OPERAR["cuidados"])}</p>' + "".join(f"<p>{g.esc(x)}</p>" for x in o.get("cuidados", []))
                      + "</li>")
    corpo = ('<article class="folha levar-pagina guia-julgador">'
             + _cabeca(g, "Guia de incidência para o julgador", "A sequência que torna o conflito decidível, e em cada situação o fundamento e o que conferir.", prefixo)
             + '<section class="ext abertura-problema"><p>O guia segue a ordem em que o conflito se torna decidível. Parte do mecanismo de governança predominante e da fricção que ele produz, identifica a vulnerabilidade central, fixa o padrão de prova e aponta a consequência possível. '
               'O quadro orienta a decisão, mas não a mecaniza. Serve a quem julga no Judiciário e a quem decide nas instâncias administrativas, como o Procon.</p>' + g.expansao(seq, prefixo) + "</section>"
             + '<section class="ext"><h2 class="pergunta-secao" id="portao">O objeto entra no regime?</h2>'
               f'<p>A primeira pergunta é a qualificação, pelos quatro elementos cumulativos e pelos cinco limites da <a href="../ficha-oic/">ficha de qualificação do OIC</a>. '
               'Sem ela, os parâmetros seguintes perdem aderência.</p></section>'
             + f'<section class="ext regime-bloco"><h2 class="pergunta-secao" id="situacoes">O que conferir em cada situação?</h2><ol class="regime-deveres">{"".join(blocos)}</ol></section>'
             + _acoes(g, f'<a class="botao" href="{prefixo}roteiro/parametros/">Os parâmetros, em texto integral</a>')
             + g.saidas_html([("Matriz de provas", "../matriz-de-provas/"), ("Objeções e limites do regime", f"{prefixo}objecoes/"),
                              ("Situações", f"{prefixo}roteiro/")])
             + "</article>")
    _escrever(g, BASE_DIR + "guia-julgador/", "Guia de incidência para o julgador · regime do OIC · Lex Plataformae",
              "A sequência decisória do regime do OIC e, em cada uma das onze situações, o fundamento jurídico e os pressupostos a conferir.", corpo, camada="interna")


def gerar_matriz_mp(g):
    prefixo = "../../"
    secs = {c: _secao_aviso(g, c) for c in ("coletiva", "legitimados", "pedidos", "representacao")}
    linhas = []
    for l in g.LETRAS_DIREITOS:
        o = g.OPERAR.get(l, {})
        linhas.append((l, [o.get("fatos", [])[:1], o.get("demonstrar", [])]))

    def sec(c, ident):
        s = secs.get(c)
        if not s:
            return ""
        return (f'<section class="ext"><h2 class="pergunta-secao" id="{ident}">{g.esc(s["pergunta"])}</h2>'
                + "".join(f"<p>{g.esc(x)}</p>" for x in s["paragrafos"]) + g.expansao(s["citacoes"][:2], prefixo) + "</section>")

    corpo = ('<article class="folha levar-pagina matriz-pagina">'
             + _cabeca(g, "Matriz de investigação para o Ministério Público", "O que indica um padrão, que registros pedir e o que uma representação útil leva.", prefixo)
             + '<section class="ext abertura-problema"><p>Em ambientes de plataforma, a lesão costuma vir do próprio desenho do serviço, e por isso se repete. '
               'A matriz organiza a investigação pelas onze situações, com os sinais de padrão e os registros que costumam ficar com o fornecedor.</p></section>'
             + sec("coletiva", "coletiva")
             + '<section class="ext"><h2 class="pergunta-secao" id="matriz">Que sinais e que registros procurar?</h2>'
             + _tabela(g, ["Sinais de padrão", "O que demonstrar"], linhas, "matriz-tabela") + "</section>"
             + sec("representacao", "representacao") + sec("pedidos", "pedidos") + sec("legitimados", "legitimados")
             + _acoes(g, f'<a class="botao" href="{prefixo}aviso/">Isso já vale na Justiça?</a>')
             + g.saidas_html([("Matriz de provas", "../matriz-de-provas/"), ("Mural de relatos", f"{prefixo}mural/"),
                              ("Como reclamar", f"{prefixo}como-reclamar/")])
             + "</article>")
    _escrever(g, BASE_DIR + "matriz-mp/", "Matriz de investigação para o Ministério Público · plataformas digitais · Lex Plataformae",
              "Sinais de padrão, registros a pedir, o que leva uma representação útil e os pedidos da tutela coletiva em conflitos com plataformas.", corpo, camada="interna")


# ---------- pesquisa ----------

BIBTEX = """@phdthesis{andrade2026oic,
  author  = {Andrade, Victor Luiz Pereira de},
  title   = {Do regime jurídico do Objeto Imaterial de Consumo (OIC) sob a Lex Plataformae: a tutela da vulnerabilidade semiótica do consumidor à luz da ordem constitucional e econômica do Brasil},
  school  = {Universidade Estadual Paulista ``Júlio de Mesquita Filho'', Faculdade de Ciências Humanas e Sociais},
  address = {Franca},
  year    = {2026},
  pages   = {829},
  type    = {Tese (Doutorado em Direito)},
  url     = {https://hdl.handle.net/11449/325020},
  note    = {Pesquisa com apoio da CAPES, processo 88887.670298/2022-00}
}

@misc{lexplataformae,
  author       = {Andrade, Victor L. P.},
  title        = {Lex Plataformae},
  howpublished = {\\url{https://lexplataformae.com.br/}},
  year         = {2026},
  note         = {Licença CC BY 4.0. Acesso em: [data]}
}
"""

RIS = """TY  - THES
AU  - Andrade, Victor Luiz Pereira de
TI  - Do regime jurídico do Objeto Imaterial de Consumo (OIC) sob a Lex Plataformae
T2  - a tutela da vulnerabilidade semiótica do consumidor à luz da ordem constitucional e econômica do Brasil
PY  - 2026
PB  - Universidade Estadual Paulista "Júlio de Mesquita Filho"
CY  - Franca
M3  - Tese (Doutorado em Direito)
SP  - 829
UR  - https://hdl.handle.net/11449/325020
LA  - pt
ER  -

TY  - ELEC
AU  - Andrade, Victor L. P.
TI  - Lex Plataformae
PY  - 2026
UR  - https://lexplataformae.com.br/
LA  - pt
ER  -
"""


def gerar_pesquisa(g):
    prefixo = "../../"
    destino = g.SAIDA / BASE_DIR / "pesquisa"
    destino.mkdir(parents=True, exist_ok=True)
    (destino / "lexplataformae.bib").write_text(BIBTEX, encoding="utf-8")
    (destino / "lexplataformae.ris").write_text(RIS.replace("\n", "\r\n"), encoding="utf-8")
    dados = [("Atlas dos conceitos em JSON", f"{prefixo}dados/atlas.json", "Os nove conceitos e os derivados, com definição, página e ligações."),
             ("Epígrafes em JSON", f"{prefixo}dados/epigrafes.json", "As nove canções, com a página de cada uma."),
             ("Resumo para máquinas", f"{prefixo}llms.txt", "O site inteiro em texto, para modelos de linguagem."),
             ("Casos comentados em RSS", f"{prefixo}casos/feed.xml", "Cada caso novo, assim que entra."),
             ("Mapa do site", f"{prefixo}sitemap.xml", "Todos os endereços, nas três línguas.")]
    lista_dados = "".join(f'<li><a href="{u}"><span class="parte-titulo">{g.esc(t)}</span><span class="parte-resumo">{g.esc(r)}</span></a></li>' for t, u, r in dados)
    casos = []
    for nome, slugs in g.FAMILIAS_PROBLEMAS:
        for slug in slugs:
            p = g.PROBLEMAS.get(slug)
            c = p and p["campos"].get("caso")
            if not c:
                continue
            sit = "".join(f'<li><a href="{prefixo}roteiro/{l}/">{g.esc(g.SITUACOES.get(l, l))}</a></li>' for l in p["direitos"])
            casos.append(f'<li><p class="org-titulo"><a href="{prefixo}problemas/{slug}/">{g.esc(p["titulo"])}</a></p><p>{g.esc(c["paragrafos"][0])}</p>'
                         f'<p class="rotulo-dado">Para discutir</p><p>{g.esc(c["pergunta"])}</p>'
                         + (f'<ul class="termos-lista">{sit}</ul>' if sit else "") + "</li>")
    corpo = ('<article class="folha levar-pagina pesquisa-pagina">'
             + _cabeca(g, "Para pesquisar e ensinar", "A referência pronta, os dados abertos e casos para discutir em aula.", prefixo)
             + '<section class="ext abertura-problema"><p>O texto do site está sob a licença CC BY 4.0 e pode ser reutilizado com crédito. '
               'A tese pode ser baixada no repositório da UNESP, onde foi publicada.</p></section>'
             + '<section class="ext"><h2 class="pergunta-secao" id="referencias">Como citar?</h2>'
               f'<p>{g.REFERENCIA_TESE} Disponível em: <a href="https://hdl.handle.net/11449/325020">https://hdl.handle.net/11449/325020</a>.</p>'
               '<div class="acoes"><a class="botao" href="lexplataformae.bib" download>Baixar em BibTeX</a><a class="botao" href="lexplataformae.ris" download>Baixar em RIS</a>'
               '<a class="botao" href="https://hdl.handle.net/11449/325020">A tese no repositório</a></div>'
               '<p>Os dois arquivos trazem a tese e o site. O RIS abre no Zotero, no Mendeley e no EndNote.</p></section>'
             + f'<section class="ext"><h2 class="pergunta-secao" id="dados">Que dados estão abertos?</h2><ul class="partes problemas-lista">{lista_dados}</ul></section>'
             + f'<section class="ext"><h2 class="pergunta-secao" id="casos">Que casos levar para a aula?</h2>'
               '<p>Cada caso parte de uma situação comum e termina numa pergunta. As situações abaixo de cada um dizem onde o regime responde.</p>'
               f'<ul class="casos-aula">{"".join(casos)}</ul></section>'
             + g.saidas_html([("Caderno de pesquisa", f"{prefixo}caderno/"), ("Atlas dos conceitos", f"{prefixo}atlas/"),
                              ("Objeções e limites", f"{prefixo}objecoes/"), ("O projeto", f"{prefixo}o-projeto/")])
             + "</article>")
    _escrever(g, BASE_DIR + "pesquisa/", "Para pesquisar e ensinar · referências, dados abertos e casos · Lex Plataformae",
              "A referência da tese e do site em BibTeX e RIS, os dados abertos do projeto e casos sobre plataformas digitais para discutir em aula.", corpo, camada="ciencia")


# ---------- plataformas ----------

def gerar_autoavaliacao(g):
    prefixo = "../../"
    itens = []
    for l in g.LETRAS_DIREITOS:
        d = g.DIREITOS[l]
        if not d.get("deve"):
            continue
        nome = f"av-{l}"
        radios = "".join(f'<span class="av-op"><input type="radio" id="{nome}-{v}" name="{nome}" value="{v}"><label for="{nome}-{v}">{r}</label></span>'
                         for v, r in (("sim", "Atende"), ("parte", "Em parte"), ("nao", "Não atende"), ("na", "Não se aplica")))
        itens.append(f'<li class="av-item"><h3><a href="{prefixo}direitos/{l}/">{g.esc(d["titulo"])}</a></h3><p>{g.esc(d["deve"][0])}</p>'
                     f'<fieldset class="av-escolha"><legend class="so-leitor">{g.esc(d["titulo"])}</legend>{radios}</fieldset></li>')
    saida = next((s for s in (g.SAIDA_RESP or {}).get("secoes", []) if s["campo"] == "transicao"), None)
    if saida:
        radios = "".join(f'<span class="av-op"><input type="radio" id="av-saida-{v}" name="av-saida" value="{v}"><label for="av-saida-{v}">{r}</label></span>'
                         for v, r in (("sim", "Atende"), ("parte", "Em parte"), ("nao", "Não atende"), ("na", "Não se aplica")))
        itens.append(f'<li class="av-item"><h3><a href="{prefixo}saida-responsavel/">{g.esc(g.SAIDA_RESP["titulo"])}</a></h3><p>{g.esc(saida["paragrafos"][0])}</p>'
                     f'<fieldset class="av-escolha"><legend class="so-leitor">Saída responsável</legend>{radios}</fieldset></li>')
    script = ("<script>(function(){var f=document.querySelector('.form-autoavaliacao');if(!f)return;var r=document.querySelector('.av-leitura');"
              "function ler(){var c={sim:0,parte:0,nao:0,na:0},t=f.querySelectorAll('.av-item').length,m=0;f.querySelectorAll('input:checked').forEach(function(i){c[i.value]++;m++});"
              "r.textContent=m+' de '+t+' itens marcados. Atende em '+c.sim+', em parte em '+c.parte+', não atende em '+c.nao+'.'+(c.parte+c.nao?' Os itens em parte e os não atendidos mostram onde a governança pode mudar.':'')}"
              "f.addEventListener('change',ler);ler();r.hidden=false})()</script>")
    corpo = ('<article class="folha levar-pagina autoavaliacao-pagina">'
             + _cabeca(g, "Autoavaliação de governança", "Os deveres de quem governa uma plataforma, um a um.", prefixo)
             + '<section class="ext abertura-problema"><p>Quem desenha e opera uma plataforma pode conferir o próprio serviço pelos mesmos deveres que o site explica a quem usa. '
               'As marcações ficam só no seu aparelho e não são enviadas a ninguém.</p></section>'
             + f'<section class="ext"><h2 class="pergunta-secao" id="deveres">O serviço cumpre cada dever?</h2><form class="form-autoavaliacao" onsubmit="return false"><ol class="av-lista">{"".join(itens)}</ol></form></section>'
             + '<p class="av-leitura ext" role="status" aria-live="polite" hidden></p>'
             + '<section class="ext"><h2 class="pergunta-secao" id="responder">A sua plataforma foi citada aqui?</h2>'
               f'<p>Toda empresa citada no site pode responder e apresentar a posição oficial, pelo <a href="{prefixo}manifestacao/">caminho da plataforma</a>. A porta fica sempre aberta.</p></section>'
             + _acoes(g, f'<a class="botao" href="{prefixo}manifestacao/">Manifestar-se como plataforma</a>')
             + g.saidas_html([("Se a plataforma vai embora, quanto tempo ela deve dar?", f"{prefixo}saida-responsavel/"),
                              ("Quando a plataforma tem razão?", f"{prefixo}objecoes/"), ("O regime em uma página", f"{prefixo}regime/")])
             + "</article>" + script)
    _escrever(g, BASE_DIR + "autoavaliacao/", "Autoavaliação de governança para plataformas digitais · Lex Plataformae",
              "Os deveres de quem governa uma plataforma digital, um a um, para conferir onde o serviço já atende e onde a governança pode mudar.", corpo)


# ---------- conjunto ----------

def gerar(g):
    gerar_indice(g)
    gerar_organizador(g)
    gerar_ficha(g)
    gerar_matriz_provas(g)
    gerar_roteiro_magistrado(g)
    gerar_matriz_mp(g)
    gerar_pesquisa(g)
    gerar_autoavaliacao(g)


def urls(g):
    return [f"{g.BASE}/{BASE_DIR}"] + [f"{g.BASE}/{BASE_DIR}{s}/" for s, _, _, _ in INSTRUMENTOS]
