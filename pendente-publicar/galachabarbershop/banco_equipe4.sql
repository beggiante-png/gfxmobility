-- Galacha: nome da pessoa logada (para a saudação "Olá, <nome>"). Pode rodar mais de uma vez.
create or replace function public.glc_meu_nome() returns text language sql stable security definer set search_path to 'public' as $$
  select nome from public.glc_equipe where user_id = auth.uid()
$$;
revoke all on function public.glc_meu_nome() from public, anon;
grant execute on function public.glc_meu_nome() to authenticated;
