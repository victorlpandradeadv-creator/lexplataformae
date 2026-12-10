"""Etapa 6 do plano de ação de 09/12/2026, a demonstração interativa, em demonstracao/.

Uma loja fictícia, a Brisalume, vista pelos dois lados, o de quem compra e o da plataforma, depois a atualização que testa
a equivalência de valor funcional e a conta do custo de saída. A loja, o item e os números são inventados e não descrevem
nenhuma empresa. As explicações vêm de conteudo/demonstracao.md, no formato de objecoes.md, com os trechos à vista só na
Ciência. A peça funciona sem script, com tudo aberto, e todo texto que o script mostra já está no HTML, para a tradução
pegar. Nada é enviado nem guardado.
O módulo recebe o gerador do site (g) e não repete nada dele.
"""

CAMINHO = "demonstracao/"
DATA = "10/12/2026"
EXPLICA = "Acréscimo posterior, de 10 de dezembro de 2026. A loja, o item e os números são inventados."

# (rótulo, antes, depois, mudou)
CAPA = [
    ("Nome", "Capa Aurora", "Capa Aurora", False),
    ("Desenho", "Capa clara com brilho nas bordas", "Capa clara com brilho nas bordas", False),
    ("Selo", "Rara", "Rara", False),
    ("Efeito", "Luz que acompanha a entrada na partida", "Sem efeito", True),
    ("Personagens", "Vale para todos os seus personagens", "Vale só para um, escolhido pela loja", True),
    ("Modo competitivo", "Liberada", "Bloqueada", True),
]

PAINEL = [
    ("Preço mostrado a você", "R$ 29,90, calculado pelo seu histórico de gasto. Outra pessoa pode ver outro preço."),
    ("Quando a oferta aparece", "Depois de vinte minutos na loja sem comprar nada."),
    ("O que fica guardado sobre você", "Compras, horários, partidas, buscas e conversas com o suporte."),
    ("O que pode mudar depois da venda", "O efeito, os personagens em que vale, os modos liberados e o preço das moedas."),
    ("O que o comprador fica sabendo", "Só o que a vitrine mostra."),
]

SAIDA = [
    ("historico", "Histórico de compras e de partidas", True),
    ("reputacao", "Reputação e nível", False),
    ("biblioteca", "Biblioteca de itens", True),
    ("progresso", "Progresso acumulado", False),
    ("investimento", "O tempo e o afeto que você investiu", False),
    ("amigos", "Amigos e grupos", False),
    ("comunidade", "As comunidades que só existem ali dentro", False),
]


def _secao(g, x, prefixo):
    modos = " ".join(f"modo-{m}" for m in x["modos"])
    rot = '<p class="sobrelinha">Como a página foi montada</p>' if x["campo"] == "nota" else ""
    impacto = "".join(f'<aside class="caixa-citacao"><blockquote class="citacao impacto"><p>{g.esc(q["texto"])}{g.pg(q["ref"], prefixo, q["texto"])}</p></blockquote></aside>'
                      for q in x.get("impacto", []))
    return (f'<div class="em-modo {modos} demo-texto">{rot}<h3 class="pergunta-secao">{g.esc(x["pergunta"])}</h3>'
            + "".join(f"<p>{g.esc(t)}</p>" for t in x["paragrafos"]) + impacto + g.expansao(x["citacoes"], prefixo) + "</div>")


