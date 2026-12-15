-- Galacha: o dono pode liberar que um atendente/sócio ajuste o PRÓPRIO horário por dia da semana.
-- Rodar DEPOIS de banco_equipe*.sql e banco_horarios_barbeiro.sql. Pode rodar mais de uma vez.
alter table public.glc_equipe add column if not exists pode_horario boolean not null default false;

create or replace function public.glc_meu_pode_horario() returns boolean language sql stable security definer set search_path to 'public' as $$
  select coalesce((select pode_horario from public.glc_equipe where user_id = auth.uid() and papel = 'atendente'), false)
$$;
revoke all on function public.glc_meu_pode_horario() from public, anon;
grant execute on function public.glc_meu_pode_horario() to authenticated;

drop policy if exists glc_bh_equipe on public.glc_barb_horarios;
create policy glc_bh_equipe on public.glc_barb_horarios for all to authenticated
  using (public.glc_na_equipe() and public.glc_meu_pode_horario() and barbeiro_id = public.glc_meu_barb())
  with check (public.glc_na_equipe() and public.glc_meu_pode_horario() and barbeiro_id = public.glc_meu_barb());

create or replace function public.glc_equipe_listar() returns json language plpgsql stable security definer set search_path to 'public' as $$
begin
  if public.glc_papel() <> 'dono' then raise exception 'sem permissão'; end if;
  return coalesce((select json_agg(json_build_object('id', e.user_id, 'email', u.email, 'nome', e.nome, 'barbeiro_id', e.barbeiro_id, 'pode_horario', e.pode_horario) order by e.criado_em)
    from public.glc_equipe e join auth.users u on u.id = e.user_id where e.papel = 'atendente'), '[]'::json);
end $$;

create or replace function public.glc_equipe_set_pode_horario(p_id uuid, p_pode boolean) returns json language plpgsql security definer set search_path to 'public' as $$
begin
  if public.glc_papel() <> 'dono' then raise exception 'sem permissão'; end if;
  update public.glc_equipe set pode_horario = coalesce(p_pode, false) where user_id = p_id and papel = 'atendente';
  return json_build_object('ok', true);
end $$;
revoke all on function public.glc_equipe_set_pode_horario(uuid, boolean) from public, anon;
grant execute on function public.glc_equipe_set_pode_horario(uuid, boolean) to authenticated;
