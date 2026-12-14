-- Galacha: cada atendente fica ligado a UM barbeiro e só enxerga a agenda dele.
-- Rodar DEPOIS de banco_equipe.sql e banco_equipe2.sql. Pode rodar mais de uma vez.
alter table public.glc_equipe add column if not exists barbeiro_id bigint;

create or replace function public.glc_meu_barb() returns bigint language sql stable security definer set search_path to 'public' as $$
  select barbeiro_id from public.glc_equipe where user_id = auth.uid() and papel = 'atendente'
$$;
revoke all on function public.glc_meu_barb() from public, anon;
grant execute on function public.glc_meu_barb() to authenticated;

create or replace function public.glc_meu_barbeiro() returns bigint language sql stable security definer set search_path to 'public' as $$
  select public.glc_meu_barb()
$$;
revoke all on function public.glc_meu_barbeiro() from public, anon;
grant execute on function public.glc_meu_barbeiro() to authenticated;

create or replace function public.glc_equipe_listar() returns json language plpgsql stable security definer set search_path to 'public' as $$
begin
  if public.glc_papel() <> 'dono' then raise exception 'sem permissão'; end if;
  return coalesce((select json_agg(json_build_object('id', e.user_id, 'email', u.email, 'nome', e.nome, 'barbeiro_id', e.barbeiro_id) order by e.criado_em)
    from public.glc_equipe e join auth.users u on u.id = e.user_id where e.papel = 'atendente'), '[]'::json);
end $$;

drop function if exists public.glc_equipe_add(text, text, text);
create or replace function public.glc_equipe_add(p_email text, p_senha text, p_nome text, p_barbeiro bigint) returns json language plpgsql security definer set search_path to 'public' as $$
declare em text := lower(trim(p_email)); nid uuid; base auth.users%rowtype;
begin
  if public.glc_papel() <> 'dono' then raise exception 'sem permissão'; end if;
  if em !~ '^[^@\s]+@[^@\s]+\.[^@\s]+$' then return json_build_object('ok', false, 'erro', 'E-mail inválido'); end if;
  if length(coalesce(p_senha, '')) < 8 then return json_build_object('ok', false, 'erro', 'Senha com no mínimo 8 caracteres'); end if;
  if p_barbeiro is null or not exists (select 1 from public.glc_barbeiros where id = p_barbeiro) then return json_build_object('ok', false, 'erro', 'Escolha o barbeiro'); end if;
  if exists (select 1 from auth.users where lower(email) = em) then return json_build_object('ok', false, 'erro', 'Esse e-mail já tem conta'); end if;
  select * into base from auth.users where id = auth.uid();
  nid := gen_random_uuid();
  insert into auth.users (instance_id, id, aud, role, email, encrypted_password, email_confirmed_at, raw_app_meta_data, raw_user_meta_data,
    created_at, updated_at, confirmation_token, email_change, email_change_token_new, recovery_token)
  values (base.instance_id, nid, 'authenticated', 'authenticated', em, extensions.crypt(p_senha, extensions.gen_salt('bf')), now(),
    '{"provider":"email","providers":["email"]}'::jsonb, '{}'::jsonb, now(), now(), '', '', '', '');
  insert into auth.identities (provider_id, user_id, identity_data, provider, last_sign_in_at, created_at, updated_at)
  values (nid::text, nid, jsonb_build_object('sub', nid::text, 'email', em, 'email_verified', true), 'email', now(), now(), now());
  insert into public.glc_equipe (user_id, papel, nome, barbeiro_id) values (nid, 'atendente', nullif(trim(p_nome), ''), p_barbeiro);
  return json_build_object('ok', true);
end $$;
revoke all on function public.glc_equipe_add(text, text, text, bigint) from public, anon;
grant execute on function public.glc_equipe_add(text, text, text, bigint) to authenticated;

-- Agenda: o atendente só vê e mexe nos clientes do barbeiro dele (sem barbeiro ligado = não vê nada até o dono escolher).
drop policy if exists glc_equipe_all on public.glc_agendamentos;
drop policy if exists glc_equipe_all on public.glc_bloqueios;
drop policy if exists glc_equipe_ag on public.glc_agendamentos;
drop policy if exists glc_equipe_bl_sel on public.glc_bloqueios;
drop policy if exists glc_equipe_bl_mod on public.glc_bloqueios;
create policy glc_equipe_ag on public.glc_agendamentos for all to authenticated
  using (public.glc_na_equipe() and barbeiro_id = public.glc_meu_barb())
  with check (public.glc_na_equipe() and barbeiro_id = public.glc_meu_barb());
create policy glc_equipe_bl_sel on public.glc_bloqueios for select to authenticated
  using (public.glc_na_equipe() and (barbeiro_id is null or barbeiro_id = public.glc_meu_barb()));
create policy glc_equipe_bl_mod on public.glc_bloqueios for all to authenticated
  using (public.glc_na_equipe() and barbeiro_id = public.glc_meu_barb())
  with check (public.glc_na_equipe() and barbeiro_id = public.glc_meu_barb());

-- Dono escolhe/troca o barbeiro de um atendente já criado.
create or replace function public.glc_equipe_set_barbeiro(p_id uuid, p_barbeiro bigint) returns json language plpgsql security definer set search_path to 'public' as $$
begin
  if public.glc_papel() <> 'dono' then raise exception 'sem permissão'; end if;
  if not exists (select 1 from public.glc_barbeiros where id = p_barbeiro) then return json_build_object('ok', false, 'erro', 'Barbeiro inválido'); end if;
  update public.glc_equipe set barbeiro_id = p_barbeiro where user_id = p_id and papel = 'atendente';
  return json_build_object('ok', true);
end $$;
revoke all on function public.glc_equipe_set_barbeiro(uuid, bigint) from public, anon;
grant execute on function public.glc_equipe_set_barbeiro(uuid, bigint) to authenticated;