def _loja(g):
    painel = "".join(f'<div class="demo-linha"><dt>{g.esc(a)}</dt><dd>{g.esc(b)}</dd></div>' for a, b in PAINEL)
    return ('<div class="demo-peca demo-loja" data-demo="loja">'
            '<div class="demo-alterna" role="group" aria-label="Lado da loja">'
            '<button type="button" class="botao" data-lado="voce" aria-pressed="true">O que você vê</button>'
            '<button type="button" class="botao" data-lado="plataforma" aria-pressed="false">O que a plataforma vê</button></div>'
            '<div class="demo-lado demo-voce" data-lado="voce"><p class="demo-marca">Brisalume · Loja</p>'
            '<p class="demo-item">Capa Aurora</p><p class="demo-selo">Rara</p>'
            '<p>Luz que acompanha a entrada na partida. Vale para todos os seus personagens. Liberada no modo competitivo.</p>'
            '<p class="demo-preco">R$ 29,90</p>'
            '<p><button type="button" class="botao demo-comprar">Comprar</button>'
            '<span class="demo-comprado" role="status" hidden>Compra feita. A Capa Aurora está na sua conta.</span></p></div>'
            f'<div class="demo-lado demo-plataforma" data-lado="plataforma"><p class="demo-marca">Brisalume · Painel da empresa</p><dl>{painel}</dl></div>'
            "</div>")


def _atualizacao(g):
    linhas = "".join(f'<tr class="{"demo-mudou" if m else "demo-igual"}"><th scope="row">{g.esc(r)}</th><td>{g.esc(a)}</td>'
                     f'<td class="demo-depois">{g.esc(d)}</td></tr>' for r, a, d, m in CAPA)
    iguais = sum(1 for *_, m in CAPA if not m)
    return ('<div class="demo-peca demo-atualizacao" data-demo="atualizacao">'
            '<p class="demo-marca">Brisalume · Atualização 2.0</p>'
            '<p class="demo-aviso-app">A Capa Aurora foi aprimorada. Como compensação, você recebeu 300 moedas.</p>'
            '<p><button type="button" class="botao demo-instalar">Instalar a atualização</button></p>'
            '<div class="tabela-rolavel"><table class="demo-tabela"><thead><tr><th scope="col">O que a capa tem</th><th scope="col">Antes</th>'
            f'<th scope="col" class="demo-depois">Depois</th></tr></thead><tbody>{linhas}</tbody></table></div>'
            f'<p class="demo-leitura demo-depois" role="status">Continuam iguais {iguais} de {len(CAPA)} elementos. São os que se veem. '
            'Mudou o que a capa fazia, que era o que você usava.</p></div>')


def _saida(g):
    itens = "".join(f'<li><input type="checkbox" id="demo-{s}" value="{s}" checked{" data-leva" if leva else ""}><label for="demo-{s}">{g.esc(r)}</label></li>'
                    for s, r, leva in SAIDA)
    return ('<div class="demo-peca demo-saida" data-demo="saida">'
            '<p class="demo-marca">Brisalume · Encerrar a conta</p>'
            f'<fieldset><legend>O que você tem na Brisalume?</legend><ul class="demo-lista">{itens}</ul></fieldset>'
            '<p class="caixa-form"><input type="checkbox" id="demo-exportar"><label for="demo-exportar">E se a Brisalume deixasse exportar o histórico e a biblioteca?</label></p>'
            f'<p class="demo-conta" role="status" aria-live="polite" hidden>Se sair hoje, você deixa para trás <b class="demo-n">{len(SAIDA)}</b> de <b class="demo-t">{len(SAIDA)}</b> coisas que tem ali.</p>'
            "</div>")


SCRIPT = ("<script>(function(){var r=document.querySelector('.demo-pagina');if(!r)return;r.classList.add('demo-js');"
          "var l=r.querySelector('.demo-loja');function lado(v){l.querySelectorAll('.demo-lado').forEach(function(x){x.hidden=x.dataset.lado!==v});"
          "l.querySelectorAll('.demo-alterna button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.lado===v)})}"
          "l.querySelectorAll('.demo-alterna button').forEach(function(b){b.addEventListener('click',function(){lado(b.dataset.lado)})});lado('voce');"
          "var c=l.querySelector('.demo-comprar');c.addEventListener('click',function(){c.hidden=true;l.querySelector('.demo-comprado').hidden=false});"
          "var a=r.querySelector('.demo-atualizacao'),i=a.querySelector('.demo-instalar');a.classList.add('demo-antes');"
          "i.addEventListener('click',function(){a.classList.remove('demo-antes');i.disabled=true});"
          "var s=r.querySelector('.demo-saida'),e=s.querySelector('#demo-exportar'),o=s.querySelector('.demo-conta');"
          "function conta(){var t=0,n=0;s.querySelectorAll('.demo-lista input').forEach(function(x){if(x.checked){t++;if(!(e.checked&&x.hasAttribute('data-leva')))n++}});"
          "o.querySelector('.demo-n').textContent=n;o.querySelector('.demo-t').textContent=t}"
          "s.addEventListener('change',conta);conta();o.hidden=false})()</script>")


