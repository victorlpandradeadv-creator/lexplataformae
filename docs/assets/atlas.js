/* Lex Plataformae. Interações do site.
   O conteúdo já chega completo no HTML. Este script só acrescenta interação.
   1. A chave Modo, com Informação, Doutrina e Ciência.
   2. A troca entre as três leituras da tese na página inicial.
   3. O player das epígrafes, que só carrega o Spotify depois do clique.
   4. O índice lateral, que marca o título em leitura. Sem script, ele continua sendo uma lista de links. */
(function () {
  var reduzir = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* A chave Modo tem três posições. 0 é Informação, para o leigo, 1 é Doutrina, para o técnico, e 2 é Ciência, para o expert.
     A escolha acompanha a navegação. Cada página tem um modo mínimo, e escolher um modo abaixo dele leva à página de superfície. */
  var degraus = document.querySelectorAll('input[name="nivel"]');
  if (degraus.length) {
    var minimo = parseInt(document.body.getAttribute('data-minimo') || '0', 10) || 0;
    var aplicar = function (n) {
      document.body.classList.toggle('aberto', n > 0);
      document.body.classList.toggle('desnudo', n > 1);
      /* A variante de outro modo sai também da árvore de leitura, para o modo leitura do navegador e o leitor de tela. */
      document.querySelectorAll('.em-modo').forEach(function (el) { el.hidden = !el.classList.contains('modo-' + n); });
    };
    var lembrar = function (n) { try { localStorage.setItem('lexp-nivel', String(n)); } catch (e) {} };
    var atual = document.querySelector('input[name="nivel"]:checked');
    aplicar(atual ? parseInt(atual.value, 10) : 0);
    degraus.forEach(function (r) {
      r.addEventListener('change', function () {
        var n = parseInt(r.value, 10);
        lembrar(n);
        if (n < minimo) {
          window.location.href = document.body.getAttribute('data-superficie') || '/';
          return;
        }
        aplicar(n);
      });
    });
  }

  /* A arquitetura da Ciência. O controle fica guardado no navegador, e no toque a peça tocada acende. O CSS faz o resto, e o controle funciona sem script. */
  var arqTudo = document.getElementById('arq-tudo');
  if (arqTudo) {
    try { arqTudo.checked = localStorage.getItem('lexp-arq-tudo') === '1'; } catch (e) {}
    arqTudo.addEventListener('change', function () {
      try { localStorage.setItem('lexp-arq-tudo', arqTudo.checked ? '1' : '0'); } catch (e) {}
    });
    if (window.matchMedia && window.matchMedia('(hover: none)').matches) {
      document.addEventListener('click', function (e) {
        var acesa = document.querySelector('.arq-acesa');
        var peca = e.target.closest ? e.target.closest('[data-arq], [data-arq-mesmo]') : null;
        if (acesa) acesa.classList.remove('arq-acesa');
        if (peca && peca !== acesa && document.body.classList.contains('desnudo')) peca.classList.add('arq-acesa');
      });
    }
  }

  /* O balão de referência. Fora de Ciência a página não fica à vista. Ao passar o mouse, tocar ou chegar pelo teclado,
     o balão mostra a referência e oferece copiar o trecho com ela. O botão diz o que leva, e nada é acrescentado à cópia sem o clique. */
  var EN = (document.documentElement.lang || '').indexOf('en') === 0;
  var ES = (document.documentElement.lang || '').indexOf('es') === 0;
  var TX = EN ? { copiado: 'Copied', copiarRef: 'Copy with reference', copiarSo: 'Copy reference', autor: 'See the author', referencia: 'See the reference', trecho: 'Go to the passage', fonte: 'Source', livre: ' (free translation)', original: ' · original in Portuguese' }
         : ES ? { copiado: 'Copiado', copiarRef: 'Copiar con referencia', copiarSo: 'Copiar referencia', autor: 'Ver el autor', referencia: 'Ver la referencia', trecho: 'Ir al pasaje', fonte: 'Fuente', livre: ' (traducción libre)', original: ' · original en portugués' }
              : { copiado: 'Copiado', copiarRef: 'Copiar com referência', copiarSo: 'Copiar referência', autor: 'Ver o autor', referencia: 'Ver a referência', trecho: 'Ir ao trecho', fonte: 'Fonte', livre: '', original: '' };
  var REFERENCIA = 'Victor L. P. Andrade, Do regime jurídico do Objeto Imaterial de Consumo sob a Lex Plataformae, 2026';
  var conteineres = [];
  document.querySelectorAll('[data-ref], [data-cita]').forEach(function (el) { conteineres.push(el); });
  document.querySelectorAll('.pg').forEach(function (pg) {
    var c = pg.closest('blockquote, .campo-def, li, dd, p');
    if (c && !c.hasAttribute('data-ref') && conteineres.indexOf(c) < 0) conteineres.push(c);
  });
  var aberto = null, fechar = null;
  // As passagens integrais das obras citadas ficam em dados/trechos.json, na raiz, por obra e página. 10/12/2026.
  var TRECHOS = null;
  (function () {
    if (!document.querySelector('[data-cita]') || !window.fetch) return;
    var s = document.querySelector('script[src*="assets/atlas.js"]');
    if (!s) return;
    var raiz = s.getAttribute('src').replace(/assets\/atlas\.js.*$/, '');
    fetch(raiz + 'dados/trechos.json').then(function (r) { return r.ok ? r.json() : null; }).then(function (d) { TRECHOS = d; }).catch(function () {});
  })();
  function dadosDe(c) {
    if (c.hasAttribute('data-cita')) {
      try { return { itens: JSON.parse(c.getAttribute('data-cita')) }; } catch (e) { return {}; }
    }
    var ref = c.getAttribute('data-ref'), alvo = c.getAttribute('data-alvo');
    var pg = c.querySelector(':scope > .pg, :scope > p > .pg, .pg');
    if (!ref && pg) { ref = pg.textContent.trim(); alvo = pg.getAttribute('href'); }
    return { ref: ref, alvo: alvo, autoria: c.getAttribute('data-autoria'), obra: c.getAttribute('data-obra') };
  }
  function textoDe(c) {
    var copia = c.cloneNode(true);
    copia.querySelectorAll('.pg, .nota-ref, .pg-marca, .balao-ref, .lei-ref, .cita-sinal, .original').forEach(function (e) { e.remove(); });
    return copia.textContent.replace(/\s+/g, ' ').replace(/^[“"]|[”"]$/g, '').trim();
  }
  function citacao(d) {
    if (d.obra) return d.obra + (d.ref ? ', ' + d.ref : '') + '.';
    return REFERENCIA + (d.ref ? ', ' + d.ref : '') + TX.livre + '.';
  }
  function copiar(texto, botao) {
    var feito = function () { botao.textContent = TX.copiado; setTimeout(function () { botao.textContent = TX.copiarRef; }, 1800); };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(texto).then(feito, function () { reserva(texto); feito(); });
    } else { reserva(texto); feito(); }
  }
  function reserva(texto) {
    var t = document.createElement('textarea');
    t.value = texto; t.setAttribute('readonly', ''); t.style.position = 'fixed'; t.style.opacity = '0';
    document.body.appendChild(t); t.select();
    try { document.execCommand('copy'); } catch (e) {}
    t.remove();
  }
  function balaoDeAutores(c, itens) {
    var b = document.createElement('span');
    b.className = 'balao-ref balao-autores';
    b.setAttribute('role', 'note');
    var linhas = [];
    itens.forEach(function (i) {
      var l = document.createElement('span');
      l.className = 'balao-item';
      l.style.setProperty('--area', 'var(--a-' + i.area + ')');
      l.style.setProperty('--area-t', 'var(--a-' + i.area + '-t)');
      var a = document.createElement('span'); a.className = 'balao-autoria'; a.textContent = i.autoria || TX.fonte;
      var o = document.createElement('span'); o.className = 'balao-citacao'; o.textContent = (i.obra || '') + (i.pagina ? ', ' + i.pagina : '') + '.';
      var v = document.createElement('a'); v.href = i.url; v.textContent = /autores\/|autor\//.test(i.url) ? TX.autor : TX.referencia;
      l.appendChild(a); l.appendChild(o);
      // Passagem integral da obra citada, do banco conferido pelo autor. Acréscimo de 10/12/2026.
      var trechos = ((TRECHOS && TRECHOS.c[(i.obra || '') + '|' + (i.pagina || '')]) || []).map(function (n) { return { pagina: TRECHOS.t[n][0], texto: TRECHOS.t[n][1] }; });
      trechos.forEach(function (t) {
        var q = document.createElement('span'); q.className = 'balao-trecho'; q.setAttribute('lang', 'pt');
        q.textContent = '\u201c' + t.texto + '\u201d';
        var p = document.createElement('span'); p.className = 'balao-trecho-pg'; p.textContent = t.pagina + (EN || ES ? TX.original : '');
        q.appendChild(p); l.appendChild(q);
      });
      l.appendChild(v);
      b.appendChild(l);
      if (trechos.length) b.classList.add('com-trecho');
      linhas.push((i.obra || '') + (i.pagina ? ', ' + i.pagina : '') + '.');
      trechos.forEach(function (t) { linhas.push('\u201c' + t.texto + '\u201d (' + (i.obra || '') + ', ' + t.pagina + ').'); });
    });
    var acoes = document.createElement('span'); acoes.className = 'balao-acoes';
    var botao = document.createElement('button'); botao.type = 'button'; botao.textContent = TX.copiarSo;
    botao.addEventListener('click', function (ev) {
      ev.stopPropagation();
      var bt = ev.currentTarget;
      var feito = function () { bt.textContent = TX.copiado; setTimeout(function () { bt.textContent = TX.copiarSo; }, 1800); };
      var texto = linhas.join('\n');
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(texto).then(feito, function () { reserva(texto); feito(); });
      else { reserva(texto); feito(); }
    });
    acoes.appendChild(botao); b.appendChild(acoes);
    return b;
  }
  function encaixar(b) {
    var r = b.getBoundingClientRect();
    if (r.right > window.innerWidth - 8) b.style.left = Math.min(0, window.innerWidth - 8 - r.right) + 'px';
    if (r.left < 8) b.style.left = (8 - r.left) + 'px';
  }
  function mostrarBalao(c) {
    if (aberto === c) { clearTimeout(fechar); return; }
    esconderBalao(true);
    var d = dadosDe(c);
    if (d.itens) {
      if (!d.itens.length) return;
      var ba = balaoDeAutores(c, d.itens);
      c.classList.add('com-ref');
      c.appendChild(ba);
      encaixar(ba);
      aberto = c;
      return;
    }
    if (!d.ref && !d.obra) return;
    var b = document.createElement('span');
    b.className = 'balao-ref';
    b.setAttribute('role', 'note');
    var url = d.alvo ? new URL(d.alvo, window.location.href).href : window.location.href;
    b.innerHTML = (d.autoria ? '<span class="balao-autoria"></span>' : '') + '<span class="balao-citacao"></span>' +
      '<span class="balao-acoes"><button type="button">' + TX.copiarRef + '</button>' + (d.alvo ? '<a>' + TX.trecho + '</a>' : '') + '</span>';
    if (d.autoria) b.querySelector('.balao-autoria').textContent = d.autoria;
    b.querySelector('.balao-citacao').textContent = citacao(d);
    if (d.alvo) b.querySelector('a').setAttribute('href', d.alvo);
    b.querySelector('button').addEventListener('click', function (ev) {
      ev.stopPropagation();
      copiar('“' + textoDe(c) + '”\n' + citacao(d) + '\n' + url, ev.currentTarget);
    });
    c.classList.add('com-ref');
    c.appendChild(b);
    aberto = c;
  }
  function esconderBalao(agora) {
    clearTimeout(fechar);
    var feche = function () { if (aberto) { var b = aberto.querySelector(':scope > .balao-ref'); if (b) b.remove(); aberto = null; } };
    if (agora) feche(); else fechar = setTimeout(feche, 280);
  }
  conteineres.forEach(function (c) {
    c.addEventListener('pointerenter', function (ev) { if (ev.pointerType === 'mouse') mostrarBalao(c); });
    c.addEventListener('pointerleave', function (ev) { if (ev.pointerType === 'mouse') esconderBalao(false); });
    c.addEventListener('focusin', function () { mostrarBalao(c); });
    c.addEventListener('focusout', function (ev) { if (!c.contains(ev.relatedTarget)) esconderBalao(false); });
    c.addEventListener('click', function (ev) {
      if (ev.target.closest('a, button, .balao-ref')) return;
      var sel = window.getSelection && String(window.getSelection());
      if (sel) return;
      if (aberto === c) esconderBalao(true); else mostrarBalao(c);
    });
  });
  document.addEventListener('keydown', function (ev) { if (ev.key === 'Escape') esconderBalao(true); });

  document.querySelectorAll('.epigrafes-player').forEach(function (caixa) {
    var botao = caixa.querySelector('.epigrafes-carregar');
    if (!botao) return;
    botao.addEventListener('click', function () {
      var quadro = document.createElement('iframe');
      quadro.src = caixa.getAttribute('data-embed');
      quadro.title = EN ? 'Playlist of the thesis epigraphs on Spotify' : 'Playlist das epígrafes da tese no Spotify';
      quadro.allow = 'clipboard-write; encrypted-media; fullscreen; picture-in-picture';
      quadro.loading = 'lazy';
      caixa.replaceChildren(quadro);
    });
  });
  /* O índice lateral acompanha a leitura. Só rola a própria coluna, nunca a página. */
  var indice = document.querySelector('.lateral-indice');
  if (indice && 'IntersectionObserver' in window) {
    var caixa = document.querySelector('.lateral-fixa');
    var links = {};
    indice.querySelectorAll('a[href^="#"]').forEach(function (a) {
      links[decodeURIComponent(a.getAttribute('href').slice(1))] = a;
    });
    var alvos = Object.keys(links).map(function (id) { return document.getElementById(id); }).filter(Boolean);
    var marcar = function (id) {
      Object.keys(links).forEach(function (k) { links[k].removeAttribute('aria-current'); });
      var a = links[id];
      if (!a) return;
      a.setAttribute('aria-current', 'location');
      if (caixa && caixa.scrollHeight > caixa.clientHeight) {
        var ca = caixa.getBoundingClientRect(), la = a.getBoundingClientRect();
        if (la.top < ca.top || la.bottom > ca.bottom) caixa.scrollTop += la.top - ca.top - ca.height / 3;
      }
    };
    var observador = new IntersectionObserver(function () {
      var atual = null;
      alvos.forEach(function (el) {
        if (el.offsetParent !== null && el.getBoundingClientRect().top <= window.innerHeight * 0.3) atual = el;
      });
      if (atual) marcar(atual.id);
    }, { rootMargin: '-30% 0px -60% 0px', threshold: [0, 1] });
    alvos.forEach(function (el) { observador.observe(el); });
  }


  var fonte = document.getElementById('leituras-dados');
  var lista = document.getElementById('sequencia');
  if (!fonte || !lista) return;
  var D = JSON.parse(fonte.textContent);
  var base = lista.getAttribute('data-base') || '';

  function esc(t) {
    return String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  function pg(ref) {
    var m = /^p\. (\d+)/.exec(ref);
    var slug = m && D.paginas ? D.paginas[m[1]] : null;
    if (slug) return '<a class="pg" href="tese/' + slug + '/#p' + m[1] + '" data-arq="âncora · leva ao trecho exato da tese">' + esc(ref) + '</a>';
    return '<span class="pg" data-arq="âncora · página da tese">' + esc(ref) + '</span>';
  }
  function link(id, nome) { return '<a href="' + base + id + '/">' + esc(nome) + '</a>'; }

  function corpoDoPasso(passo) {
    var c = D.conceitos[passo.id];
    var extra = D.passos[passo.id];
    if (c && c.tipo === 'conceito') {
      var nome = link(passo.id, c.nome);
      if (passo.par && D.conceitos[passo.par]) {
        var dica = passo.id === 'oic' ? 'Formulação do autor, acréscimo posterior de 05/11/2026. O resumo da tese propõe o OIC enquanto feixe de fruição governada (p. 11)' : 'A tese formula a teleologia abusiva como categoria de ilícito de arquitetura (p. 794)';
        nome = '<span class="gemeos">' + link(passo.id, c.nome) + '<span class="gemeos-sinal" title="' + esc(dica) + '">' + esc(passo.par_rotulo) + '</span>' + link(passo.par, D.conceitos[passo.par].nome) + '</span>';
      }
      return { classe: 'passo', arq: null, html: '<span class="passo-nome">' + nome + '</span><span class="passo-papel">' + esc(passo.papel) + '</span>' };
    }
    if (c && c.tipo === 'roteiro') {
      return { classe: 'passo fantasma', arq: 'fora dos nove · segue como enunciado dos Parâmetros',
        html: '<span class="passo-tipo">fora dos nove · enunciado dos Parâmetros · ' + esc(c.secao) + '</span><span class="passo-nome">' + link(passo.id, c.nome) + '</span><span class="passo-papel">' + esc(passo.papel) + '</span>' };
    }
    if (c && c.tipo === 'bens') {
      return { classe: 'passo fantasma', arq: 'fora dos nove · camada de bens protegidos',
        html: '<span class="passo-tipo">bens protegidos · 5.1.4 e 6.1.3</span><span class="passo-nome">' + link(passo.id, c.nome) + '</span><span class="passo-papel">' + esc(passo.papel) + '</span>' };
    }
    return { classe: 'passo fantasma', arq: 'fora dos nove · enunciado dos Parâmetros',
      html: '<span class="passo-tipo">enunciado dos Parâmetros · ' + esc(extra.secao) + '</span><span class="passo-nome">' + esc(extra.nome) + '</span><span class="passo-papel">' + esc(passo.papel) + '</span>' };
  }

  function mostrar(chaveLeitura) {
    var p = D.percursos[chaveLeitura];
    var antes = {};
    var existentes = {};
    Array.prototype.forEach.call(lista.children, function (li) {
      existentes[li.getAttribute('data-chave')] = li;
      if (!reduzir) antes[li.getAttribute('data-chave')] = li.getBoundingClientRect();
    });
    var frag = document.createDocumentFragment();
    p.sequencia.forEach(function (passo) {
      var li = existentes[passo.id] || document.createElement('li');
      var c = corpoDoPasso(passo);
      li.className = c.classe;
      li.setAttribute('data-chave', passo.id);
      if (c.arq) li.setAttribute('data-arq', c.arq); else li.removeAttribute('data-arq');
      li.innerHTML = '<span class="passo-corpo">' + c.html + '</span>';
      frag.appendChild(li);
    });
    lista.innerHTML = '';
    lista.appendChild(frag);
    lista.setAttribute('aria-label', p.nome);
    var alvo = D.alvos && D.alvos[chaveLeitura];
    var chip = alvo ? '<a class="pg" href="' + alvo + '" data-arq="âncora · leva ao trecho exato da tese">' + esc(p.trecho.ref) + '</a>' : pg(p.trecho.ref);
    document.getElementById('logica').innerHTML = esc(p.logica) + ' <q>' + esc(p.trecho.texto) + '</q>' + chip;

    var presentes = {};
    p.sequencia.forEach(function (s) { presentes[s.id] = 1; if (s.par) presentes[s.par] = 1; });
    var ausentes = D.ordem.filter(function (id) { return !presentes[id]; });
    document.getElementById('fora').innerHTML = ausentes.length
      ? '<p>Fora desta leitura</p><ul>' + ausentes.map(function (id) { return '<li>' + link(id, D.conceitos[id].nome) + '</li>'; }).join('') + '</ul>'
      : '';

    if (!reduzir) {
      Array.prototype.forEach.call(lista.children, function (li) {
        var a = antes[li.getAttribute('data-chave')];
        var b = li.getBoundingClientRect();
        if (a) li.animate([{ transform: 'translateY(' + (a.top - b.top) + 'px)' }, { transform: 'none' }], { duration: 420, easing: 'cubic-bezier(.2,.7,.2,1)' });
        else li.animate([{ opacity: 0, transform: 'translateX(-8px)' }, { opacity: 1, transform: 'none' }], { duration: 320, easing: 'ease-out' });
      });
    }
  }

  var salva = null;
  try { salva = localStorage.getItem('lex-leitura'); } catch (e) {}
  if (salva && D.percursos[salva] && salva !== D.padrao) {
    var r = document.getElementById('percurso-' + salva);
    if (r) { r.checked = true; mostrar(salva); }
  }
  document.querySelectorAll('input[name="percurso"]').forEach(function (r) {
    r.addEventListener('change', function () {
      try { localStorage.setItem('lex-leitura', r.value); } catch (e) {}
      mostrar(r.value);
    });
  });

})();

