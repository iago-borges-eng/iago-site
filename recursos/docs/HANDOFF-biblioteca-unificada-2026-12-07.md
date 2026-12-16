# HANDOFF — Biblioteca unificada de guias em /recursos/

> Auto-contido. Qualquer terminal (ou o Iago) retoma só com este arquivo.
> Data: 2026-12-07. Branch: `feat/recursos-biblioteca-unificada`. Commit base: `b1925ff`.
> Repo: `iago-site` (iagobald.com.br, Cloudflare Pages, deploy no push pra `main`).

## Estado em uma frase

**NO AR desde 07/12/2026.** Mergeado na `main` e cutover feito: banco com **31 em `ativo`** (catálogo novo) e 65 em `inativo` (60 prompts antigos + 5 off-foco). Index lê `status='ativo'`. O resto deste doc descreve o que foi feito, como editar/regenerar e como reverter se precisar.

> Atualizações pós-lançamento (07/12): páginas de guia temáveis (claro/escuro via site.js); logos de ferramenta no hero e no card; badge de área no card; ferramentas reauditadas (texto = Claude+ChatGPT+Gemini etc.); os 6 guias antigos padronizados (travessão/emoji/vendas); e os **25 guias ENRIQUECIDOS à mão** (outcome, callout, moldura por prompt, nota "o que esperar", fecho "na rotina"). ⚠️ `gen_guias.py` agora tem guard e NÃO sobrescreve guia com `class="outcome"`: editar guia existente = editar o HTML direto. Gabarito de riqueza: `conteudo-para-instagram/index.html`.

## O que é esta entrega

A página `/recursos/` deixa de ter 3 blocos desconexos (abas por ferramenta, seção "Gestão", lista de prompts rasos) e vira **uma biblioteca única filtrável**. Os 60 prompts rasos viraram 25 guias ricos (página própria cada um). Os 6 guias que já existiam entram no mesmo catálogo. Total: 31 guias.

- Filtro: 3 grupos multi-seleção (Ferramenta, Profissão, Área). **E entre grupos, OU dentro do grupo. Lista vazia = universal (aparece sempre).**
- Fonte única do conteúdo: **`recursos/docs/biblioteca-guias-unificada.md`** (aprovado pelo Iago). As páginas e o SQL do catálogo são GERADOS desse arquivo por `recursos/docs/gen_guias.py`.

## O que já está feito (git, branch `feat/recursos-biblioteca-unificada`)

- **25 páginas de guia** em `recursos/<slug>/index.html` (padrão das 6 que já existiam, usam `../style.css`, caixa de prompt `.gpromptbox` com botão `.gpcopy`).
- **`recursos/index.html`** reescrita: hero curto "Aprenda fazendo" + banner do diagnóstico compacto (sem lead, sem "Biblioteca", sem "Guias de IA pra usar hoje"); abas/Gestão/prompts-de-uma-linha removidos; filtros logo no topo + grade de cards. **Query: constante `var STATUS = 'rascunho'`** (pré-lançamento mostra o catálogo novo sem precisar de parâmetro). **No cutover: trocar `STATUS` para `'ativo'`.** Ordem da grade: os 6 guias já existentes (mais bem feitos: Muse, Claude, Lovable) no topo (sort_order 1-6), os 25 novos em seguida (7-31).
- **`sitemap.xml`**: +25 URLs dos guias (lastmod 2026-12-07). As 6 URLs antigas intactas.
- **`recursos/docs/`**: `biblioteca-guias-unificada.md` (fonte única), `gen_guias.py` (gerador), `catalogo.sql` (inserts gerados), e este handoff.

## Estado do banco (Supabase iago-bald = projeto `rgunvvbtqeugzzxfnvhi`)

Tabela `public.recursos`. Já aplicado via MCP (migrations):
- Colunas novas: `descricao text`, `ferramentas text[]`, `profissoes text[]`, `funcoes text[]`, `n_prompts int`. Reusa a coluna existente `link_url` para a URL do guia.
- `categoria` virou **nullable** (era NOT NULL, legado, o novo modelo não usa).
- Policy de leitura anon afrouxada: `recursos_anon_read` passou de `status = 'ativo'` para **`status <> 'inativo'`** (pra o `?preview=1` conseguir ler rascunho). A página antiga consulta `status = 'ativo'` explicitamente, então nada muda nela.
- Linhas: **31 em `status='rascunho'`** (o catálogo novo, sort_order 1..31), **60 em `ativo`** (os prompts antigos, intocados), **5 em `inativo`** (Veo/HeyGen/CapCut/ElevenLabs, continuam fora).

