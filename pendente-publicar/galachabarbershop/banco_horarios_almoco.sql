-- Galacha: horário de almoço por barbeiro e dia da semana. Rodar DEPOIS de banco_horarios_barbeiro.sql. Pode rodar mais de uma vez.
alter table public.glc_barb_horarios add column if not exists almoco_ini time;
alter table public.glc_barb_horarios add column if not exists almoco_fim time;
create or replace function public.glc_horarios_barb() returns jsonb language sql stable security definer set search_path to 'public' as $$
  select coalesce(jsonb_object_agg(barbeiro_id::text||'_'||dow::text, jsonb_build_object('folga',folga,'abre',abre,'fecha',fecha,'almoco_ini',almoco_ini,'almoco_fim',almoco_fim)),'{}'::jsonb) from public.glc_barb_horarios $$;
grant execute on function public.glc_horarios_barb() to anon, authenticated;