// A chave de modo sai do caminho enquanto o leitor desce e volta quando ele sobe, para não cobrir o texto.
// Volta também no fim da página e quando recebe foco. Crítica de 09/11/2026.
(function () {
  var chave = document.querySelector('.chave-mestra');
  if (!chave) return;
  // No meio da página, a chave que volta com a subida recolhe de novo depois de alguns segundos parada, para não ficar
  // sobre um link. No alto e no fim ela fica, e o fim da página reserva o espaço dela. Revisão de disposição de 12/11/2026.
  var ultimo = window.scrollY, pedido = false, timer = null;
  function livre() { return window.scrollY < 80 || window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 80; }
  function esconderDepois() {
    clearTimeout(timer);
    timer = setTimeout(function () {
      if (!livre() && !chave.matches(':hover') && !chave.contains(document.activeElement)) chave.classList.add('recolhida');
    }, 2500);
  }
  function ajustar() {
    pedido = false;
    var y = window.scrollY;
    if (livre()) { clearTimeout(timer); chave.classList.remove('recolhida'); }
    else if (y < ultimo - 4) { chave.classList.remove('recolhida'); esconderDepois(); }
    else if (y > ultimo + 4 && !chave.contains(document.activeElement)) chave.classList.add('recolhida');
    ultimo = y;
  }
  chave.addEventListener('mouseleave', function () { if (!livre()) esconderDepois(); });
  window.addEventListener('scroll', function () { if (!pedido) { pedido = true; requestAnimationFrame(ajustar); } }, { passive: true });
  chave.addEventListener('focusin', function () { chave.classList.remove('recolhida'); });
})();

