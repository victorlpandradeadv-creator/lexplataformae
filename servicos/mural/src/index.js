// Serviço do mural do lexplataformae. Etapa 2 do plano de ação de 09/12/2026.
// Recebe relatos e manifestações, guarda no D1, deixa o pesquisador moderar e avisa o GitHub
// quando alguma coisa pública muda. O site continua estático. Só o aprovado vai ao repositório.

const SITE = "https://lexplataformae.com.br";
const ORIGENS = [SITE, "https://www.lexplataformae.com.br", "http://localhost:8000"];
const LIMITES = { nome: 80, empresa: 120, plataforma: 120, ocorrido: 6000, tentativas: 3000, situacao: 2000, desfecho: 3000, cargo: 120, texto: 8000, email: 200 };

const CRITERIOS = {
  "pessoa-fisica": "O relato nomeia ou identifica uma pessoa física.",
  "dados-sensiveis": "O relato traz dados sensíveis que não podem ser publicados.",
  "menor": "O relato identifica uma criança ou um adolescente.",
  "sem-relacao": "O relato não trata de plataforma digital nem do que ela governa.",
  "ofensa": "O relato tem ofensa, ameaça ou discurso de ódio.",
  "sem-fato": "O relato não conta um fato, só opinião ou propaganda.",
  "duplicado": "O mesmo relato já foi recebido.",
  "sem-aceite": "Faltou o aceite da licença ou a declaração de maioridade para publicar.",
};

export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    const cors = corsDe(req);
    if (req.method === "OPTIONS") return new Response(null, { status: 204, headers: cors });
    try {
      // Nada do serviço vai aos buscadores. Os relatos ficam fora deles, por ordem do autor de 13/12/2026.
      if (url.pathname === "/robots.txt") return new Response("User-agent: *\nDisallow: /\n", { headers: { "Content-Type": "text/plain; charset=utf-8" } });
      if (url.pathname === "/publicados.json" && req.method === "GET") return json(await publicados(env), 200, { ...cors, "Cache-Control": "public, max-age=300", "X-Robots-Tag": "noindex, nofollow" });
      if (url.pathname === "/relato" && req.method === "POST") return await receberRelato(req, env, cors);
      if (url.pathname === "/relato/desfecho" && req.method === "POST") return await atualizarDesfecho(req, env, cors);
      if (url.pathname === "/relato/retirar" && req.method === "POST") return await retirar(req, env, cors);
      if (url.pathname === "/relato/meu" && req.method === "GET") return await meuRelato(url, env, cors);
      if (url.pathname === "/manifestacao" && req.method === "POST") return await receberManifestacao(req, env, cors);
      if (url.pathname.startsWith("/admin")) return await admin(req, env, url);
      return new Response("Não encontrado", { status: 404, headers: cors });
    } catch (e) {
      return json({ ok: false, erro: "Não foi possível concluir agora. Tente de novo em alguns minutos." }, 500, cors);
    }
  },
};

// ---------- utilitários ----------

function corsDe(req) {
  const o = req.headers.get("Origin");
  return ORIGENS.includes(o) ? { "Access-Control-Allow-Origin": o, "Access-Control-Allow-Methods": "GET, POST", "Access-Control-Allow-Headers": "Content-Type", Vary: "Origin" } : {};
}

function json(dados, status = 200, headers = {}) {
  return new Response(JSON.stringify(dados), { status, headers: { "Content-Type": "application/json; charset=utf-8", ...headers } });
}

async function corpo(req) {
  const tipo = req.headers.get("Content-Type") || "";
  if (tipo.includes("application/json")) return await req.json();
  const f = await req.formData();
  const o = {};
  for (const [k, v] of f.entries()) o[k] = typeof v === "string" ? v : "";
  o.__formulario = true;
  return o;
}

function limpo(v, campo) {
  if (typeof v !== "string") return "";
  return v.replace(/\r\n/g, "\n").replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F]/g, "").trim().slice(0, LIMITES[campo] || 500);
}

function marcado(v) {
  return v === true || v === "1" || v === "on" || v === "sim";
}

function agora() {
  return new Date().toISOString();
}

