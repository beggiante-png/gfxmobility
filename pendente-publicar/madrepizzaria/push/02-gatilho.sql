
create or replace function public.mdr_push_enviar(p_titulo text, p_corpo text, p_tag text) returns bigint language plpgsql security definer set search_path = public, extensions as $$
begin
  return net.http_post(
    url := 'https://hkqicvssabntmaoifyau.supabase.co/functions/v1/mdr-push',
    headers := jsonb_build_object('Content-Type', 'application/json', 'x-push-secret', '<SEGREDO>'),
    body := jsonb_build_object('title', p_titulo, 'body', p_corpo, 'url', '/painel.html', 'tag', p_tag),
    timeout_milliseconds := 8000);
end $$;
revoke all on function public.mdr_push_enviar(text, text, text) from public, anon, authenticated;

-- Novo pedido feito pelo site -> avisa o celular. Nunca atrapalha o pedido: qualquer erro é ignorado.
create or replace function public.mdr_push_notifica() returns trigger language plpgsql security definer set search_path = public, extensions as $$
declare d jsonb := new.data; it jsonb; n int; txt text;
begin
  if new.kind is distinct from 'pedido' then return new; end if;
  if coalesce(d->>'origem','') in ('balcao','fiado','painel') then return new; end if;
  n := case when jsonb_typeof(d->'items') = 'array' then jsonb_array_length(d->'items') else 0 end;
  it := case when n > 0 then d->'items'->0 else null end;
  txt := coalesce(nullif(d->>'name',''), 'Cliente')
    || ' · ' || coalesce(d->>'mode', 'Pedido')
    || ' · R$ ' || replace(to_char(coalesce((d->>'total')::numeric, 0), 'FM999990.00'), '.', ',')
    || case when it is not null then ' · ' || coalesce(it->>'qty','1') || 'x ' || coalesce(it->>'name','') || case when n > 1 then ' +' || (n - 1) || (case when n - 1 = 1 then ' item' else ' itens' end) else '' end else '' end;
  perform public.mdr_push_enviar('Novo pedido #' || new.num::text, txt, 'pedido-' || new.id::text);
  return new;
exception when others then return new;
end $$;
revoke all on function public.mdr_push_notifica() from public, anon, authenticated;
drop trigger if exists mdr_push_novo on public.mdr_inbox;
create trigger mdr_push_novo after insert on public.mdr_inbox for each row execute function public.mdr_push_notifica();

create or replace function public.mdr_push_teste() returns json language plpgsql security definer set search_path = public, extensions as $$
declare n int;
begin
  if auth.uid() is null or not public.is_mdr_admin() then raise exception 'Sem permissão.'; end if;
  select count(*) into n from public.mdr_push;
  if n = 0 then raise exception 'Nenhum aparelho com notificações ligadas. Toque em "Ativar notificações" primeiro.'; end if;
  perform public.mdr_push_enviar('Notificação de teste', 'Funcionou! Você vai receber um aviso assim a cada novo pedido.', 'teste');
  return json_build_object('ok', true, 'aparelhos', n);
end $$;
revoke all on function public.mdr_push_teste() from public, anon;
grant execute on function public.mdr_push_teste() to authenticated;