// As portas da capa que levam ao jurista já abrem a página seguinte em Doutrina. Capa de 10/11/2026.
document.addEventListener('click', function (ev) {
  var a = ev.target.closest && ev.target.closest('a[data-modo]');
  if (!a) return;
  try { localStorage.setItem('lexp-nivel', a.getAttribute('data-modo')); } catch (e) {}
});

// Em telas menores o índice começa recolhido. Sem script todos os links seguem
// disponíveis, e abrir ou fechar o índice nunca muda a profundidade da leitura.
(function () {
  if (!window.matchMedia) return;
  var pequeno = window.matchMedia('(max-width: 899px)');
  var paineis = document.querySelectorAll('details[data-recolher-mobile]');
  function ajustarIndices() {
    paineis.forEach(function (painel) { painel.open = !pequeno.matches; });
  }
  ajustarIndices();
  if (pequeno.addEventListener) pequeno.addEventListener('change', ajustarIndices);
})();

/* Modo escuro. Sem escolha guardada, o site segue o aparelho. 10/11/2026. */
(function () {
  var raiz = document.documentElement;
  var EN = (raiz.lang || '').indexOf('en') === 0;
  function escuro() {
    if (raiz.dataset.theme) return raiz.dataset.theme === 'dark';
    return window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches;
  }
  function pinta() {
    var e = escuro();
    var rotulo = e ? (EN ? 'Light mode' : 'Modo claro') : (EN ? 'Dark mode' : 'Modo escuro');
    document.querySelectorAll('.topo .tema').forEach(function (b) {
      b.setAttribute('aria-pressed', e ? 'true' : 'false'); b.setAttribute('aria-label', rotulo); b.title = rotulo;
    });
  }
  document.addEventListener('click', function (ev) {
    var b = ev.target.closest && ev.target.closest('.topo .tema');
    if (!b) return;
    var novo = escuro() ? 'claro' : 'escuro';
    raiz.dataset.theme = novo === 'escuro' ? 'dark' : 'light';
    try { localStorage.setItem('lexp-tema', novo); } catch (e) {}
    pinta();
  });
  if (window.matchMedia) { try { window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', pinta); } catch (e) {} }
  pinta();
})();

/* A régua do texto. Revisão de 03/12/2026, por ordem do autor, que achou o site cheio de linhas puladas sem sentido e de
   espaço vazio deixado por margens individuais. O texto ocupa a coluna que a grade da página dá a ele, e os textos que se
   leem de uma vez, como títulos, faixas, cartões, aberturas, legendas, citações curtas e caixas dos esquemas, recebem aqui
   as suas quebras, medidas palavra por palavra na página desenhada.
   1. Nunca há linha a mais. A quebra se escolhe entre as que usam o menor número de linhas que a coluna permite.
   2. Entre elas, ganha a quebra no fim de frase, depois a quebra depois de vírgula e a quebra antes de conjunção, e perde
      a linha que termina em artigo, preposição, conjunção curta, possessivo ou pronome átono, que pedem a palavra seguinte.
      Perde também a linha que termina no meio de uma frase depois de outra frase terminar no meio dela.
   3. No texto alinhado à esquerda, as linhas chegam o mais perto possível da borda, sem que a última fique curta demais,
      salvo quando ela é uma frase inteira. No texto centrado, as linhas ficam do mesmo tamanho.
   4. No texto de três linhas ou mais, que já se lê como parágrafo, o fim de frase e a vírgula pesam menos que o
      preenchimento, para a borda direita não ficar serrilhada.
   5. Nos cartões lado a lado, o título que cabe em menos linhas acompanha o vizinho quando há quebra natural para isso e
      a fileira não cresce.
   A conta das linhas precisa bater com o desenho do navegador antes da quebra e depois dela. Se não bate, o texto fica
   como estava. O parágrafo corrido fica com a quebra do navegador. Sem script, o texto corre normal. Substitui a revisão
   de quebras de 11/11/2026, que punha cada frase numa linha e equilibrava as linhas encolhendo o bloco. */
(function () {
  var MAX_CARACTERES = 320, MAX_LINHAS = 8;
  var FORA = 'script, style, pre, code, svg, table, .tese-texto, .chave-mestra, nav.trilha, .chamada, .balao-ref, .so-leitor, .lista-referencias';
  // O texto corrido da coluna de leitura. Parágrafo, item e definição ali dentro quebram como o navegador quiser.
  var CORRIDO = '.folha-texto, .leitura, .texto, .ext, .bloco, .par-curso, blockquote, .didatico';
  // Peças que, mesmo dentro da coluna de leitura, se leem de uma vez.
  var PECAS = 'a, button, summary, nav, blockquote.citacao, figure, .cartao, .porta, .lateral, .mapa-siga, .quadro';
  var EN = (document.documentElement.lang || '').indexOf('en') === 0;
  function conjunto(t) { var s = {}; t.split(' ').forEach(function (p) { s[p] = 1; }); return s; }
  // Palavras que pedem a seguinte e não fecham linha. Artigo, preposição curta, conjunção curta, pronome átono, possessivo e
  // determinante. As médias, como conjunção longa e advérbio de negação, pesam menos.
  var FRACAS = conjunto(EN ? 'a an the of to in on at by for from with and or nor but as into onto than my your his her its our their this these those each every no'
    : 'o a os as um uma uns umas de da do das dos em na no nas nos num numa nuns numas por pelo pela pelos pelas para pra com sem sob ao aos à às e ou que se nem mas me te lhe lhes meu minha meus minhas seu sua seus suas nosso nossa nossos nossas teu tua este esta estes estas esse essa esses essas aquele aquela aqueles aquelas cada todo toda todos todas outro outra outros outras qualquer algum alguma alguns algumas nenhum nenhuma muito muita muitos muitas');
  var MEDIAS = conjunto(EN ? 'because when where while although if not whether that which who'
    : 'porque pois quando como onde enquanto embora caso conforme sobre entre até desde após contra durante não também quem cujo cuja');
  var LIGAM = conjunto(EN ? 'and or but that which who whose when where while because if as so than nor'
    : 'e ou mas que porque quando como se enquanto embora onde nem pois conforme quanto');
  var ABRE = conjunto(EN ? 'the a an of to in on at by for from with into'
    : 'o a os as um uma de da do das dos em na no nas nos num numa para por pelo pela pelos pelas com sem sobre entre até ao aos à às');
  var ABREV = /^(?:p|pp|art|arts|n|nº|inc|incs|cf|ex|jr|sr|sra|dr|dra|v|vol|ed|no|nos|al|e\.g|i\.e|etc|§|§§)\.?$/i;
  var SEPARA = { '·': 1, '•': 1, '|': 1 };

  function limpo(p) { return p.toLowerCase().replace(/^[^\p{L}\p{N}§]+|[^\p{L}\p{N}]+$/gu, ''); }
  // Quanto custa quebrar a linha entre a palavra de antes e a de depois. Negativo é quebra natural.
  function pena(antes, depois) {
    var a = limpo(antes), b = limpo(depois), v = 0;
    var semFecho = antes.replace(/["”’»)\]]+$/, '');
    var frase = /[.?!…]$/.test(semFecho) && !ABREV.test(semFecho) && !/^\d+\.$/.test(semFecho) && /^["“‘«(¿¡]?[\p{Lu}\d]/u.test(depois);
    var virgula = /[,;:]$/.test(semFecho);
    if (frase) v -= 0.22;
    else if (virgula) v -= 0.1;
    else if (/\)$/.test(antes)) v -= 0.04;
    if (SEPARA[antes]) v -= 0.14;
    if (SEPARA[depois]) v += 0.6;
    if (!frase && !virgula && !/[)”"’»]$/.test(antes)) { if (FRACAS[a]) v += 0.4; else if (MEDIAS[a]) v += 0.15; }
    if (ABREV.test(antes) && !frase) v += 0.6;
    if (!frase && !virgula && /^\d+(?:[.,]\d+)*$/.test(a) && /^(?:%|mil|milhões|milhão|bilhões|reais|anos|dias|meses|horas|percent)$/i.test(b)) v += 0.3;
    if (LIGAM[b] && !frase) v -= 0.05;
    else if (ABRE[b] && !frase && !virgula) v -= 0.02;
    return { v: v, frase: frase, forte: frase || virgula || !!SEPARA[antes] };
  }
  function custoLinha(L, W, ultima, N, centro, alvo, depoisDeFrase) {
    if (centro) { var d = (L - alvo) / W; return d * d * 2; }
    if (!ultima) { var s = (W - L) / W; return s * s; }
    // A última linha não fica curta demais, salvo quando é uma frase inteira, como em E agora?
    if (N === 1 || depoisDeFrase) return 0;
    // Em duas linhas, a segunda tem pelo menos metade da largura, para não sobrar palavra solta embaixo.
    var r = L / W, minimo = N === 2 ? 0.5 : 0.3;
    return r < minimo ? (minimo - r) * (minimo - r) * 10 : 0;
  }
  // As quebras de menor custo com exatamente N linhas. Com soFortes, só valem fim de frase, vírgula e separador.
  // No texto de três linhas ou mais, que já se lê como parágrafo, o fim de frase e a vírgula pesam menos que o
  // preenchimento, para a borda direita não ficar serrilhada. A multa da palavra que pede a seguinte continua inteira.
  function escolher(m, W, N, soFortes) {
    var n = m.esp.length, INF = 1e9, k, i, j;
    var peso = N <= 2 ? 1 : N === 3 ? 0.5 : 0.2;
    var custoQuebra = function (e) { return e.v < 0 ? e.v * peso : e.v; };
    var ini = function (x) { return x === 0 ? m.x0 : m.esp[x - 1].dir; };
    var fim = function (x) { return x === n + 1 ? m.x1 : m.esp[x - 1].esq; };
    var alvo = (m.x1 - m.x0) / N;
    // Fins de frase acumulados, para saber se uma linha guarda um fim de frase no meio.
    var frases = [0];
    for (j = 0; j < n; j++) frases.push(frases[j] + (m.esp[j].frase ? 1 : 0));
    var melhor = [], de = [];
    for (k = 0; k <= N; k++) { melhor.push([]); de.push([]); for (j = 0; j <= n + 1; j++) { melhor[k].push(INF); de[k].push(-1); } }
    melhor[0][0] = 0;
    for (k = 1; k <= N; k++) {
      for (j = 1; j <= n + 1; j++) {
        if ((k === N) !== (j === n + 1)) continue;
        if (j <= n && soFortes && !m.esp[j - 1].forte) continue;
        for (i = j - 1; i >= 0; i--) {
          var L = fim(j) - ini(i);
          if (L > W + 0.02) break;
          if (melhor[k - 1][i] >= INF) continue;
          var c = melhor[k - 1][i] + custoLinha(L, W, j === n + 1, N, m.centro, alvo, i > 0 && m.esp[i - 1].frase) + (j <= n ? custoQuebra(m.esp[j - 1]) : 0);
          if (soFortes && !m.centro && L < W * 0.25) c += 1;
          // Linha que termina no meio de uma frase depois de outra frase terminar no meio dela parte as duas frases.
          if (N <= 3 && j <= n && !m.esp[j - 1].frase && frases[j - 1] - frases[i] > 0) c += 0.35 * peso;
          if (c < melhor[k][j]) { melhor[k][j] = c; de[k][j] = i; }
        }
      }
    }
    if (melhor[N][n + 1] >= INF) return null;
    var cortes = [], x = n + 1;
    for (k = N; k > 0; k--) { x = de[k][x]; if (x > 0) cortes.unshift(x - 1); }
    return { cortes: cortes, custo: melhor[N][n + 1] };
  }
  function minimoDeLinhas(m, W) {
    var n = m.esp.length, linhas = 1, comeco = m.x0;
    if ((n ? m.esp[0].esq : m.x1) - comeco > W + 0.02) return 0;
    for (var j = 0; j < n; j++) {
      var proximoFim = j + 1 < n ? m.esp[j + 1].esq : m.x1;
      if (proximoFim - comeco > W + 0.02) { linhas++; comeco = m.esp[j].dir; if (proximoFim - comeco > W + 0.02) return 0; }
    }
    return linhas;
  }

  var displayDe = new Map();
  function display(el) { if (!displayDe.has(el)) displayDe.set(el, getComputedStyle(el).display); return displayDe.get(el); }
  function emLinha(el) { var d = display(el); return d === 'none' || d === 'contents' || d.indexOf('inline') === 0; }
  function visivel(no) { return no.parentElement && no.parentElement.getClientRects().length > 0; }
  // Os nós de texto da única sequência de conteúdo em linha do bloco. Bloco com dois trechos de texto separados por um
  // filho em bloco, com bloco dentro de peça em linha ou com quebra de linha escrita no texto fica com a quebra do navegador.
  function trecho(el) {
    var trechos = [], atual = null, n, i;
    for (n = el.firstChild; n; n = n.nextSibling) {
      if (n.nodeType === 8) continue;
      if (n.nodeType === 1 && !emLinha(n)) { atual = null; continue; }
      if (n.nodeType === 1 && n.tagName === 'BR' && !n.classList.contains('qf')) return null;
      if (!atual) { atual = []; trechos.push(atual); }
      atual.push(n);
    }
    var nos = [], achados = 0;
    for (i = 0; i < trechos.length; i++) {
      var deste = [];
      for (var k = 0; k < trechos[i].length; k++) {
        n = trechos[i][k];
        if (n.nodeType === 3) { deste.push(n); continue; }
        if (display(n) === 'none') continue;
        var dentro = n.querySelectorAll('*');
        for (var d = 0; d < dentro.length; d++) {
          if (!emLinha(dentro[d]) || (dentro[d].tagName === 'BR' && !dentro[d].classList.contains('qf'))) return null;
        }
        var w = document.createTreeWalker(n, NodeFilter.SHOW_TEXT), t;
        while ((t = w.nextNode())) deste.push(t);
      }
      if (deste.some(function (x) { return x.nodeValue.trim() && visivel(x); })) { achados++; nos = deste; }
    }
    return achados === 1 ? nos : null;
  }
  function linhas(c) {
    var tops = [], r = document.createRange(), nos = trecho(c.el) || [];
    nos.forEach(function (no) {
      if (!no.nodeValue.trim() || !visivel(no)) return;
      r.selectNodeContents(no);
      Array.prototype.forEach.call(r.getClientRects(), function (x) {
        if (x.width < 1) return;
        var meio = x.top + x.height / 2;
        if (!tops.some(function (t) { return Math.abs(t - meio) < x.height * 0.5; })) tops.push(meio);
      });
    });
    return tops.length;
  }
  function limpa(el) {
    var brs = el.querySelectorAll('br.qf');
    if (!brs.length) return;
    brs.forEach(function (b) { var pai = b.parentNode; b.remove(); pai.normalize(); });
  }
  function blocoDe(el, raiz) {
    for (var n = el; n && n !== raiz; n = n.parentElement) if (!emLinha(n)) return n;
    return null;
  }
  // O cartão em que o título mora, quando o cartão é item de uma grade de duas colunas ou mais.
  var TITULOS = 'h2, h3, h4, .parte-titulo, .esq-nome, .termo-pergunta, .termo-nome, .cartao b, :is(ul, ol) > li > a';
  function cartaoDe(el) {
    if (!el.matches(TITULOS)) return null;
    var n = el.closest('li, article, .esq-caixa, .lente');
    if (!n || !n.parentElement || display(n.parentElement).indexOf('grid') < 0) return null;
    var colunas = getComputedStyle(n.parentElement).gridTemplateColumns.split(' ').filter(function (x) { return /px$/.test(x); }).length;
    return colunas >= 2 ? n : null;
  }

  function candidatos(raiz) {
    displayDe = new Map();
    var vistos = new Set(), lista = [];
    var w = document.createTreeWalker(raiz, NodeFilter.SHOW_TEXT, {
      acceptNode: function (t) {
        if (!t.nodeValue.trim()) return NodeFilter.FILTER_REJECT;
        var p = t.parentElement;
        if (!p || p.closest(FORA)) return NodeFilter.FILTER_REJECT;
        return NodeFilter.FILTER_ACCEPT;
      }
    });
    var t;
    while ((t = w.nextNode())) {
      if (!visivel(t)) continue;
      var b = blocoDe(t.parentElement, raiz);
      if (!b) continue;
      var dB = display(b);
      if ((dB.indexOf('flex') >= 0 || dB.indexOf('grid') >= 0) && t.parentNode === b) {
        // No contêiner flexível ou de grade, cada trecho de texto solto vira um item anônimo, e a quebra escrita ali viraria
        // outro item. O trecho passa a morar num span, que é o mesmo item com nome, e a quebra fica dentro dele. O contêiner
        // não entra na lista dos vistos, porque pode ter outro trecho solto mais adiante, como o título depois da seta.
        var de = t, ate = t;
        while (de.previousSibling && de.previousSibling.nodeType === 3) de = de.previousSibling;
        while (ate.nextSibling && ate.nextSibling.nodeType === 3) ate = ate.nextSibling;
        var envolto = document.createElement('span');
        envolto.className = 'qf-trecho';
        b.insertBefore(envolto, de);
        for (var x = de; x;) { var seguinte = x.nextSibling; envolto.appendChild(x); if (x === ate) break; x = seguinte; }
        b = envolto;
      } else if (dB.indexOf('flex') >= 0 || dB.indexOf('grid') >= 0) continue;
      if (vistos.has(b)) continue;
      vistos.add(b);
      var cs = getComputedStyle(b);
      if (cs.position === 'absolute' || cs.position === 'fixed') continue;
      if (b.matches('p, li, dd') && !b.matches('.abertura-pagina, .rotulo-ext') && b.closest(CORRIDO) && !b.closest(PECAS)) continue;
      var nos = trecho(b);
      if (!nos) continue;
      var texto = nos.filter(visivel).map(function (x) { return x.nodeValue; }).join('').replace(/\s+/g, ' ').trim();
      if (texto.length > MAX_CARACTERES || texto.indexOf(' ') < 0) continue;
      // A largura exata da caixa de conteúdo. A largura inteira do clientWidth arredonda e deixa caber o que não cabe.
      var W = b.getBoundingClientRect().width - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight) - parseFloat(cs.borderLeftWidth) - parseFloat(cs.borderRightWidth);
      if (W < 40) continue;
      lista.push({ el: b, W: W, centro: cs.textAlign === 'center', indent: parseFloat(cs.textIndent) || 0, cartao: cartaoDe(b) });
    }
    return lista;
  }

  // Os pedaços do texto, palavra e espaço, com o nó e a posição. Espaço dentro de peça que não se parte não é quebra.
  function pedacos(c) {
    var el = c.el, toks = [], parte = new Map();
    function inteiro(p) {
      if (parte.has(p)) return parte.get(p);
      var v = false;
      for (var q = p; q && q !== el; q = q.parentElement) {
        var s = getComputedStyle(q);
        if (s.display.indexOf('inline-') === 0 || s.whiteSpace === 'nowrap' || s.whiteSpace === 'pre' || s.position === 'absolute' || s.position === 'fixed') { v = true; break; }
      }
      parte.set(p, v);
      return v;
    }
    (trecho(el) || []).forEach(function (no) {
      if (!no.nodeValue || !visivel(no)) return;
      var preso = inteiro(no.parentElement), re = /\S+|\s+/g, x;
      while ((x = re.exec(no.nodeValue))) {
        toks.push({ no: no, ini: x.index, fim: x.index + x[0].length, txt: x[0], espaco: /^\s/.test(x[0]), quebra: !preso });
      }
    });
    c.toks = toks;
  }
  // O conteúdo depois do texto, como a seta das caixas do mapa, ocupa a última linha.
  function larguraDepois(el) {
    var s = getComputedStyle(el, '::after');
    if (!s.content || s.content === 'none' || s.content === 'normal' || s.display === 'none' || s.position === 'absolute' || s.position === 'fixed' || s.float !== 'none') return 0;
    var m = /^"((?:[^"\\]|\\.)*)"$/.exec(s.content);
    if (!m || !m[1]) return 0;
    var sp = document.createElement('span');
    sp.textContent = m[1].replace(/\\(.)/g, '$1');
    ['fontFamily', 'fontSize', 'fontWeight', 'fontStyle', 'fontStretch', 'letterSpacing', 'paddingLeft', 'paddingRight'].forEach(function (k) { sp.style[k] = s[k]; });
    sp.style.position = 'absolute'; sp.style.visibility = 'hidden'; sp.style.whiteSpace = 'pre';
    el.appendChild(sp);
    var w = sp.getBoundingClientRect().width + (parseFloat(s.marginLeft) || 0) + (parseFloat(s.marginRight) || 0);
    sp.remove();
    return w;
  }
  function medir(c, rg) {
    var el = c.el, toks = c.toks, caixa = el.getBoundingClientRect(), cs = getComputedStyle(el);
    var esquerda = caixa.left + parseFloat(cs.borderLeftWidth) + parseFloat(cs.paddingLeft) + c.indent;
    var x1 = -Infinity, primeiro = Infinity;
    toks.forEach(function (tk) {
      rg.setStart(tk.no, tk.ini); rg.setEnd(tk.no, tk.fim);
      var rs = rg.getClientRects();
      tk.largura = 0;
      if (!rs.length) return;
      var q = rs[rs.length - 1];
      if (!tk.espaco) { x1 = Math.max(x1, q.right); primeiro = Math.min(primeiro, rs[0].left); return; }
      tk.esq = q.left; tk.dir = q.right; tk.largura = q.width;
    });
    // As palavras e os vãos entre elas. Pedaços de palavra em nós vizinhos, sem espaço no meio, são a mesma palavra.
    // O vão desenhado é a quebra possível, e as palavras em volta dão o custo dela.
    var palavras = [], vaos = [], atual = null, vao = null;
    toks.forEach(function (tk) {
      if (!tk.espaco) {
        if (atual !== null && vao === null) { atual += tk.txt; return; }
        if (atual !== null) { palavras.push(atual); vaos.push(vao); }
        atual = tk.txt; vao = null;
        return;
      }
      if (atual === null) return;
      if (vao === null) vao = [];
      vao.push(tk);
    });
    if (atual !== null) palavras.push(atual);
    var esp = [];
    vaos.forEach(function (v, i) {
      var visto = v.filter(function (tk) { return tk.largura > 0.5; });
      if (visto.length !== 1 || !visto[0].quebra) return;
      var tk = visto[0], p = pena(palavras[i], palavras[i + 1]);
      esp.push({ tk: tk, esq: tk.esq, dir: tk.dir, antes: palavras[i], depois: palavras[i + 1], v: p.v, frase: p.frase, forte: p.forte });
    });
    c.m = { x0: Math.min(esquerda, primeiro), x1: x1 + (c.seta || 0), esp: esp, centro: c.centro };
  }
  // A quebra entra antes do espaço, que fica no começo da linha seguinte e some ali.
  function aplicar(c, cortes) {
    for (var i = cortes.length - 1; i >= 0; i--) {
      var tk = c.m.esp[cortes[i]].tk;
      var resto = tk.no.splitText(tk.ini);
      var br = document.createElement('br'); br.className = 'qf';
      resto.parentNode.insertBefore(br, resto);
    }
  }

  function ajusta() {
    var t0 = performance.now();
    // A página inteira, com a faixa do aviso e o rodapé. O seletor de modo fica de fora.
    var raiz = document.body;
    raiz.querySelectorAll('br.qf').forEach(function (b) { var pai = b.parentNode; b.remove(); if (pai) pai.normalize(); });
    var lista = candidatos(raiz);
    // Primeiro todas as leituras, depois todas as escritas, para a página ser desenhada poucas vezes.
    lista.forEach(function (c) { c.antes = linhas(c); });
    lista = lista.filter(function (c) { return (c.antes >= 2 && c.antes <= MAX_LINHAS) || (c.antes === 1 && c.cartao); });
    lista.forEach(function (c) { try { pedacos(c); c.seta = larguraDepois(c.el); } catch (e) { c.toks = []; } });
    var rg = document.createRange();
    // Nada pode ficar sem quebra de linha se uma medida falhar, e por isso a volta ao normal vem no finally.
    var estilos = lista.map(function (c) { var s = c.el.style.whiteSpace; c.el.style.whiteSpace = 'nowrap'; return s; });
    try {
      lista.forEach(function (c) { try { medir(c, rg); } catch (e) { c.m = null; } });
    } finally {
      lista.forEach(function (c, i) { c.el.style.whiteSpace = estilos[i]; });
    }
    lista = lista.filter(function (c) { return c.m; });
    var diario = window.reguaDiario ? [] : null, feitos = [];
    lista.forEach(function (c) {
      if (c.antes < 2) return;
      if (!isFinite(c.m.x1) || !c.m.esp.length) { if (diario) diario.push([c.el, 'sem medida']); return; }
      // A conta precisa bater com o desenho do navegador. Se não bate, o texto fica como está.
      var minimo = minimoDeLinhas(c.m, c.W);
      if (minimo !== c.antes) { if (diario) diario.push([c.el, 'conta ' + minimo + ' x ' + c.antes]); return; }
      var e = escolher(c.m, c.W, c.antes, false);
      if (!e || !e.cortes.length) { if (diario) diario.push([c.el, 'sem escolha']); return; }
      try { aplicar(c, e.cortes); feitos.push(c); } catch (erro) { limpa(c.el); }
    });
    feitos.forEach(function (c) { c.conferido = linhas(c); });
    feitos.forEach(function (c) { if (c.conferido !== c.antes) { limpa(c.el); if (diario) diario.push([c.el, 'conferência ' + c.conferido + ' x ' + c.antes]); } });
    harmoniza(lista);
    if (diario) { diario.tempo = performance.now() - t0; diario.n = lista.length; window.reguaDiario = diario; }
  }

  // Títulos de cartões lado a lado, na mesma fileira da mesma grade, com o mesmo papel no cartão.
  function harmoniza(lista) {
    var grupos = new Map();
    lista.forEach(function (c) {
      if (!c.cartao || !isFinite(c.m.x1)) return;
      var grade = c.cartao.parentElement;
      var topo = Math.round(c.cartao.getBoundingClientRect().top);
      var chave = topo + '|' + c.el.tagName + '.' + Array.prototype.join.call(c.el.classList, '.');
      if (!grupos.has(grade)) grupos.set(grade, new Map());
      var g = grupos.get(grade);
      if (!g.has(chave)) g.set(chave, []);
      g.get(chave).push(c);
    });
    grupos.forEach(function (porFileira, grade) {
      porFileira.forEach(function (itens) {
        if (itens.length < 2) return;
        var alvo = Math.max.apply(null, itens.map(linhas));
        itens.forEach(function (c) {
          var agora = linhas(c);
          if (agora >= alvo) return;
          var e = escolher(c.m, c.W, alvo, true);
          if (!e || e.cortes.length !== alvo - 1) return;
          var altura = grade.getBoundingClientRect().height;
          limpa(c.el);
          aplicar(c, e.cortes);
          if (linhas(c) !== alvo || grade.getBoundingClientRect().height > altura + 0.5) {
            limpa(c.el);
            var de = agora > 1 ? escolher(c.m, c.W, agora, false) : null;
            if (de && de.cortes.length) { aplicar(c, de.cortes); if (linhas(c) !== agora) limpa(c.el); }
          }
        });
      });
    });
  }

  // Se alguma coisa falhar, o texto fica com a quebra do navegador, que é o que a página tem sem script.
  function seguro() {
    try { ajusta(); } catch (e) { document.querySelectorAll('br.qf').forEach(function (b) { var pai = b.parentNode; b.remove(); if (pai) pai.normalize(); }); }
  }
  var espera, largura = window.innerWidth;
  function agenda(ms) { clearTimeout(espera); espera = setTimeout(seguro, ms); }
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(seguro); else seguro();
  window.addEventListener('resize', function () { if (window.innerWidth !== largura) { largura = window.innerWidth; agenda(150); } });
  document.addEventListener('change', function () { agenda(60); });
  document.addEventListener('toggle', function () { agenda(60); }, true);
  // Na impressão a largura muda, e as quebras medidas para a tela saem antes e voltam depois.
  window.addEventListener('beforeprint', function () { clearTimeout(espera); document.querySelectorAll('br.qf').forEach(function (b) { var pai = b.parentNode; b.remove(); if (pai) pai.normalize(); }); });
  window.addEventListener('afterprint', function () { agenda(60); });
  // O clique que muda o desenho da página, como abrir um índice, trocar o modo ou fechar o aviso, refaz as quebras.
  document.addEventListener('click', function (ev) { if (ev.target.closest && ev.target.closest('summary, label, button, input')) agenda(80); });
})();

/* Aviso do estado da teoria, 29/11/2026, por ordem do autor. A faixa do alto some quando o leitor a fecha, e a escolha fica
   no navegador (lexp-aviso) com a data do aviso, para a faixa voltar se o aviso mudar. O botão de compartilhar usa o
   compartilhamento do aparelho e, sem ele, copia o endereço da página. Sem script, a faixa fica à vista e os botões não aparecem. */
(function () {
  var EN = (document.documentElement.lang || '').indexOf('en') === 0;
  var ES = (document.documentElement.lang || '').indexOf('es') === 0;
  // O WhatsApp de cada página, Etapa 1 do plano de 09/12/2026. A mensagem leva o título e o endereço da página na língua em uso.
  document.querySelectorAll('.whatsapp-link').forEach(function (a) {
    var c = document.querySelector('link[rel="canonical"]');
    var u = c ? c.href : location.href;
    var t = document.title.split(' · ')[0];
    a.href = 'https://api.whatsapp.com/send?text=' + encodeURIComponent(t + ' ' + u);
    a.target = '_blank'; a.rel = 'noopener';
    a.hidden = false;
  });
  // O regime em uma página, Etapa 3 do plano de 09/12/2026. O botão de imprimir só aparece com script.
  document.querySelectorAll('.imprimir-botao').forEach(function (b) { b.hidden = false; b.addEventListener('click', function () { window.print(); }); });
  var faixa = document.getElementById('aviso-faixa');
  var fechar = faixa ? faixa.querySelector('.aviso-fechar') : null;
  if (fechar) {
    fechar.hidden = false;
    fechar.addEventListener('click', function () {
      faixa.hidden = true;
      try { localStorage.setItem('lexp-aviso', faixa.getAttribute('data-versao') || '1'); } catch (e) {}
    });
  }
  function reserva(texto) {
    var t = document.createElement('textarea');
    t.value = texto; t.setAttribute('readonly', ''); t.style.position = 'fixed'; t.style.opacity = '0';
    document.body.appendChild(t); t.select();
    try { document.execCommand('copy'); } catch (e) {}
    t.remove();
  }
  document.querySelectorAll('.compartilhar-botao').forEach(function (botao) {
    var status = botao.parentNode.querySelector('.compartilhar-status');
    var canonico = document.querySelector('link[rel="canonical"]');
    var url = canonico ? canonico.href : location.href;
    botao.hidden = false;
    botao.addEventListener('click', function () {
      if (navigator.share) {
        navigator.share({ title: document.title, url: url }).catch(function () {});
        return;
      }
      var feito = function () {
        if (!status) return;
        status.textContent = EN ? 'Link copied.' : (ES ? 'Enlace copiado.' : 'Endereço copiado.');
        setTimeout(function () { status.textContent = ''; }, 2600);
      };
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(url).then(feito, function () { reserva(url); feito(); });
      } else { reserva(url); feito(); }
    });
  });
})();