function novoId(n = 8) {
  const a = "abcdefghjkmnpqrstuvwxyz23456789";
  const b = crypto.getRandomValues(new Uint8Array(n));
  return Array.from(b, (x) => a[x % a.length]).join("");
}

async function hash(t) {
  const d = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(t));
  return Array.from(new Uint8Array(d), (x) => x.toString(16).padStart(2, "0")).join("");
}

function emailValido(e) {
  return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(e);
}

// Quem envia pelo formulário sem script volta para a página do site com o resultado no endereço.
function resposta(dados, origem, cors, voltar) {
  if (origem.__formulario) {
    const destino = new URL(voltar, SITE);
    destino.searchParams.set(dados.ok ? "enviado" : "erro", dados.ok ? (dados.id || "1") : "1");
    if (dados.token) destino.hash = "chave=" + dados.token;
    return Response.redirect(destino.toString(), 303);
  }
  return json(dados, dados.ok ? 200 : 400, cors);
}

// Campo escondido que só robô preenche. Quem preenche recebe sucesso falso e nada é gravado.
function robo(o) {
  return (o.site_pessoal || "").length > 0;
}

async function avisarGithub(env, motivo) {
  if (!env.GITHUB_TOKEN || !env.GITHUB_REPO) return;
  await fetch(`https://api.github.com/repos/${env.GITHUB_REPO}/dispatches`, {
    method: "POST",
    headers: { Authorization: `Bearer ${env.GITHUB_TOKEN}`, Accept: "application/vnd.github+json", "User-Agent": "lexplataformae-mural", "Content-Type": "application/json" },
    body: JSON.stringify({ event_type: "mural", client_payload: { motivo } }),
  });
}

// ---------- público ----------

async function publicados(env) {
  const r = await env.DB.prepare(
    "SELECT id, exibicao, nome, empresa, plataforma, ocorrido, tentativas, situacao, resolvido, desfecho, desfecho_em, desfecho_ok, criado_em, publicado_em FROM relatos WHERE estado = 'aprovado' ORDER BY publicado_em DESC"
  ).all();
  const m = await env.DB.prepare(
    "SELECT id, relato_id, como, nome, cargo, empresa, texto, selo_oficial, criado_em, publicado_em FROM manifestacoes WHERE estado = 'publicada' ORDER BY publicado_em ASC"
  ).all();
  const relatos = r.results.map(({ desfecho_ok, ...x }) => ({ ...x, nome: x.exibicao === "nome" ? x.nome : null, desfecho: desfecho_ok ? x.desfecho : null, desfecho_em: desfecho_ok ? x.desfecho_em : null }));
  return { gerado_em: agora(), relatos, manifestacoes: m.results };
}

async function receberRelato(req, env, cors) {
  const o = await corpo(req);
  if (robo(o)) return resposta({ ok: true, id: "ok" }, o, cors, "/conte/");
  const exibicao = ["nome", "anonimo", "pesquisador"].includes(o.exibicao) ? o.exibicao : "anonimo";
  const d = {
    nome: limpo(o.nome, "nome"),
    email: limpo(o.email, "email"),
    empresa: limpo(o.empresa, "empresa"),
    plataforma: limpo(o.plataforma, "plataforma"),
    ocorrido: limpo(o.ocorrido, "ocorrido"),
    tentativas: limpo(o.tentativas, "tentativas"),
    situacao: limpo(o.situacao, "situacao"),
    resolvido: ["sim", "nao", "em-parte", "nao-sei"].includes(o.resolvido) ? o.resolvido : "nao-sei",
  };
  const erros = [];
  if (d.ocorrido.length < 40) erros.push("Conte o que aconteceu em pelo menos algumas linhas.");
  if (!marcado(o.aceite_privacidade)) erros.push("É preciso concordar com a política de privacidade.");
  if (exibicao !== "pesquisador") {
    if (!marcado(o.maior_idade)) erros.push("Para publicar, é preciso ter 18 anos ou mais.");
    if (!marcado(o.aceite_licenca)) erros.push("Para publicar, é preciso aceitar a licença do relato.");
  }
  if (exibicao === "nome" && d.nome.length < 2) erros.push("Para publicar com nome, escreva o nome que deve aparecer.");
  if (d.email && !emailValido(d.email)) erros.push("O e-mail parece incompleto.");
  if (erros.length) return resposta({ ok: false, erros }, o, cors, "/conte/");

  const id = novoId();
  const token = novoId(24);
  const t = agora();
  await env.DB.prepare(
    `INSERT INTO relatos (id, token_hash, criado_em, atualizado_em, exibicao, nome, email, empresa, plataforma, ocorrido, tentativas, situacao, resolvido, maior_idade, aceite_privacidade, aceite_licenca, estado)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`
  ).bind(id, await hash(token), t, t, exibicao, exibicao === "nome" ? d.nome : null, d.email || null, d.empresa, d.plataforma, d.ocorrido, d.tentativas, d.situacao, d.resolvido,
    marcado(o.maior_idade) ? 1 : 0, 1, marcado(o.aceite_licenca) ? 1 : 0, exibicao === "pesquisador" ? "privado" : "recebido").run();
  return resposta({ ok: true, id, token }, o, cors, "/conte/");
}

