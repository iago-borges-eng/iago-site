-- Cliques do /links (e de outras páginas do site), sem cookie e sem dado pessoal.
-- Grava só: página, botão, destino e as etiquetas UTM. Nada de IP, e-mail, user-agent.
-- Quem escreve: a Pages Function /api/clique (chave publicável). Ninguém lê com a chave pública.

create table if not exists public.site_cliques (
  id           bigint generated always as identity primary key,
  criado_em    timestamptz not null default now(),
  pagina       text not null check (char_length(pagina) <= 60),
  botao        text not null check (char_length(botao) <= 40),
  destino      text check (char_length(destino) <= 120),
  utm_source   text check (char_length(utm_source) <= 80),
  utm_medium   text check (char_length(utm_medium) <= 80),
  utm_campaign text check (char_length(utm_campaign) <= 80),
  utm_content  text check (char_length(utm_content) <= 80)
);

alter table public.site_cliques enable row level security;

-- Público só insere (igual a leads_formulario). Sem policy de SELECT para anon.
drop policy if exists site_cliques_insert_anon on public.site_cliques;
create policy site_cliques_insert_anon on public.site_cliques
  for insert to anon with check (true);

grant insert on public.site_cliques to anon;
revoke select, update, delete on public.site_cliques from anon;

create index if not exists site_cliques_criado_em_idx on public.site_cliques (criado_em desc);

comment on table public.site_cliques is 'Cliques em botões do site (ex.: /links). Sem dado pessoal. Escrito pela Pages Function /api/clique do iago-site.';

-- ── Como consultar (SQL Editor do Supabase do cockpit) ──────────────────────
-- Cliques por botão nos últimos 30 dias:
--   select botao, count(*) as cliques
--   from site_cliques
--   where pagina = '/links' and criado_em > now() - interval '30 days'
--   group by botao order by cliques desc;
--
-- Por origem (bio do Instagram × WhatsApp × outros) e botão:
--   select coalesce(utm_source,'(sem)') as origem, coalesce(utm_medium,'(sem)') as meio, botao, count(*)
--   from site_cliques where pagina = '/links'
--   group by 1,2,3 order by 4 desc;
--
-- Clique no Raio-x × lead que terminou o Raio-x (UTM gravada no lead):
--   select respostas->'utm'->>'content' as botao, count(*) as leads
--   from leads_formulario
--   where respostas->>'origem' = 'diagnostico' and respostas ? 'utm'
--   group by 1;
