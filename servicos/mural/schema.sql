-- Banco do mural do lexplataformae, Etapa 2 do plano de ação de 09/12/2026.
-- Fica no Cloudflare D1, fora do repositório público. Só o que é aprovado sai daqui para o site.

CREATE TABLE IF NOT EXISTS relatos (
  id TEXT PRIMARY KEY,                 -- identificador público, curto
  token_hash TEXT NOT NULL,            -- hash do link secreto de quem relatou (retirar e atualizar o desfecho)
  criado_em TEXT NOT NULL,
  atualizado_em TEXT NOT NULL,
  exibicao TEXT NOT NULL CHECK (exibicao IN ('nome', 'anonimo', 'pesquisador')),
  nome TEXT,                           -- só usado quando exibicao = 'nome'
  email TEXT,                          -- nunca publicado, opcional
  empresa TEXT,
  plataforma TEXT,
  ocorrido TEXT NOT NULL,
  tentativas TEXT,
  situacao TEXT,
  resolvido TEXT CHECK (resolvido IN ('sim', 'nao', 'em-parte', 'nao-sei')),
  desfecho TEXT,                       -- atualização posterior de quem relatou
  desfecho_em TEXT,
  desfecho_ok INTEGER NOT NULL DEFAULT 0, -- o desfecho novo passa pela moderação antes de aparecer
  maior_idade INTEGER NOT NULL DEFAULT 0,
  aceite_privacidade INTEGER NOT NULL DEFAULT 0,
  aceite_licenca INTEGER NOT NULL DEFAULT 0,
  estado TEXT NOT NULL DEFAULT 'recebido' CHECK (estado IN ('recebido', 'aprovado', 'recusado', 'retirado', 'privado')),
  criterio TEXT,                       -- critério público da recusa ou do tratamento próprio
  moderado_em TEXT,
  publicado_em TEXT
);

CREATE INDEX IF NOT EXISTS relatos_estado ON relatos (estado);

CREATE TABLE IF NOT EXISTS manifestacoes (
  id TEXT PRIMARY KEY,
  criado_em TEXT NOT NULL,
  relato_id TEXT,                      -- vazio quando é posição geral, fora de um relato
  como TEXT NOT NULL CHECK (como IN ('pessoa', 'empresa')),
  nome TEXT NOT NULL,
  cargo TEXT,
  empresa TEXT NOT NULL,
  email TEXT NOT NULL,                 -- para empresa, precisa ser do domínio oficial
  texto TEXT NOT NULL,
  aceite_licenca INTEGER NOT NULL DEFAULT 0,
  estado TEXT NOT NULL DEFAULT 'recebida' CHECK (estado IN ('recebida', 'publicada', 'recusada', 'retirada')),
  selo_oficial INTEGER NOT NULL DEFAULT 0,  -- só depois da comprovação, conferida fora do formulário
  criterio TEXT,
  moderado_em TEXT,
  publicado_em TEXT
);

CREATE INDEX IF NOT EXISTS manifestacoes_estado ON manifestacoes (estado);