/* Movimento e links, Etapa 3 do plano de 09/12/2026, inspirados no site da CCS por pedido do autor.
   1. Os nomes que têm página própria viram link na primeira vez que aparecem no texto corrido da página, nas três línguas.
      O link é feito no navegador para não mudar o texto das páginas nem a memória de tradução. Sem script, o texto fica como está.
   2. Blocos, cartões e portas entram na tela com um movimento curto quando o leitor chega a eles. Quem pede menos movimento
      ao sistema não vê animação nenhuma, e sem script tudo já está à vista. */
(function () {
  var lang = (document.documentElement.lang || 'pt').slice(0, 2);
  var C = { pt: '/conceitos/', en: '/en/concepts/', es: '/es/conceptos/' }[lang] || '/conceitos/';
  var R = { pt: '/', en: '/en/', es: '/es/' }[lang] || '/';
  var termos = {
    pt: [['Objeto Imaterial de Consumo', C + 'oic/'], ['objeto imaterial de consumo', C + 'oic/'], ['vulnerabilidade semiótica', C + 'vulnerabilidade-semiotica/'],
         ['equivalência de valor funcional', C + 'equivalencia-de-valor-funcional/'], ['auditabilidade aberta', C + 'auditabilidade-aberta/'],
         ['feixe de fruição governada', C + 'feixe-de-fruicao-governada/'], ['ilícito de arquitetura', C + 'ilicito-de-arquitetura/'],
         ['teleologia abusiva', C + 'teleologia-abusiva/'], ['antecipação hipercuratorial', C + 'antecipacao-hipercuratorial/'],
         ['autometria', C + 'autometria/'], ['Código de Defesa do Consumidor', R + 'legislacao/'], ['Consumidor.gov.br', R + 'como-reclamar/'],
         ['Procon', R + 'como-reclamar/'], ['Juizado', R + 'como-reclamar/'], ['Ministério Público', R + 'aviso/']],
    en: [['Immaterial Object of Consumption', C + 'ioc/'], ['semiotic vulnerability', C + 'semiotic-vulnerability/'],
         ['functional value equivalence', C + 'functional-value-equivalence/'], ['open auditability', C + 'open-auditability/'],
         ['governed enjoyment bundle', C + 'governed-enjoyment-bundle/'], ['unlawful act of architecture', C + 'unlawful-act-of-architecture/'],
         ['abusive teleology', C + 'abusive-teleology/'], ['hypercuratorial anticipation', C + 'hypercuratorial-anticipation/'],
         ['autometry', C + 'autometry/'], ['Consumer Protection Code', R + 'legislation/'], ['Consumidor.gov.br', R + 'how-to-complain/'],
         ['Procon', R + 'how-to-complain/'], ['small claims', R + 'how-to-complain/'], ['Public Prosecutor', R + 'notice/']],
    es: [['Objeto Inmaterial de Consumo', C + 'oic/'], ['objeto inmaterial de consumo', C + 'oic/'], ['vulnerabilidad semiótica', C + 'vulnerabilidad-semiotica/'],
         ['equivalencia de valor funcional', C + 'equivalencia-de-valor-funcional/'], ['auditabilidad abierta', C + 'auditabilidad-abierta/'],
         ['haz de disfrute gobernado', C + 'haz-de-disfrute-gobernado/'], ['ilícito de arquitectura', C + 'ilicito-de-arquitectura/'],
         ['teleología abusiva', C + 'teleologia-abusiva/'], ['anticipación hipercuratorial', C + 'anticipacion-hipercuratorial/'],
         ['autometría', C + 'autometria/'], ['Código de Defensa del Consumidor', R + 'legislacion/'], ['Consumidor.gov.br', R + 'como-reclamar/'],
         ['Procon', R + 'como-reclamar/'], ['Juzgado', R + 'como-reclamar/'], ['Ministerio Público', R + 'aviso/']]
  }[lang] || [];
  var main = document.querySelector('main');
  if (main && termos.length) {
    var aqui = location.pathname.replace(/index\.html$/, '');
    var pula = 'a, h1, h2, h3, h4, blockquote, .citacao, .expansao, figcaption, label, button, code, .marca-acrescimo, .lei-texto, nav, .ciencia, [translate="no"], .pg';
    var usados = {};
    var paragrafos = main.querySelectorAll('p, li, dd');
    termos.forEach(function (par) {
      var termo = par[0], href = par[1];
      if (usados[href] || aqui === href || aqui.indexOf(href) === 0 && href !== R) return;
      var re = new RegExp('(^|[^\\p{L}])(' + termo.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')(?![\\p{L}])', 'u');
      for (var i = 0; i < paragrafos.length; i++) {
        var p = paragrafos[i];
        if (p.closest(pula) || p.offsetParent === null) continue;
        var w = document.createTreeWalker(p, NodeFilter.SHOW_TEXT, null), n;
        while ((n = w.nextNode())) {
          if (n.parentElement.closest(pula)) continue;
          var m = re.exec(n.data);
          if (!m) continue;
          var ini = m.index + m[1].length;
          var depois = n.splitText(ini); depois.splitText(m[2].length);
          var a = document.createElement('a');
          a.href = href; a.className = 'termo-link'; a.textContent = m[2];
          depois.parentNode.replaceChild(a, depois);
          usados[href] = true;
          return;
        }
      }
    });
  }
  if (!('IntersectionObserver' in window) || (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches)) return;
  var alvos = document.querySelectorAll('main :is(.porta, .passo-capa, .cartao, .regime-dever, .segunda-porta, .problemas-lista > li, .partes > li, section.ext, .caixa-citacao, figure)');
  var altura = window.innerHeight;
  var obs = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('entrou'); obs.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -8% 0px' });
  alvos.forEach(function (el, k) {
    if (el.getBoundingClientRect().top < altura) return;
    el.classList.add('vai-entrar');
    el.style.transitionDelay = (k % 4) * 60 + 'ms';
    obs.observe(el);
  });
})();

