# Serviço do mural

Guarda os relatos e as manifestações do site até a moderação. Roda no Cloudflare Workers, com banco no D1, no plano gratuito. O que é só para o pesquisador nunca sai daqui. O aprovado vai ao site pelo `publicados.json`, que a ação `.github/workflows/mural.yml` lê.

## Pôr no ar

Com o Node instalado, numa pasta com este repositório.

1. `cd servicos/mural` e `npx wrangler login`, que abre o navegador na conta da Cloudflare.
2. `npx wrangler d1 create lexplataformae-mural` e copiar o `database_id` que ele mostra para o `wrangler.toml`.
3. `npx wrangler d1 execute lexplataformae-mural --remote --file=schema.sql`
4. `npx wrangler secret put ADMIN_SENHA` e `npx wrangler secret put GITHUB_TOKEN`.
5. `npx wrangler deploy`. O endereço sai como `https://lexplataformae-mural.<conta>.workers.dev`.
6. Pôr esse endereço em `MURAL_API`, em `ferramentas/gerar_site.py`, e na variável `MURAL_API` do repositório no GitHub (Settings, Secrets and variables, Actions, Variables). Gerar e publicar o site. O formulário só aparece quando `MURAL_API` está preenchido.

Opcional e recomendado. No painel da Cloudflare, Zero Trust, Access, proteger o caminho `/admin` do worker com o e-mail do autor. A senha continua valendo como segunda trava.

## Moderar

`<endereço>/admin`. Cada relato se aprova ou se recusa inteiro, com um dos critérios públicos. Não há botão de editar, de propósito. Cada aprovação, retirada ou desfecho avisa o GitHub, e o site se refaz sozinho em poucos minutos.
