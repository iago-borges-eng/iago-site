-- Benchmark honesto do diagnóstico público (v3/v4).
-- Rodar no SQL Editor do Supabase iago-bald (projeto rgunvvbtqeugzzxfnvhi).
-- Já aplicado via migration `diagnostico_benchmark_rpc` em 2026-12-06.
--
-- Retorna SÓ agregados (médias, quartil superior, n) — nunca linha de lead.
-- SECURITY DEFINER pra ler a tabela por cima da RLS (anon não tem SELECT em
-- leads_formulario), mas a saída é 100% numérica, sem PII. Grant só pra anon/authenticated.
-- Fonte das notas: respostas->'categorias' (0-5 por categoria) e pontuacao (nota geral 0-5).

create or replace function public.diagnostico_benchmark()
returns jsonb
language sql
security definer
set search_path = public
stable
as $$
  with base as (
    select id, pontuacao, respostas->'categorias' as cats
    from leads_formulario
    where tipo = 'diagnostico'
      and respostas ? 'categorias'
      and jsonb_typeof(respostas->'categorias') = 'object'
  ),
  n as (select count(*)::int as total from base),
  per as (
    select kv.key as categoria,
           round(avg(kv.value::numeric), 2)                                                   as media,
           round(percentile_cont(0.75) within group (order by kv.value::numeric)::numeric, 2) as lideres
    from base, lateral jsonb_each_text(base.cats) as kv
    where kv.value ~ '^[0-9]+(\.[0-9]+)?$'
    group by kv.key
  ),
  geral as (
    select round(avg(pontuacao::numeric), 2)                                                   as media,
           round(percentile_cont(0.75) within group (order by pontuacao::numeric)::numeric, 2) as lideres
    from base
    where pontuacao is not null
  )
  select jsonb_build_object(
    'n', (select total from n),
    'geral', (select jsonb_build_object('media', media, 'lideres', lideres) from geral),
    'categorias', coalesce(
      (select jsonb_object_agg(categoria, jsonb_build_object('media', media, 'lideres', lideres)) from per),
      '{}'::jsonb
    )
  );
$$;

revoke all on function public.diagnostico_benchmark() from public;
grant execute on function public.diagnostico_benchmark() to anon, authenticated;