Pra re-inserir o catálogo (idempotente): rodar o conteúdo de `recursos/docs/catalogo.sql` com um `delete from recursos where status='rascunho';` antes (ou regerar com `gen_guias.py`).

## Como verificar ao vivo

Preview (Cloudflare, após `git push` da branch): abrir `https://<preview>.iago-site.pages.dev/recursos/?preview=1`.

Local:
```
cd ~/Code/40-produtos/iago-site && python3 -m http.server 8777 &
# Chrome headless:
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --virtual-time-budget=12000 \
  --screenshot=/tmp/shot.png "http://localhost:8777/recursos/?preview=1"
```
Checagem da lógica do filtro (via REST, mesma chave da página):
```
curl -s "https://rgunvvbtqeugzzxfnvhi.supabase.co/rest/v1/recursos?status=eq.rascunho&select=titulo,ferramentas,profissoes,funcoes&order=sort_order" \
  -H "apikey: sb_publishable_-NZo96CyCR32RBLum8mEag_Z9yJ0SKX" -H "Authorization: Bearer sb_publishable_-NZo96CyCR32RBLum8mEag_Z9yJ0SKX"
```
Verificado nesta sessão: 31 cards carregam, 15 chips, contagem certa, não trava em "Carregando". Combos corretos, inclusive **Muse + Advogado + Financeiro → 1 (Comece certo)**.

## CUTOVER (só após o Iago aprovar o preview) — "ir ao ar"

1. Virar os status numa transação (publica os novos e esconde os antigos):
```sql
begin;
update public.recursos set status='ativo'   where status='rascunho';
update public.recursos set status='inativo' where status='ativo' and ferramentas is null;  -- os 60 antigos não têm as colunas novas
commit;
```
   ⚠️ Cuidado com a ordem: o 1º update promove os 31 (que ganham `ativo`), por isso o 2º filtra `ferramentas is null` pra pegar SÓ os 60 antigos (os novos têm `ferramentas` preenchido, mesmo que `{}` — atenção: os universais têm `'{}'` que NÃO é null, então o filtro `is null` não os pega; conferir). **Alternativa mais segura:** antes do cutover, pegar os IDs dos 60 antigos (`select id from recursos where status='ativo'`) e usar `where id in (...)`. Recomendado: capturar os 60 IDs ANTES de promover os rascunhos.
2. Editar `recursos/index.html`: `var STATUS = 'rascunho'` → `'ativo'`. Commitar.
3. `git checkout main && git merge --no-ff feat/recursos-biblioteca-unificada && git push` (Cloudflare publica).
3. Conferir `iagobald.com.br/recursos` ao vivo (sem `?preview`): deve mostrar os 31; os 6 guias antigos abrem; 5 inativos fora.
4. Janela curta no cutover: entre o deploy e o flip de status pode haver segundos em que a página nova lê dados antigos. Fazer o flip de status logo após confirmar o deploy.

## Rollback

- Banco: `update recursos set status='rascunho' where <os 31>; update recursos set status='ativo' where <os 60 antigos>;` (guardar os IDs).
- HTML: reverter o merge na `main`.

## Decisões registradas (não re-litigar sem motivo)

- Verbo "vende" mantido em 1 título ("Foto de produto que vende"). O substantivo "vendas" (a categoria) não aparece em lugar nenhum. Slugs sem "vend".
- Muse + Advogado + Financeiro retorna o guia universal 21 (Fundamentos). É o correto (melhor que vazio).
- 25 guias fundidos (faixa 20-30). Nenhum dos 60 prompts foi descartado.
- Card mostra: tool chips, título, descrição, profissões, "N prompts dentro / Abrir". (Iago aprovou manter descrição.)

## ⚠️ Constraint permanente (ManyChat)

As 6 URLs que já existem NÃO mudam de slug, nunca: `10-tarefas-muse`, `primeira-semana-muse`, `muse-para-criadores`, `site-linktree-do-zero`, `sistema-no-claude`, `sistema-no-lovable`, e `/diagnostico/`. O ManyChat aponta botões pra `/recursos/10-tarefas-muse/` e `/diagnostico/`. Se precisar mudar alguma, PARAR e avisar o Iago.

## Próximo passo

Iago confere o preview → dá o "vai ao ar" → rodar o cutover acima.
