-- Horário de cada barbeiro por dia da semana (0=domingo ... 6=sábado).
-- Sem linha = segue o horário da barbearia. abre/fecha vazios = usa o da barbearia naquele dia. folga = não trabalha nesse dia.
create table if not exists public.glc_barb_horarios(
  barbeiro_id bigint not null, dow int not null check (dow between 0 and 6),
  folga boolean not null default false, abre time, fecha time,
  primary key (barbeiro_id, dow));
alter table public.glc_barb_horarios enable row level security;
drop policy if exists glc_bh_dono on public.glc_barb_horarios;
create policy glc_bh_dono on public.glc_barb_horarios for all to authenticated
  using (public.glc_papel() = 'dono') with check (public.glc_papel() = 'dono');
create or replace function public.glc_horarios_barb() returns jsonb language sql stable security definer set search_path to 'public' as $$
  select coalesce(jsonb_object_agg(barbeiro_id::text||'_'||dow::text, jsonb_build_object('folga',folga,'abre',abre,'fecha',fecha)),'{}'::jsonb) from public.glc_barb_horarios $$;
grant execute on function public.glc_horarios_barb() to anon, authenticated;
