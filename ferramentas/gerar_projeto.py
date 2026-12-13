"""Páginas da Etapa 2 do plano de ação de 09/12/2026. O projeto, os dois caminhos e a privacidade.

O projeto (o-projeto/), o caminho do leitor (conte/, conte/meu/ e mural/), o caminho da plataforma (manifestacao/)
e a política de privacidade (privacidade/). Textos em conteudo/projeto/, no formato de alem-do-consumo.md.
Os relatos publicados vêm de dados/mural.json, que a ação .github/workflows/mural.yml traz do serviço do mural
(servicos/mural/). Acréscimo posterior à tese, por ordem do autor.

O módulo recebe o gerador do site (g) para usar pagina(), esc() e as constantes, e não repete nada dele.
`python3 ferramentas/gerar_projeto.py mural` refaz só o mural, para a ação do GitHub, sem gerar o site inteiro.
"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
DATA = "09/12/2026"
DATA_LONGA = "9 de dezembro de 2026"
MURAL_JSON = RAIZ / "dados" / "mural.json"

PAGINAS = {
    "o-projeto": ("o-projeto.md", "O que é este projeto · pesquisa sobre plataformas digitais, licença e como colaborar · Lex Plataformae",
                  "Para que serve este site, que compromissos assume, como recebe críticas, como colaborar e em que condições o conteúdo pode ser reutilizado."),
    "conte": ("conte.md", "Compartilhe sua experiência · mural de relatos sobre plataformas digitais · Lex Plataformae",
              "Conte o problema que você teve com uma plataforma digital e escolha publicar com nome, sem nome ou enviar só ao pesquisador."),
    "mural": ("mural.md", "Mural de relatos · o que as plataformas tomaram de quem conta aqui · Lex Plataformae",
              "Relatos de quem perdeu conta, item, saldo ou acesso numa plataforma digital, com a resposta das empresas citadas."),
    "manifestacao": ("manifestacao.md", "Manifestação das plataformas · direito de resposta e posição oficial · Lex Plataformae",
                     "Empresas citadas podem responder a cada relato e apresentar a posição oficial, com os documentos que comprovam quem fala por elas."),
    "privacidade": ("privacidade.md", "Política de privacidade · Lex Plataformae",
                    "Que dados o site e os formulários do mural guardam, para quê, por quanto tempo e como pedir acesso, correção ou exclusão."),
}

LIGACOES = {"Como reclamar": "como-reclamar/", "página Sobre": "autor/", "Situações": "roteiro/", "Doutrina": "doutrina/",
            "política de privacidade": "privacidade/", "mural": "mural/", "contato do projeto": "mailto:"}

RESOLVIDO = {"sim": "Resolvido", "nao": "Não resolvido", "em-parte": "Resolvido em parte", "nao-sei": "Situação não informada"}


def carregar(g, nome):
    return g.carregar_alem_do_consumo("projeto/" + nome)


def texto_html(g, t, prefixo, usados):
    """Escapa o texto e liga a primeira menção de cada nome conhecido na seção."""
    h = g.esc(t)
    for nome, alvo in LIGACOES.items():
        if nome in usados or nome not in h:
            continue
        href = f"mailto:{g.EMAIL_PROJETO}" if alvo == "mailto:" else prefixo + alvo
        h = h.replace(nome, f'<a href="{href}">{nome}</a>', 1)
        usados.add(nome)
    return h


def secao_html(g, x, prefixo, depois=""):
    usados = set()
    blocos, lista = [], []
    for p in x["paragrafos"]:
        if p.startswith("- "):
            lista.append(f"<li>{texto_html(g, p[2:], prefixo, usados)}</li>")
            continue
        if lista:
            blocos.append('<ul class="lista-projeto">' + "".join(lista) + "</ul>")
            lista = []
        blocos.append(f"<p>{texto_html(g, p, prefixo, usados)}</p>")
    if lista:
        blocos.append('<ul class="lista-projeto">' + "".join(lista) + "</ul>")
    return (f'<section class="ext projeto-{x["campo"]}"><h2 class="pergunta-secao" id="{x["campo"]}">{g.esc(x["pergunta"])}</h2>'
            + "".join(blocos) + depois + "</section>")


def cabeca(g, A, prefixo, sobrelinha):
    return (f'<p class="sobrelinha-ext">{sobrelinha} · {g.marca_acrescimo(DATA, "Página acrescentada em " + DATA_LONGA + ".")}</p>'
            f'<header class="folha-cabeca ext-cabeca"><h1>{g.esc(A["titulo"])}</h1></header>'
            f'<section class="ext abertura-problema">' + "".join(f"<p>{g.esc(t)}</p>" for t in A["abertura"]) + "</section>")


def jsonld(g, A, caminho, tipo="WebPage"):
    return {"@context": "https://schema.org", "@type": tipo, "name": A["titulo"], "inLanguage": "pt-BR", "url": f"{g.BASE}/{caminho}",
            "dateModified": "2026-12-09", "license": g.LICENCA_URL, "isPartOf": {"@type": "WebSite", "name": "Lex Plataformae", "url": g.BASE + "/"}}


def escrever(g, caminho, titulo, descricao, corpo, ld, imagem=None):
    destino = g.SAIDA / caminho
    destino.mkdir(parents=True, exist_ok=True)
    prefixo = "../" * caminho.strip("/").count("/") + "../"
    (destino / "index.html").write_text(g.pagina(titulo, descricao, corpo, prefixo, caminho, ld, camada="mista", imagem=imagem, lei=False), encoding="utf-8")


# ---------- formulários ----------

def campo(rotulo, nome, tipo="text", ajuda="", obrigatorio=False, limite=None, linhas=None, valor=""):
    req = " required" if obrigatorio else ""
    lim = f' maxlength="{limite}"' if limite else ""
    aj = f'<span class="ajuda" id="{nome}-ajuda">{ajuda}</span>' if ajuda else ""
    desc = f' aria-describedby="{nome}-ajuda"' if ajuda else ""
    if linhas:
        entrada = f'<textarea id="{nome}" name="{nome}" rows="{linhas}"{lim}{req}{desc}></textarea>'
    else:
        entrada = f'<input id="{nome}" name="{nome}" type="{tipo}"{lim}{req}{desc} value="{valor}">'
    return f'<p class="campo-form"><label for="{nome}">{rotulo}</label>{aj}{entrada}</p>'


def caixa(nome, rotulo, marcada=False, obrigatoria=False):
    return (f'<p class="caixa-form"><input type="checkbox" id="{nome}" name="{nome}" value="1"{" checked" if marcada else ""}{" required" if obrigatoria else ""}>'
            f'<label for="{nome}">{rotulo}</label></p>')


def escolha(nome, rotulo, opcoes, marcada):
    itens = "".join(f'<p class="caixa-form"><input type="radio" id="{nome}-{v}" name="{nome}" value="{v}"{" checked" if v == marcada else ""}>'
                    f'<label for="{nome}-{v}">{r}</label></p>' for v, r in opcoes)
    return f'<fieldset class="escolha-form"><legend>{rotulo}</legend>{itens}</fieldset>'


ARMADILHA = ('<p class="armadilha" aria-hidden="true"><label for="site_pessoal">Deixe em branco</label>'
             '<input id="site_pessoal" name="site_pessoal" type="text" tabindex="-1" autocomplete="off"></p>')


def script_envio(api, voltar):
    """Envio pelo script, com a resposta na própria página. Sem script, o formulário vai ao serviço e volta com o resultado no endereço."""
    return ("<script>(function(){var f=document.querySelector('form.form-mural');if(!f)return;var s=f.querySelector('.form-status');"
            # O que a pessoa organizou no Organizador do ocorrido (para-levar/organizador/) chega aqui pelo sessionStorage, só
            # quando ela aperta Levar o relato ao mural, e é apagado logo depois. Etapa 5 do plano de 09/12/2026.
            "try{var o=JSON.parse(sessionStorage.getItem('lexp-organizador')||'null');if(o&&f.dataset.rota==='/relato'){sessionStorage.removeItem('lexp-organizador');"
            "Object.keys(o).forEach(function(k){var e=f.elements[k];if(e&&o[k]&&!e.value)e.value=o[k]})}}catch(x){}"
            "var q=new URLSearchParams(location.search);if(q.get('enviado')){mostrar(q.get('enviado'),(location.hash.match(/chave=([a-z0-9]+)/)||[])[1])}"
            "if(q.get('erro')){s.textContent='O envio não foi concluído. Confira os campos e tente de novo.'}"
            "function mostrar(id,chave){f.hidden=true;var ok=document.querySelector('.form-ok');ok.hidden=false;"
            "if(chave){var a=ok.querySelector('.link-secreto');var u=location.origin+'" + voltar + "meu/#id='+id+'&chave='+chave;a.href=u;a.textContent=u;ok.querySelector('.guardar').hidden=false}"
            "ok.focus()}"
            "f.addEventListener('submit',function(e){e.preventDefault();s.textContent='Enviando…';var d={};new FormData(f).forEach(function(v,k){d[k]=v});"
            f"fetch('{api}'+f.dataset.rota,{{method:'POST',headers:{{'Content-Type':'application/json'}},body:JSON.stringify(d)}})"
            ".then(function(r){return r.json()}).then(function(r){if(r.ok){mostrar(r.id,r.token)}else{s.textContent=(r.erros||[r.erro||'O envio não foi concluído.']).join(' ')}})"
            ".catch(function(){s.textContent='Não foi possível enviar agora. Tente de novo em alguns minutos.'})})})()</script>")


def form_relato(g, prefixo):
    api = g.MURAL_API
    if not api:
        return (f'<section class="ext form-fechado"><h2 class="pergunta-secao" id="enviar">Onde envio o meu relato?</h2>'
                f'<p>O formulário abre em breve. Até lá, quem quiser pode enviar o relato só ao pesquisador, pelo e-mail <a href="mailto:{g.EMAIL_PROJETO}">{g.EMAIL_PROJETO}</a>. Nada enviado por e-mail é publicado.</p></section>')
    return (f'<section class="ext"><h2 class="pergunta-secao" id="enviar">O que aconteceu?</h2>'
            f'<form class="form-mural" method="post" action="{api}/relato" data-rota="/relato">'
            + escolha("exibicao", "Como o relato deve aparecer?", [("anonimo", "Publicar sem o meu nome"), ("nome", "Publicar com o meu nome"), ("pesquisador", "Enviar só ao pesquisador, sem publicar")], "anonimo")
            + campo("Nome que deve aparecer", "nome", ajuda="Só quando você escolhe publicar com o nome.", limite=80)
            + campo("Empresa", "empresa", ajuda="A empresa dona da plataforma, como aparece para você.", limite=120)
            + campo("Plataforma ou serviço", "plataforma", ajuda="O jogo, o aplicativo, a loja ou o site.", limite=120)
            + campo("O que aconteceu?", "ocorrido", obrigatorio=True, limite=6000, linhas=8, ajuda="Conte em ordem, com as datas que lembrar. Não escreva nome de pessoa, documento nem número de conta.")
            + campo("O que você já tentou?", "tentativas", limite=3000, linhas=4, ajuda="Suporte, Procon, consumidor.gov.br, Juizado, outro caminho.")
            + campo("Como está hoje?", "situacao", limite=2000, linhas=3)
            + '<p class="campo-form"><label for="resolvido">O problema foi resolvido?</label><select id="resolvido" name="resolvido">'
            + "".join(f'<option value="{v}"{" selected" if v == "nao-sei" else ""}>{r}</option>' for v, r in (("nao", "Não"), ("em-parte", "Em parte"), ("sim", "Sim"), ("nao-sei", "Prefiro não dizer")))
            + "</select></p>"
            + campo("E-mail", "email", tipo="email", limite=200, ajuda="Opcional. Nunca aparece no site.")
            + ARMADILHA
            + caixa("maior_idade", "Tenho 18 anos ou mais. Só é preciso para publicar.")
            + caixa("aceite_licenca", f'Aceito que o relato publicado siga a licença <a href="{g.LICENCA_URL}">CC BY 4.0</a>, com crédito ao meu nome ou a uma pessoa anônima. Só é preciso para publicar.')
            + caixa("aceite_privacidade", f'Li a <a href="{prefixo}privacidade/">política de privacidade</a> e concordo com o uso dos dados que ela descreve.', obrigatoria=True)
            + '<p><button type="submit" class="botao">Enviar o relato</button></p><p class="form-status" role="status" aria-live="polite"></p></form>'
            + '<div class="form-ok" tabindex="-1" hidden><p><b>Recebido.</b> Obrigado por contar. Se você escolheu publicar, o relato aparece no mural depois da leitura.</p>'
            + '<p class="guardar" hidden>Guarde este link. Por ele você retira o relato ou conta como a história terminou. O site não consegue mandá-lo de novo.</p>'
            + '<p><a class="link-secreto" href="#"></a></p></div></section>' + script_envio(api, "/conte/"))


def form_manifestacao(g, prefixo):
    api = g.MURAL_API
    if not api:
        return (f'<section class="ext form-fechado"><h2 class="pergunta-secao" id="enviar">Onde envio a manifestação?</h2>'
                f'<p>O formulário abre em breve. Até lá, a manifestação e os documentos vão ao e-mail <a href="mailto:{g.EMAIL_PROJETO}">{g.EMAIL_PROJETO}</a>.</p></section>')
    return (f'<section class="ext"><h2 class="pergunta-secao" id="enviar">Qual é a manifestação?</h2>'
            f'<form class="form-mural" method="post" action="{api}/manifestacao" data-rota="/manifestacao">'
            + escolha("como", "Você fala como", [("pessoa", "Pessoa, com o próprio nome"), ("empresa", "Empresa, com a comprovação do selo")], "pessoa")
            + campo("Relato a que responde", "relato_id", limite=20, ajuda="O código que aparece no relato do mural. Deixe em branco para uma posição geral.")
            + campo("Seu nome", "nome", obrigatorio=True, limite=80)
            + campo("Cargo ou vínculo", "cargo", limite=120, ajuda="Funcionário, ex-funcionário, advogado, diretor.")
            + campo("Empresa", "empresa", obrigatorio=True, limite=120)
            + campo("E-mail", "email", tipo="email", obrigatorio=True, limite=200, ajuda="Para a posição oficial, do domínio da empresa. Não aparece no site.")
            + campo("Manifestação", "texto", obrigatorio=True, limite=8000, linhas=8)
            + ARMADILHA
            + caixa("aceite_licenca", f'Autorizo a publicação nos termos da licença <a href="{g.LICENCA_URL}">CC BY 4.0</a> e li a <a href="{prefixo}privacidade/">política de privacidade</a>.', obrigatoria=True)
            + '<p><button type="submit" class="botao">Enviar a manifestação</button></p><p class="form-status" role="status" aria-live="polite"></p></form>'
            + '<div class="form-ok" tabindex="-1" hidden><p><b>Recebida.</b> A manifestação será publicada depois da conferência. Para o selo, envie os documentos ao contato do projeto com o código desta manifestação.</p>'
            + '<p class="guardar" hidden></p><p><a class="link-secreto" hidden href="#"></a></p></div></section>'
            + "<script>(function(){var r=new URLSearchParams(location.search).get('relato');var i=document.getElementById('relato_id');if(r&&i)i.value=r.replace(/[^a-z0-9]/g,'')})()</script>"
            + script_envio(api, "/manifestacao/"))


# ---------- páginas ----------

def gerar_projeto(g, A, prefixo):
    secoes = []
    for x in A["secoes"]:
        depois = ""
        if x["campo"] == "caminhos":
            depois = ('<div class="caminhos-projeto">'
                      f'<nav class="caminho-projeto" aria-label="O caminho de quem passou pelo problema"><p class="rotulo-ext">Passei por isso</p><ul class="partes-curtas">'
                      f'<li><a href="{prefixo}conte/">Compartilhe sua experiência</a></li><li><a href="{prefixo}mural/">Leia o mural</a></li>'
                      f'<li><a href="{prefixo}problemas/">{g.esc(g.TITULO_PROBLEMAS)}</a></li></ul></nav>'
                      f'<nav class="caminho-projeto" aria-label="O caminho de quem fala por uma plataforma"><p class="rotulo-ext">Falo por uma plataforma</p><ul class="partes-curtas">'
                      f'<li><a href="{prefixo}manifestacao/">Responder ou apresentar a posição da empresa</a></li><li><a href="{prefixo}roteiro/">O que o regime espera de quem governa</a></li></ul></nav></div>')
        secoes.append(secao_html(g, x, prefixo, depois))
    return ('<article class="folha alem-pagina projeto-pagina">' + cabeca(g, A, prefixo, f'<a href="{prefixo}autor/">Sobre</a>') + "".join(secoes)
            + g.saidas_html([("Compartilhe sua experiência", f"{prefixo}conte/"), ("Quando a plataforma tem razão?", f"{prefixo}objecoes/"),
                             ("Isso já vale na Justiça?", f"{prefixo}aviso/"), ("Política de privacidade", f"{prefixo}privacidade/")]) + "</article>")


def gerar_conte(g, A, prefixo):
    sec = {x["campo"]: x for x in A["secoes"]}
    antes = [secao_html(g, sec["aviso"], prefixo)] if "aviso" in sec else []
    resto = [secao_html(g, x, prefixo) for x in A["secoes"] if x["campo"] != "aviso"]
    return ('<article class="folha alem-pagina projeto-pagina">' + cabeca(g, A, prefixo, f'<a href="{prefixo}problemas/">Aconteceu comigo</a> · <a href="{prefixo}mural/">Mural</a>')
            + "".join(antes) + form_relato(g, prefixo) + "".join(resto)
            + g.saidas_html([("Leia o mural", f"{prefixo}mural/"), ("Como reclamar", f"{prefixo}como-reclamar/"), (g.TITULO_PROBLEMAS, f"{prefixo}problemas/")]) + "</article>")


def gerar_meu(g, prefixo):
    api = g.MURAL_API
    if not api:
        corpo = '<section class="ext"><p>O mural ainda não está aberto. Quando abrir, o link secreto de cada relato traz você até aqui.</p></section>'
    else:
        corpo = ('<section class="ext meu-relato"><p class="meu-status" role="status" aria-live="polite">Abrindo o seu relato…</p><div class="meu-corpo" hidden>'
                 '<p class="meu-estado"></p><blockquote class="meu-texto" translate="no"></blockquote>'
                 '<h2 class="pergunta-secao" id="desfecho">Como a história terminou?</h2>'
                 '<form class="form-meu" data-rota="/relato/desfecho"><p class="campo-form"><label for="resolvido">O problema foi resolvido?</label><select id="resolvido" name="resolvido">'
                 '<option value="nao">Não</option><option value="em-parte">Em parte</option><option value="sim">Sim</option><option value="nao-sei">Prefiro não dizer</option></select></p>'
                 '<p class="campo-form"><label for="desfecho-texto">O que aconteceu depois?</label><textarea id="desfecho-texto" name="desfecho" rows="4" maxlength="3000"></textarea></p>'
                 '<p><button type="submit" class="botao">Atualizar o desfecho</button></p></form>'
                 '<h2 class="pergunta-secao" id="retirar">Quer tirar o relato do mural?</h2><p>A retirada apaga o texto na hora e não pode ser desfeita.</p>'
                 '<form class="form-meu" data-rota="/relato/retirar" data-confirmar="1"><p><button type="submit" class="botao">Retirar o meu relato</button></p></form></div></section>'
                 "<script>(function(){var h=new URLSearchParams(location.hash.slice(1)),id=h.get('id'),ch=h.get('chave'),s=document.querySelector('.meu-status');"
                 "if(!id||!ch){s.textContent='Este endereço precisa do link secreto que você recebeu ao enviar o relato.';return}"
                 "var E={recebido:'Recebido, à espera da leitura.',aprovado:'Publicado no mural.',recusado:'Não publicado, por não seguir os critérios.',retirado:'Retirado por você.',privado:'Enviado só ao pesquisador.'};"
                 f"fetch('{api}/relato/meu?id='+encodeURIComponent(id)+'&chave='+encodeURIComponent(ch)).then(function(r){{return r.json()}}).then(function(r){{"
                 "if(!r.ok){s.textContent='Não achamos um relato com este link.';return}s.textContent='';var c=document.querySelector('.meu-corpo');c.hidden=false;"
                 "c.querySelector('.meu-estado').textContent=E[r.relato.estado]||'';c.querySelector('.meu-texto').textContent=r.relato.ocorrido;"
                 "if(r.relato.resolvido)document.getElementById('resolvido').value=r.relato.resolvido;if(r.relato.desfecho)document.getElementById('desfecho-texto').value=r.relato.desfecho})"
                 ".catch(function(){s.textContent='Não foi possível abrir agora. Tente de novo em alguns minutos.'});"
                 "document.querySelectorAll('.form-meu').forEach(function(f){f.addEventListener('submit',function(e){e.preventDefault();"
                 "if(f.dataset.confirmar&&!f.querySelector('.confirma')){var p=document.createElement('p');p.className='confirma';p.textContent='Aperte de novo para confirmar a retirada.';f.appendChild(p);return}"
                 "var d={id:id,chave:ch};new FormData(f).forEach(function(v,k){d[k]=v});"
                 f"fetch('{api}'+f.dataset.rota,{{method:'POST',headers:{{'Content-Type':'application/json'}},body:JSON.stringify(d)}}).then(function(r){{return r.json()}}).then(function(r){{"
                 "s.textContent=r.ok?(f.dataset.confirmar?'Relato retirado.':'Desfecho enviado. Ele aparece no mural depois da leitura.'):'Não foi possível concluir agora.';if(r.ok&&f.dataset.confirmar)document.querySelector('.meu-corpo').hidden=true})})})})()</script>")
    A = {"titulo": "O seu relato", "abertura": ["Por este link você vê em que pé está o seu relato, conta como a história terminou ou retira o relato do mural."]}
    corpo = ('<article class="folha alem-pagina projeto-pagina">' + cabeca(g, A, prefixo, f'<a href="{prefixo}conte/">Compartilhe sua experiência</a>') + corpo + "</article>")
    destino = g.SAIDA / "conte" / "meu"
    destino.mkdir(parents=True, exist_ok=True)
    (destino / "index.html").write_text(g.pagina("O seu relato · Lex Plataformae", "Acompanhe, atualize ou retire o seu relato do mural.", corpo, prefixo, "conte/meu/",
                                                 None, camada="mista", lei=False, meta_extra='<meta name="robots" content="noindex">\n'), encoding="utf-8")


def data_br(iso):
    if not iso:
        return ""
    a, m, d = iso[:10].split("-")
    return f"{d}/{m}/{a}"


def relato_html(g, r, manifestacoes, prefixo):
    quem = g.esc(r["nome"]) if r.get("nome") else "Pessoa anônima"
    alvo = " · ".join(g.esc(x) for x in (r.get("empresa"), r.get("plataforma")) if x)
    partes = [f'<p class="relato-texto">{g.esc(r["ocorrido"])}</p>']
    if r.get("tentativas"):
        partes.append(f'<p class="relato-campo"><span class="rotulo-dado">O que já tentou</span> {g.esc(r["tentativas"])}</p>')
    if r.get("situacao"):
        partes.append(f'<p class="relato-campo"><span class="rotulo-dado">Como está</span> {g.esc(r["situacao"])}</p>')
    if r.get("desfecho"):
        partes.append(f'<p class="relato-campo"><span class="rotulo-dado">Desfecho, em {data_br(r.get("desfecho_em"))}</span> {g.esc(r["desfecho"])}</p>')
    resp = ""
    for m in manifestacoes:
        selo = '<span class="selo-oficial">Posição oficial da empresa</span>' if m.get("selo_oficial") else '<span class="selo-pessoa">Manifestação pessoal</span>'
        cargo = f', {g.esc(m["cargo"])}' if m.get("cargo") else ""
        resp += (f'<div class="relato-resposta" id="manifestacao-{g.esc(m["id"])}"><p class="relato-meta">{selo} · {g.esc(m["nome"])}{cargo}, {g.esc(m["empresa"])} · {data_br(m.get("publicado_em"))}</p>'
                 f'<p class="relato-texto">{g.esc(m["texto"])}</p></div>')
    responder = f'<p class="relato-responder"><a href="{prefixo}manifestacao/?relato={g.esc(r["id"])}#enviar">Responder a este relato</a></p>' if r.get("empresa") else ""
    return (f'<article class="relato" id="relato-{g.esc(r["id"])}"><p class="relato-meta"><b>{quem}</b>{" sobre " + alvo if alvo else ""} · {data_br(r.get("publicado_em"))} · '
            f'<span class="relato-estado">{RESOLVIDO.get(r.get("resolvido"), "")}</span> · <span class="relato-codigo">código {g.esc(r["id"])}</span></p>'
            f'<div translate="no" lang="pt-BR">{"".join(partes)}{resp}</div>{responder}</article>')


def gerar_mural(g, A=None, prefixo="../", so_lista=False):
    A = A or carregar(g, "mural.md")
    dados = json.loads(MURAL_JSON.read_text(encoding="utf-8")) if MURAL_JSON.exists() else {"relatos": [], "manifestacoes": []}
    por_relato = {}
    gerais = []
    for m in dados.get("manifestacoes", []):
        (por_relato.setdefault(m["relato_id"], []) if m.get("relato_id") else gerais).append(m)
    sec = {x["campo"]: x for x in A["secoes"]}
    relatos = dados.get("relatos", [])
    lista = ('<section class="ext mural-lista" aria-label="Relatos publicados">' + "".join(relato_html(g, r, por_relato.get(r["id"], []), prefixo) for r in relatos) + "</section>"
             if relatos else secao_html(g, sec["vazio"], prefixo) if "vazio" in sec else "")
    posicoes = ""
    if gerais:
        posicoes = ('<section class="ext mural-posicoes"><h2 class="pergunta-secao" id="posicoes">O que as empresas disseram fora dos relatos?</h2>'
                    + "".join(relato_html(g, {"id": m["id"], "nome": m["nome"], "empresa": m["empresa"], "ocorrido": m["texto"], "publicado_em": m.get("publicado_em")}, [], prefixo).replace("Responder a este relato", "")
                              for m in gerais) + "</section>")
    # Os relatos ficam fora dos buscadores, por ordem do autor de 13/12/2026. Só a página do mural se indexa.
    # O texto deles vai para mural/relatos.txt, que o robots.txt bloqueia, e a página o carrega no navegador.
    # Robô que respeita o robots.txt não baixa o arquivo, e por isso não vê os relatos nem ao renderizar a página.
    # A extensão .txt deixa o arquivo fora também do índice da busca interna, que só lê .html.
    lista_abs = ('<section class="ext mural-lista" aria-label="Relatos publicados">' + "".join(relato_html(g, r, por_relato.get(r["id"], []), "/") for r in relatos) + "</section>") if relatos else ""
    fragmento = lista_abs + posicoes.replace('href="../', 'href="/')
    destino = g.SAIDA / "mural"
    destino.mkdir(parents=True, exist_ok=True)
    (destino / "relatos.txt").write_text(fragmento, encoding="utf-8")
    vazio = secao_html(g, sec["vazio"], prefixo) if "vazio" in sec else ""
    trecho = ("<!--mural-->" + '<div class="mural-relatos" id="mural-relatos" aria-live="polite"></div>' + vazio
              + "<script>(function(){var c=document.getElementById('mural-relatos');if(!c||!window.fetch)return;"
                "fetch('/mural/relatos.txt',{cache:'no-cache'}).then(function(r){return r.ok?r.text():''}).then(function(t){if(!t.trim())return;"
                "c.innerHTML=t;var v=document.querySelector('.projeto-vazio');if(!v)return;v.hidden=true;v.style.display='none';var h=v.querySelector('[id]');"
                "if(h){var ls=document.querySelectorAll('.lateral-indice a');for(var i=0;i<ls.length;i++)if(ls[i].getAttribute('href')=='#'+h.id)ls[i].parentNode.style.display='none'}})})()</script>"
              + "<!--/mural-->")
    if so_lista:
        return trecho, len(relatos)
    corpo = ('<article class="folha alem-pagina projeto-pagina mural-pagina">' + cabeca(g, A, prefixo, f'<a href="{prefixo}conte/">Compartilhe sua experiência</a> · <a href="{prefixo}o-projeto/">O projeto</a>')
             + f'<p class="ext mural-chamada"><a class="botao" href="{prefixo}conte/">Compartilhar a minha experiência</a></p>'
             + (secao_html(g, sec["leitura"], prefixo) if "leitura" in sec else "") + trecho
             + g.saidas_html([("Compartilhe sua experiência", f"{prefixo}conte/"), ("A sua empresa foi citada aqui?", f"{prefixo}manifestacao/"), ("Como reclamar", f"{prefixo}como-reclamar/")]) + "</article>")
    ld = jsonld(g, A, "mural/", "CollectionPage")
    escrever(g, "mural/", PAGINAS["mural"][1], PAGINAS["mural"][2], corpo, ld)
    return len(relatos)


def gerar_simples(g, A, prefixo, sobrelinha, depois_de=None, inserir=""):
    secoes = []
    for x in A["secoes"]:
        secoes.append(secao_html(g, x, prefixo))
        if x["campo"] == depois_de:
            secoes.append(inserir)
    return '<article class="folha alem-pagina projeto-pagina">' + cabeca(g, A, prefixo, sobrelinha) + "".join(secoes)


def gerar(g):
    prefixo = "../"
    A = {k: carregar(g, v[0]) for k, v in PAGINAS.items()}
    if not all(A.values()):
        return
    escrever(g, "o-projeto/", PAGINAS["o-projeto"][1], PAGINAS["o-projeto"][2], gerar_projeto(g, A["o-projeto"], prefixo), jsonld(g, A["o-projeto"], "o-projeto/", "AboutPage"))
    escrever(g, "conte/", PAGINAS["conte"][1], PAGINAS["conte"][2], gerar_conte(g, A["conte"], prefixo), jsonld(g, A["conte"], "conte/"))
    gerar_meu(g, "../../")
    gerar_mural(g, A["mural"], prefixo)
    man = (gerar_simples(g, A["manifestacao"], prefixo, f'<a href="{prefixo}mural/">Mural</a> · <a href="{prefixo}o-projeto/">O projeto</a>', "envio", form_manifestacao(g, prefixo))
           + g.saidas_html([("Leia o mural", f"{prefixo}mural/"), ("As situações do regime", f"{prefixo}roteiro/"), ("Quando a plataforma vai embora", f"{prefixo}saida-responsavel/")]) + "</article>")
    escrever(g, "manifestacao/", PAGINAS["manifestacao"][1], PAGINAS["manifestacao"][2], man, jsonld(g, A["manifestacao"], "manifestacao/"))
    priv = (gerar_simples(g, A["privacidade"], prefixo, f'<a href="{prefixo}o-projeto/">O projeto</a>')
            + g.saidas_html([("O que é este projeto?", f"{prefixo}o-projeto/"), ("Compartilhe sua experiência", f"{prefixo}conte/")]) + "</article>")
    escrever(g, "privacidade/", PAGINAS["privacidade"][1], PAGINAS["privacidade"][2], priv, jsonld(g, A["privacidade"], "privacidade/"))


def urls(g):
    return [f"{g.BASE}/{c}/" for c in ("o-projeto", "conte", "mural", "manifestacao", "privacidade")]


if __name__ == "__main__" and sys.argv[1:] == ["mural"]:
    # Só o mural, para a ação do GitHub que traz os relatos aprovados. O resto do site fica como está.
    sys.path.insert(0, str(Path(__file__).parent))
    # Troca só o trecho entre <!--mural--> e <!--/mural--> da página portuguesa pronta, para guardar o que a geração
    # completa acrescenta depois (idiomas e hreflang). As versões inglesa e hispânica se refazem na geração seguinte.
    import gerar_site as g
    trecho, n = gerar_mural(g, so_lista=True)
    arq = g.SAIDA / "mural" / "index.html"
    h = arq.read_text(encoding="utf-8")
    i, j = h.find("<!--mural-->"), h.find("<!--/mural-->")
    if i < 0 or j < 0:
        sys.exit("Marcas do mural não encontradas em docs/mural/index.html")
    arq.write_text(h[:i] + trecho + h[j + len("<!--/mural-->"):], encoding="utf-8")
    print(f"Mural refeito com {n} relatos")