def gerar(g):
    A = g.carregar_alem_do_consumo("demonstracao.md")
    if not A:
        return False
    prefixo = "../"
    sec = {x["campo"]: x for x in A["secoes"]}
    titulo_t = sec["titulo-tecnico"]["pergunta"]
    abert_t = sec["abertura-tecnica"]["paragrafos"]

    def passo(campo, ident, titulo, peca):
        textos = "".join(_secao(g, x, prefixo) for x in A["secoes"] if x["campo"] == campo)
        return f'<section class="ext demo-passo" id="{ident}"><h2 class="pergunta-secao">{g.esc(titulo)}</h2>{peca}{textos}</section>'

    marca = g.marca_acrescimo(DATA, EXPLICA)
    corpo = ('<article class="folha alem-pagina demo-pagina">'
             f'<p class="sobrelinha-ext"><a href="{prefixo}problemas/">O que aconteceu com você?</a> · <a href="{prefixo}conceitos/">Vocabulário</a> {marca}</p>'
             f'<header class="folha-cabeca ext-cabeca"><h1><span class="em-modo modo-0">{g.esc(A["titulo"])}</span>'
             f'<span class="em-modo modo-1 modo-2">{g.esc(titulo_t)}</span></h1></header>'
             '<section class="ext abertura-problema em-modo modo-0">' + "".join(f"<p>{g.esc(t)}</p>" for t in A["abertura"]) + "</section>"
             '<section class="ext abertura-problema em-modo modo-1 modo-2">' + "".join(f"<p>{g.esc(t)}</p>" for t in abert_t) + "</section>"
             + passo("loja", "loja", "Primeiro passo. A compra, dos dois lados", _loja(g))
             + passo("atualizacao", "atualizacao", "Segundo passo. Chega uma atualização", _atualizacao(g))
             + passo("saida", "saida", "Terceiro passo. E se você quiser ir embora?", _saida(g))
             + "".join(f'<section class="ext">{_secao(g, x, prefixo)}</section>' for x in A["secoes"] if x["campo"] == "nota")
             + g.saidas_html([("O que aconteceu com você?", f"{prefixo}problemas/"), ("Seus direitos", f"{prefixo}direitos/"),
                              ("Quando a plataforma tem razão?", f"{prefixo}objecoes/"), ("Como reclamar", f"{prefixo}como-reclamar/")])
             + "</article>" + SCRIPT)
    destino = g.SAIDA / CAMINHO
    destino.mkdir(parents=True, exist_ok=True)
    ld = {"@context": "https://schema.org", "@type": "WebPage", "name": A["titulo"], "inLanguage": "pt-BR", "url": f"{g.BASE}/{CAMINHO}",
          "isBasedOn": g.BASE + "/#tese", "license": g.LICENCA_URL, "dateModified": "2026-12-10"}
    (destino / "index.html").write_text(
        g.pagina("O que acontece do outro lado da tela? · Demonstração da loja fictícia · Lex Plataformae",
                 "Uma loja de mentira para mexer. A compra vista pelos dois lados, a atualização que troca a função e mantém o nome, e o custo de ir embora.",
                 corpo, prefixo, CAMINHO, ld, camada="mista", lei=False), encoding="utf-8")
    return True


def urls(g):
    return [f"{g.BASE}/{CAMINHO}"]
