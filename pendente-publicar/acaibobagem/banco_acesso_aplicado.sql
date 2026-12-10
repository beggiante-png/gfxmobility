-- Acesso do painel do Açaí & Prazer: trocar senha/e-mail SEM mexer nos outros painéis que usam a mesma conta.
create or replace function public.bob_conta_compartilhada() returns boolean language plpgsql stable security definer set search_path = public as $$
declare uid uuid := auth.uid(); outros int := 0; t text;
begin
  if uid is null or not public.is_bob_admin() then return false; end if;
  for t in select table_name from information_schema.columns
           where table_schema = 'public' and column_name = 'user_id' and table_name like '%\_admins' and table_name <> 'bob_admins' loop
    execute format('select $2 + (select count(*)::int from public.%I where user_id = $1)', t) into outros using uid, outros;
  end loop;
  return outros > 0;
end $$;
revoke all on function public.bob_conta_compartilhada() from public, anon;
grant execute on function public.bob_conta_compartilhada() to authenticated;

-- Só troca a senha se esta conta for exclusiva do painel do Açaí & Prazer. Se for compartilhada, recusa (senão trocaria a senha de todos).
create or replace function public.bob_trocar_senha(p_atual text, p_nova text) returns json language plpgsql security definer set search_path = public, extensions as $$
declare uid uuid := auth.uid(); u auth.users;
begin
  if uid is null or not public.is_bob_admin() then raise exception 'Sem permissão.'; end if;
  if char_length(coalesce(p_nova, '')) < 8 then raise exception 'A senha precisa de pelo menos 8 caracteres.'; end if;
  select * into u from auth.users where id = uid;
  if u.encrypted_password is null or u.encrypted_password <> extensions.crypt(coalesce(p_atual, ''), u.encrypted_password) then
    raise exception 'Senha atual incorreta.'; end if;
  if public.bob_conta_compartilhada() then
    raise exception 'COMPARTILHADA: este painel usa o mesmo login de outros painéis. Para ter uma senha só dele, troque o e-mail e defina a nova senha na mesma tela.'; end if;
  update auth.users set encrypted_password = extensions.crypt(p_nova, extensions.gen_salt('bf')), updated_at = now() where id = uid;
  return json_build_object('ok', true);
end $$;
revoke all on function public.bob_trocar_senha(text, text) from public, anon;
grant execute on function public.bob_trocar_senha(text, text) to authenticated;

-- Troca o e-mail (e, se quiser, a senha) só deste painel. Se a conta é compartilhada, cria uma conta nova só para ele.
drop function if exists public.bob_trocar_email(text, text);
create or replace function public.bob_trocar_email(p_email text, p_senha text, p_nova text default null) returns json language plpgsql security definer set search_path = public, extensions as $$
declare uid uuid := auth.uid(); novo text := lower(btrim(coalesce(p_email, ''))); u auth.users; nid uuid; outros int := 0; t text; nova_hash text; tem_nova boolean := coalesce(p_nova, '') <> '';
begin
  if uid is null or not public.is_bob_admin() then raise exception 'Sem permissão.'; end if;
  if novo !~ '^[^@\s]+@[^@\s]+\.[^@\s]+$' or char_length(novo) > 120 then raise exception 'E-mail inválido.'; end if;
  if tem_nova and char_length(p_nova) < 8 then raise exception 'A nova senha precisa de pelo menos 8 caracteres.'; end if;
  select * into u from auth.users where id = uid;
  if u.encrypted_password is null or u.encrypted_password <> extensions.crypt(coalesce(p_senha, ''), u.encrypted_password) then
    raise exception 'Senha atual incorreta.'; end if;
  if lower(u.email) = novo then raise exception 'Esse já é o e-mail atual.'; end if;
  if exists (select 1 from auth.users where lower(email) = novo) then raise exception 'Esse e-mail já tem uma conta. Use outro.'; end if;
  nova_hash := case when tem_nova then extensions.crypt(p_nova, extensions.gen_salt('bf')) else u.encrypted_password end;
  for t in select table_name from information_schema.columns
           where table_schema = 'public' and column_name = 'user_id' and table_name like '%\_admins' and table_name <> 'bob_admins' loop
    execute format('select $2 + (select count(*)::int from public.%I where user_id = $1)', t) into outros using uid, outros;
  end loop;
  if outros = 0 then
    update auth.users set email = novo, encrypted_password = nova_hash, email_confirmed_at = coalesce(email_confirmed_at, now()), email_change = '', email_change_token_new = '',
      email_change_token_current = '', updated_at = now() where id = uid;
    update auth.identities set identity_data = identity_data || jsonb_build_object('email', novo, 'email_verified', true), updated_at = now()
      where user_id = uid and provider = 'email';
    return json_build_object('ok', true, 'modo', 'trocado', 'email', novo);
  end if;
  nid := gen_random_uuid();
  insert into auth.users (instance_id, id, aud, role, email, encrypted_password, email_confirmed_at, raw_app_meta_data, raw_user_meta_data,
    created_at, updated_at, confirmation_token, email_change, email_change_token_new, recovery_token)
  values (u.instance_id, nid, 'authenticated', 'authenticated', novo, nova_hash, now(),
    '{"provider":"email","providers":["email"]}'::jsonb, '{}'::jsonb, now(), now(), '', '', '', '');
  insert into auth.identities (provider_id, user_id, identity_data, provider, last_sign_in_at, created_at, updated_at)
  values (nid::text, nid, jsonb_build_object('sub', nid::text, 'email', novo, 'email_verified', true), 'email', now(), now(), now());
  insert into public.bob_admins (user_id) values (nid) on conflict do nothing;
  delete from public.bob_admins where user_id = uid;
  return json_build_object('ok', true, 'modo', 'nova_conta', 'email', novo);
end $$;
revoke all on function public.bob_trocar_email(text, text, text) from public, anon;
grant execute on function public.bob_trocar_email(text, text, text) to authenticated;
