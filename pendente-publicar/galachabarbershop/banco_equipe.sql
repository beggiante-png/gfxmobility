-- Galacha: equipe com 2 níveis. DONO (pai e filho) vê tudo; ATENDENTE só usa a agenda.
-- Quem já tem login hoje continua sendo DONO (sem linha na tabela = dono).
create table if not exists public.glc_equipe (
  user_id uuid primary key references auth.users(id) on delete cascade,
  papel text not null default 'atendente' check (papel in ('dono','atendente')),
  nome text,
  criado_em timestamptz not null default now()
);
alter table public.glc_equipe enable row level security;
revoke all on public.glc_equipe from anon, authenticated;

create or replace function public.glc_papel() returns text language sql stable security definer set search_path to 'public' as $$
  select coalesce((select papel from public.glc_equipe where user_id = auth.uid()), 'dono')
$$;
revoke all on function public.glc_papel() from public, anon;
grant execute on function public.glc_papel() to authenticated;

create or replace function public.glc_meu_papel() returns text language sql stable security definer set search_path to 'public' as $$
  select public.glc_papel()
$$;
revoke all on function public.glc_meu_papel() from public, anon;
grant execute on function public.glc_meu_papel() to authenticated;

-- Atendente não consegue alterar preços, horários, barbeiros nem comissões (vale mesmo fora do painel).
do $$ declare t text; begin
  foreach t in array array['glc_config','glc_servicos','glc_barbeiros'] loop
    execute format('drop policy if exists glc_dono_ins on public.%I', t);
    execute format('drop policy if exists glc_dono_upd on public.%I', t);
    execute format('drop policy if exists glc_dono_del on public.%I', t);
    execute format('create policy glc_dono_ins on public.%I as restrictive for insert to authenticated with check (public.glc_papel() = ''dono'')', t);
    execute format('create policy glc_dono_upd on public.%I as restrictive for update to authenticated using (public.glc_papel() = ''dono'') with check (public.glc_papel() = ''dono'')', t);
    execute format('create policy glc_dono_del on public.%I as restrictive for delete to authenticated using (public.glc_papel() = ''dono'')', t);
  end loop;
end $$;

create or replace function public.glc_equipe_listar() returns json language plpgsql stable security definer set search_path to 'public' as $$
begin
  if public.glc_papel() <> 'dono' then raise exception 'sem permissão'; end if;
  return coalesce((select json_agg(json_build_object('id', e.user_id, 'email', u.email, 'nome', e.nome) order by e.criado_em)
    from public.glc_equipe e join auth.users u on u.id = e.user_id where e.papel = 'atendente'), '[]'::json);
end $$;

create or replace function public.glc_equipe_add(p_email text, p_senha text, p_nome text) returns json language plpgsql security definer set search_path to 'public' as $$
declare em text := lower(trim(p_email)); nid uuid; base auth.users%rowtype;
begin
  if public.glc_papel() <> 'dono' then raise exception 'sem permissão'; end if;
  if em !~ '^[^@\s]+@[^@\s]+\.[^@\s]+$' then return json_build_object('ok', false, 'erro', 'E-mail inválido'); end if;
  if length(coalesce(p_senha, '')) < 8 then return json_build_object('ok', false, 'erro', 'Senha com no mínimo 8 caracteres'); end if;
  if exists (select 1 from auth.users where lower(email) = em) then return json_build_object('ok', false, 'erro', 'Esse e-mail já tem conta'); end if;
  select * into base from auth.users where id = auth.uid();
  nid := gen_random_uuid();
  insert into auth.users (instance_id, id, aud, role, email, encrypted_password, email_confirmed_at, raw_app_meta_data, raw_user_meta_data,
    created_at, updated_at, confirmation_token, email_change, email_change_token_new, recovery_token)
  values (base.instance_id, nid, 'authenticated', 'authenticated', em, extensions.crypt(p_senha, extensions.gen_salt('bf')), now(),
    '{"provider":"email","providers":["email"]}'::jsonb, '{}'::jsonb, now(), now(), '', '', '', '');
  insert into auth.identities (provider_id, user_id, identity_data, provider, last_sign_in_at, created_at, updated_at)
  values (nid::text, nid, jsonb_build_object('sub', nid::text, 'email', em, 'email_verified', true), 'email', now(), now(), now());
  insert into public.glc_equipe (user_id, papel, nome) values (nid, 'atendente', nullif(trim(p_nome), ''));
  return json_build_object('ok', true);
end $$;

create or replace function public.glc_equipe_remover(p_id uuid) returns json language plpgsql security definer set search_path to 'public' as $$
begin
  if public.glc_papel() <> 'dono' then raise exception 'sem permissão'; end if;
  if not exists (select 1 from public.glc_equipe where user_id = p_id and papel = 'atendente') then
    return json_build_object('ok', false, 'erro', 'Não é atendente');
  end if;
  delete from auth.users where id = p_id;
  return json_build_object('ok', true);
end $$;

do $$ declare f text; begin
  foreach f in array array['glc_equipe_listar()', 'glc_equipe_add(text,text,text)', 'glc_equipe_remover(uuid)'] loop
    execute format('revoke all on function public.%s from public, anon', f);
    execute format('grant execute on function public.%s to authenticated', f);
  end loop;
end $$;