async function relatoPorToken(env, id, token) {
  if (!id || !token) return null;
  const r = await env.DB.prepare("SELECT * FROM relatos WHERE id = ?").bind(id).first();
  if (!r || r.token_hash !== (await hash(token))) return null;
  return r;
}

async function meuRelato(url, env, cors) {
  const r = await relatoPorToken(env, url.searchParams.get("id"), url.searchParams.get("chave"));
  if (!r) return json({ ok: false, erro: "Relato não encontrado com esta chave." }, 404, cors);
  return json({ ok: true, relato: { id: r.id, estado: r.estado, exibicao: r.exibicao, empresa: r.empresa, ocorrido: r.ocorrido, resolvido: r.resolvido, desfecho: r.desfecho, criado_em: r.criado_em } }, 200, cors);
}

async function atualizarDesfecho(req, env, cors) {
  const o = await corpo(req);
  const r = await relatoPorToken(env, o.id, o.chave);
  if (!r) return resposta({ ok: false }, o, cors, "/conte/meu/");
  const desfecho = limpo(o.desfecho, "desfecho");
  const resolvido = ["sim", "nao", "em-parte", "nao-sei"].includes(o.resolvido) ? o.resolvido : r.resolvido;
  const t = agora();
  // O desfecho novo passa pela moderação, sozinho. O relato continua no ar e a marca de resolvido muda na hora.
  await env.DB.prepare("UPDATE relatos SET desfecho = ?, desfecho_em = ?, desfecho_ok = 0, resolvido = ?, atualizado_em = ? WHERE id = ?").bind(desfecho, t, resolvido, t, r.id).run();
  if (r.estado === "aprovado") await avisarGithub(env, "resolvido");
  return resposta({ ok: true, id: r.id }, o, cors, "/conte/meu/");
}

async function retirar(req, env, cors) {
  const o = await corpo(req);
  const r = await relatoPorToken(env, o.id, o.chave);
  if (!r) return resposta({ ok: false }, o, cors, "/conte/meu/");
  // A retirada apaga o conteúdo. Fica só o registro de que houve um relato retirado, sem texto nem contato.
  await env.DB.prepare(
    "UPDATE relatos SET estado = 'retirado', nome = NULL, email = NULL, ocorrido = '', tentativas = '', situacao = '', desfecho = NULL, atualizado_em = ? WHERE id = ?"
  ).bind(agora(), r.id).run();
  await env.DB.prepare("UPDATE manifestacoes SET estado = 'retirada' WHERE relato_id = ?").bind(r.id).run();
  if (r.estado === "aprovado") await avisarGithub(env, "retirada");
  return resposta({ ok: true, id: r.id }, o, cors, "/conte/meu/");
}