// Como citar: a data de acesso passa a ser a do dia de quem lê, no formato de cada língua. 09/12/2026.
(function () {
  var l = (document.documentElement.lang || 'pt').slice(0, 2), h = new Date(), d = h.getDate(), m = h.getMonth(), a = h.getFullYear();
  var M = { pt: ['jan.', 'fev.', 'mar.', 'abr.', 'maio', 'jun.', 'jul.', 'ago.', 'set.', 'out.', 'nov.', 'dez.'],
            es: ['ene.', 'feb.', 'mar.', 'abr.', 'may.', 'jun.', 'jul.', 'ago.', 'sept.', 'oct.', 'nov.', 'dic.'],
            en: ['Jan.', 'Feb.', 'Mar.', 'Apr.', 'May', 'June', 'July', 'Aug.', 'Sept.', 'Oct.', 'Nov.', 'Dec.'] };
  var t = l === 'en' ? M.en[m] + ' ' + d + ', ' + a : d + ' ' + (M[l] || M.pt)[m] + ' ' + a;
  var els = document.querySelectorAll('.acesso-data');
  for (var i = 0; i < els.length; i++) els[i].textContent = t;
})();

// A miragem da capa. 10/12/2026, por ordem do autor, estendida no mesmo dia à página inteira.
// Cada bloco de texto e cada imagem da capa nasce como vestígio tremulante, como calor sobre o asfalto,
// e ganha nitidez conforme o cursor se aproxima. Quando o cursor o alcança, o bloco se firma.
// A pergunta abre o acolhimento, e a segunda pergunta só desperta depois da primeira.
// Só onde há cursor de verdade (computador, notebook e tablet com mouse) e sem pedido de movimento reduzido.
// Bloco que fica seis segundos à vista sem ser alcançado se firma sozinho. Teclado e toque revelam tudo.
(function () {
  if (!window.matchMedia || !matchMedia('(any-hover: hover) and (any-pointer: fine)').matches) return;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var inicio = document.querySelector('.pagina-inicio');
  if (!inicio) return;
  var SEL = 'h1.chamada, h2, h3, p, figure, .mapa-no, li:not(:has(p, h2, h3, figure, li))';
  var pecas = [];
  inicio.querySelectorAll(SEL).forEach(function (el) {
    if (el.parentElement && el.parentElement.closest(SEL) && inicio.contains(el.parentElement.closest(SEL))) return;
    if (el.closest('.ciencia, .so-leitor, .leis-pagina')) return;
    pecas.push(el);
  });
  if (!pecas.length) return;
  var NS = 'http://www.w3.org/2000/svg';
  var svg = document.createElementNS(NS, 'svg');
  svg.setAttribute('aria-hidden', 'true'); svg.setAttribute('focusable', 'false');
  svg.style.cssText = 'position:absolute;width:0;height:0;overflow:hidden';
  document.body.appendChild(svg);
  var defs = document.createElementNS(NS, 'defs'); svg.appendChild(defs);
  var R = 240, ESPERA = 6000;
  var estado = pecas.map(function (el, i) {
    var f = document.createElementNS(NS, 'filter');
    f.setAttribute('id', 'miragem-' + i);
    f.setAttribute('x', '-5%'); f.setAttribute('y', '-20%'); f.setAttribute('width', '110%'); f.setAttribute('height', '140%');
    var t = document.createElementNS(NS, 'feTurbulence');
    t.setAttribute('type', 'fractalNoise'); t.setAttribute('numOctaves', '2'); t.setAttribute('seed', String(3 + i % 40));
    t.setAttribute('baseFrequency', '0.012 0.09'); t.setAttribute('result', 'ruido');
    var d = document.createElementNS(NS, 'feDisplacementMap');
    d.setAttribute('in', 'SourceGraphic'); d.setAttribute('in2', 'ruido');
    d.setAttribute('xChannelSelector', 'R'); d.setAttribute('yChannelSelector', 'G'); d.setAttribute('scale', '14');
    f.appendChild(t); f.appendChild(d); defs.appendChild(f);
    el.classList.add('miragem');
    return { el: el, t: t, d: d, v: 0, firme: false, i: i, visto: 0 };
  });
  function achar(sel) { return estado.filter(function (x) { return x.el.matches(sel); })[0] || null; }
  var chamada = achar('.cena-titulo .chamada'), segunda = achar('.segunda-porta > h2');
  estado.forEach(function (e) {
    if (e.el.matches('.cena-titulo .acolhimento > p')) e.ant = chamada;
    else if (e === segunda) e.ant = chamada;
    else if (e.el.closest('.segunda-porta')) e.ant = segunda;
    else e.ant = null;
  });
  var mx = -1e4, my = -1e4, mexeu = false, t0 = performance.now();
  function desenhar(e, v) {
    var s = e.el.style;
    s.opacity = (0.1 + 0.9 * v).toFixed(3);
    s.filter = v > 0.985 ? 'none' : 'url(#miragem-' + e.i + ') blur(' + ((1 - v) * 3).toFixed(2) + 'px)';
    e.d.setAttribute('scale', ((1 - v) * 14).toFixed(2));
  }
  function firmar(e) {
    if (e.firme) return;
    e.firme = true; e.v = 1;
    e.el.style.opacity = ''; e.el.style.filter = '';
    e.el.classList.add('firme');
  }
  function firmarTudo() { estado.forEach(firmar); }
  function distancia(r) {
    var dx = Math.max(r.left - mx, 0, mx - r.right), dy = Math.max(r.top - my, 0, my - r.bottom);
    return Math.sqrt(dx * dx + dy * dy);
  }
  function quadro(agora) {
    var vivas = 0, tempo = (agora - t0) / 1000, alto = window.innerHeight;
    estado.forEach(function (e) {
      if (e.firme) return;
      vivas++;
      if (e.el.offsetParent === null && getComputedStyle(e.el).position !== 'fixed') { e.visto = 0; return; }
      var r = e.el.getBoundingClientRect();
      if (r.bottom < -alto || r.top > alto * 2) { e.visto = 0; return; }
      var aberta = !e.ant || e.ant.firme || e.ant.el.offsetParent === null;
      var aVista = r.bottom > 0 && r.top < alto;
      if (aberta && aVista) { if (!e.visto) e.visto = agora; else if (agora - e.visto > ESPERA) { firmar(e); return; } }
      else e.visto = 0;
      var alvo = 0;
      if (aberta && mexeu) alvo = Math.max(0, 1 - distancia(r) / R);
      e.v += (alvo - e.v) * (alvo > e.v ? 0.09 : 0.04);
      if (aberta && alvo >= 0.999 && e.v > 0.93) { firmar(e); return; }
      if (!aVista) return;
      var fx = 0.010 + 0.004 * Math.sin(tempo * 0.9 + e.i), fy = 0.08 + 0.025 * Math.sin(tempo * 1.7 + e.i * 2);
      e.t.setAttribute('baseFrequency', fx.toFixed(4) + ' ' + fy.toFixed(4));
      desenhar(e, e.v);
    });
    if (vivas) requestAnimationFrame(quadro);
  }
  estado.forEach(function (e) { desenhar(e, 0); });
  requestAnimationFrame(quadro);
  window.addEventListener('pointermove', function (ev) {
    if (ev.pointerType && ev.pointerType !== 'mouse' && ev.pointerType !== 'pen') { firmarTudo(); return; }
    mexeu = true; mx = ev.clientX; my = ev.clientY;
  }, { passive: true });
  window.addEventListener('touchstart', firmarTudo, { passive: true, once: true });
  window.addEventListener('keydown', function (ev) { if (ev.key === 'Tab' || ev.key === ' ' || ev.key.indexOf('Arrow') === 0 || ev.key.indexOf('Page') === 0 || ev.key === 'End') firmarTudo(); });
  // Busca no navegador e impressão pedem o texto inteiro.
  window.addEventListener('beforeprint', firmarTudo);
  document.addEventListener('click', function (ev) { if (ev.target.closest && ev.target.closest('.chave-mestra, .degraus')) setTimeout(firmarTudo, 0); });
})();
