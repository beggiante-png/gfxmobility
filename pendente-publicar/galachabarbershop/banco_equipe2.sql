-- Galacha: corrige o erro "Erro ao carregar agenda" para o ATENDENTE.
-- Dá ao atendente (quem está na tabela glc_equipe) acesso à agenda; o resto continua só dos donos.
-- Rodar DEPOIS de banco_equipe.sql. Pode rodar mais de uma vez.
create or replace function public.glc_na_equipe() returns boolean language sql stable security definer set search_path to 'public' as $$
  select exists (select 1 from public.glc_equipe where user_id = auth.uid() and papel = 'atendente')
$$;
revoke all on function public.glc_na_equipe() from public, anon;
grant execute on function public.glc_na_equipe() to authenticated;

do $$ declare t text; begin
  -- só leitura (para montar a agenda e os serviços do encaixe)
  foreach t in array array['glc_config','glc_servicos','glc_barbeiros'] loop
    execute format('drop policy if exists glc_equipe_sel on public.%I', t);
    execute format('create policy glc_equipe_sel on public.%I for select to authenticated using (public.glc_na_equipe())', t);
  end loop;
  -- agenda e folgas: ver, encaixar, cancelar, excluir
  foreach t in array array['glc_agendamentos','glc_bloqueios'] loop
    execute format('drop policy if exists glc_equipe_all on public.%I', t);
    execute format('create policy glc_equipe_all on public.%I for all to authenticated using (public.glc_na_equipe()) with check (public.glc_na_equipe())', t);
  end loop;
end $$;
