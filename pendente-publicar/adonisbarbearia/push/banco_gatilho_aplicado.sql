
create or replace function public.adn_push_enviar(p_titulo text, p_corpo text, p_tag text) returns bigint language plpgsql security definer set search_path = public, extensions as $$
begin
  return net.http_post(
    url := 'https://hkqicvssabntmaoifyau.supabase.co/functions/v1/adn-push',
    headers := jsonb_build_object('Content-Type', 'application/json', 'x-push-secret', '<SEGREDO>'),
    body := jsonb_build_object('title', p_titulo, 'body', p_corpo, 'url', '/painel.html', 'tag', p_tag),
    timeout_milliseconds := 8000);
end $$;
revoke all on function public.adn_push_enviar(text, text, text) from public, anon, authenticated;

-- Novo agendamento feito pelo site -> avisa o celular. Nunca atrapalha o agendamento: qualquer erro é ignorado.
create or replace function public.adn_push_notifica() returns trigger language plpgsql security definer set search_path = public, extensions as $$
declare serv text; barb text; wd text[] := array['dom','seg','ter','qua','qui','sex','sáb'];
begin
  if new.origem is distinct from 'site' or new.status is distinct from 'marcado' then return new; end if;
  select string_agg(x->>'nome', ' + ') into serv from jsonb_array_elements(coalesce(new.servicos, '[]'::jsonb)) x;
  perform public.adn_push_enviar('Novo agendamento',
    new.nome || ' · ' || wd[extract(dow from new.dia)::int + 1] || ' ' || to_char(new.dia, 'DD/MM') || ' às ' || to_char(new.hora, 'HH24:MI') || coalesce(' · ' || serv, ''),
    'ag-' || new.id::text);
  return new;
exception when others then return new;
end $$;
revoke all on function public.adn_push_notifica() from public, anon, authenticated;
drop trigger if exists adn_push_novo on public.adn_agendamentos;
create trigger adn_push_novo after insert on public.adn_agendamentos for each row execute function public.adn_push_notifica();

-- Botão "Enviar notificação de teste" do painel (só o dono)
create or replace function public.adn_push_teste() returns json language plpgsql security definer set search_path = public, extensions as $$
declare n int;
begin
  if auth.uid() is null or not public.is_adn_admin() then raise exception 'Sem permissão.'; end if;
  select count(*) into n from public.adn_push;
  if n = 0 then raise exception 'Nenhum aparelho com notificações ligadas. Toque em "Ativar notificações" primeiro.'; end if;
  perform public.adn_push_enviar('Notificação de teste', 'Funcionou! Você vai receber um aviso assim a cada novo agendamento.', 'teste');
  return json_build_object('ok', true, 'aparelhos', n);
end $$;
revoke all on function public.adn_push_teste() from public, anon;
grant execute on function public.adn_push_teste() to authenticated;