async function receberManifestacao(req, env, cors) {
  const o = await corpo(req);
  if (robo(o)) return resposta({ ok: true, id: "ok" }, o, cors, "/manifestacao/");
  const d = {
    como: o.como === "empresa" ? "empresa" : "pessoa",
    relato_id: limpo(o.relato_id, "nome") || null,
    nome: limpo(o.nome, "nome"),
    cargo: limpo(o.cargo, "cargo"),
    empresa: limpo(o.empresa, "empresa"),
    email: limpo(o.email, "email"),
    texto: limpo(o.texto, "texto"),
  };
  const erros = [];
  if (d.nome.length < 2) erros.push("Quem se manifesta assina com o próprio nome.");
  if (d.empresa.length < 2) erros.push("Diga de qual empresa se trata.");
  if (!emailValido(d.email)) erros.push("O e-mail é necessário para a conferência.");
  if (d.texto.length < 20) erros.push("A manifestação está curta demais.");
  if (!marcado(o.aceite_licenca)) erros.push("É preciso autorizar a publicação nos termos da licença do site.");
  if (d.relato_id) {
    const r = await env.DB.prepare("SELECT estado FROM relatos WHERE id = ?").bind(d.relato_id).first();
    if (!r || r.estado !== "aprovado") erros.push("O relato indicado não está publicado.");
  }
  if (erros.length) return resposta({ ok: false, erros }, o, cors, "/manifestacao/");
  const id = novoId();
  await env.DB.prepare(
    "INSERT INTO manifestacoes (id, criado_em, relato_id, como, nome, cargo, empresa, email, texto, aceite_licenca) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 1)"
  ).bind(id, agora(), d.relato_id, d.como, d.nome, d.cargo, d.empresa, d.email, d.texto).run();
  return resposta({ ok: true, id }, o, cors, "/manifestacao/");
}

// ---------- moderação ----------
// Protegida pelo Cloudflare Access na rota /admin, e, por garantia, pela senha guardada em ADMIN_SENHA.

function autorizado(req, env) {
  if (req.headers.get("Cf-Access-Authenticated-User-Email") && env.ADMIN_EMAIL && req.headers.get("Cf-Access-Authenticated-User-Email") === env.ADMIN_EMAIL) return true;
  const a = req.headers.get("Authorization") || "";
  if (!env.ADMIN_SENHA || !a.startsWith("Basic ")) return false;
  const [, senha] = atob(a.slice(6)).split(":");
  return senha === env.ADMIN_SENHA;
}

