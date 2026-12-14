-- Horário diferente por dia da semana (0=domingo ... 6=sábado). Sem linha = usa o horário padrão.
create table if not exists public.glc_horarios_dia(
  dow int primary key check (dow between 0 and 6),
  abre time not null, fecha time not null, almoco_ini time, almoco_fim time);
alter table public.glc_horarios_dia enable row level security;
drop policy if exists glc_hd_dono on public.glc_horarios_dia;
create policy glc_hd_dono on public.glc_horarios_dia for all to authenticated
  using (public.glc_papel() = 'dono') with check (public.glc_papel() = 'dono');
create or replace function public.glc_horarios_dia() returns jsonb language sql stable security definer set search_path to 'public' as $$
  select coalesce(jsonb_object_agg(dow::text, jsonb_build_object('abre',abre,'fecha',fecha,'almoco_ini',almoco_ini,'almoco_fim',almoco_fim)),'{}'::jsonb) from public.glc_horarios_dia $$;
grant execute on function public.glc_horarios_dia() to anon, authenticated;