function esc(t) {
  return String(t ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
}

async function admin(req, env, url) {
  if (!autorizado(req, env)) return new Response("Acesso restrito", { status: 401, headers: { "WWW-Authenticate": 'Basic realm="mural"' } });
  if (req.method === "POST") {
    const f = await req.formData();
    const tipo = f.get("tipo");
    const id = f.get("id");
    const acao = f.get("acao");
    const criterio = f.get("criterio") || null;
    const t = agora();
    if (tipo === "relato") {
      if (acao === "aprovar") await env.DB.prepare("UPDATE relatos SET estado = 'aprovado', criterio = NULL, moderado_em = ?, publicado_em = COALESCE(publicado_em, ?) WHERE id = ? AND estado IN ('recebido', 'recusado')").bind(t, t, id).run();
      if (acao === "recusar") await env.DB.prepare("UPDATE relatos SET estado = 'recusado', criterio = ?, moderado_em = ? WHERE id = ?").bind(criterio, t, id).run();
      if (acao === "desfecho") await env.DB.prepare("UPDATE relatos SET desfecho_ok = 1, moderado_em = ? WHERE id = ?").bind(t, id).run();
      if (acao === "despublicar") await env.DB.prepare("UPDATE relatos SET estado = 'recusado', criterio = ?, moderado_em = ? WHERE id = ? AND estado = 'aprovado'").bind(criterio, t, id).run();
    }
    if (tipo === "manifestacao") {
      if (acao === "publicar") await env.DB.prepare("UPDATE manifestacoes SET estado = 'publicada', moderado_em = ?, publicado_em = COALESCE(publicado_em, ?) WHERE id = ?").bind(t, t, id).run();
      if (acao === "selo") await env.DB.prepare("UPDATE manifestacoes SET selo_oficial = 1, moderado_em = ? WHERE id = ? AND como = 'empresa'").bind(t, id).run();
      if (acao === "recusar") await env.DB.prepare("UPDATE manifestacoes SET estado = 'recusada', criterio = ?, moderado_em = ? WHERE id = ?").bind(criterio, t, id).run();
    }
    await avisarGithub(env, `${tipo}-${acao}`);
    return Response.redirect(url.origin + "/admin", 303);
  }
  const rel = (await env.DB.prepare("SELECT * FROM relatos WHERE estado IN ('recebido', 'privado', 'aprovado') ORDER BY criado_em DESC LIMIT 200").all()).results;
  const man = (await env.DB.prepare("SELECT * FROM manifestacoes WHERE estado IN ('recebida', 'publicada') ORDER BY criado_em DESC LIMIT 200").all()).results;
  const opcoes = Object.entries(CRITERIOS).map(([k, v]) => `<option value="${k}">${esc(v)}</option>`).join("");
  const bloco = (x) => `<article class="${x.estado}"><p class="meta">${esc(x.id)} · ${esc(x.estado)} · ${esc(x.exibicao)} · ${esc(x.criado_em.slice(0, 10))}${x.email ? " · " + esc(x.email) : ""}</p>
    <p><b>${esc(x.exibicao === "nome" ? x.nome : "Anônimo")}</b> sobre <b>${esc(x.empresa || "empresa não dita")}</b> ${x.plataforma ? "(" + esc(x.plataforma) + ")" : ""}</p>
    <p class="t">${esc(x.ocorrido)}</p>${x.tentativas ? `<p class="t"><i>Já tentei</i> ${esc(x.tentativas)}</p>` : ""}${x.situacao ? `<p class="t"><i>Hoje</i> ${esc(x.situacao)}</p>` : ""}
    <p><i>Resolvido</i> ${esc(x.resolvido)}${x.desfecho ? " · " + esc(x.desfecho) : ""}</p>
    ${x.estado === "privado" ? "<p><i>Só para o pesquisador. Não se publica.</i></p>" : `<form method="post"><input type="hidden" name="tipo" value="relato"><input type="hidden" name="id" value="${esc(x.id)}">
    ${x.estado === "recebido" ? '<button name="acao" value="aprovar">Aprovar inteiro</button>' : ""}${x.desfecho && !x.desfecho_ok ? '<button name="acao" value="desfecho">Aprovar o desfecho</button>' : ""}
    <select name="criterio">${opcoes}</select><button name="acao" value="${x.estado === "aprovado" ? "despublicar" : "recusar"}">${x.estado === "aprovado" ? "Tirar do ar" : "Recusar inteiro"}</button></form>`}</article>`;
  const blocoM = (x) => `<article class="${x.estado}"><p class="meta">${esc(x.id)} · ${esc(x.estado)} · ${esc(x.como)} · ${esc(x.email)}${x.relato_id ? " · relato " + esc(x.relato_id) : ""}${x.selo_oficial ? " · selo oficial" : ""}</p>
    <p><b>${esc(x.nome)}</b>${x.cargo ? ", " + esc(x.cargo) : ""}, ${esc(x.empresa)}</p><p class="t">${esc(x.texto)}</p>
    <form method="post"><input type="hidden" name="tipo" value="manifestacao"><input type="hidden" name="id" value="${esc(x.id)}">
    ${x.estado === "recebida" ? '<button name="acao" value="publicar">Publicar</button>' : ""}${x.como === "empresa" && !x.selo_oficial ? '<button name="acao" value="selo">Documentos conferidos, dar selo</button>' : ""}
    <select name="criterio">${opcoes}</select><button name="acao" value="recusar">Recusar</button></form></article>`;
  return new Response(`<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta name="viewport" content="width=device-width,initial-scale=1">
  <title>Moderação do mural</title><style>body{font:16px/1.5 system-ui;max-width:60rem;margin:2rem auto;padding:0 1rem}article{border:1px solid #ccc;padding:1rem;margin:1rem 0}
  .aprovado{border-color:#2a7}.privado{background:#f4f4f4}.meta{font-size:.8rem;color:#666}.t{white-space:pre-wrap}button,select{margin:.2rem}</style></head>
  <body><h1>Moderação do mural</h1><p>Aprovar ou recusar inteiro. Nunca reescrever.</p><h2>Relatos</h2>${rel.map(bloco).join("") || "<p>Nada por agora.</p>"}
  <h2>Manifestações</h2>${man.map(blocoM).join("") || "<p>Nada por agora.</p>"}</body></html>`, { headers: { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store" } });
}
