-- Aceitar e despachar pedidos sozinho (configurado em cfg.auto = {acc, disp, min}).
alter table public.tub_inbox add column if not exists acc_at timestamptz;
create or replace function public.tub_inbox_acc() returns trigger language plpgsql security definer set search_path to 'public' as $$
begin
  if new.kind='pedido' and new.status='andamento' and old.status is distinct from 'andamento' then new.acc_at := now(); end if;
  return new;
end $$;
drop trigger if exists tub_inbox_acc on public.tub_inbox;
create trigger tub_inbox_acc before update on public.tub_inbox for each row execute function public.tub_inbox_acc();
create or replace function public.tub_auto_aceitar() returns trigger language plpgsql security definer set search_path to 'public' as $$
begin
  if new.kind='pedido' and coalesce((select cfg->'auto'->>'acc' from public.tub_store where id limit 1),'false')='true' then
    update public.tub_inbox set status='andamento' where id=new.id and status='novo';
  end if;
  return null;
end $$;
drop trigger if exists tub_auto_aceitar on public.tub_inbox;
create trigger tub_auto_aceitar after insert on public.tub_inbox for each row execute function public.tub_auto_aceitar();
create or replace function public.tub_auto_despachar() returns void language plpgsql security definer set search_path to 'public' as $$
declare m int;
begin
  select least(240,greatest(1,coalesce((cfg->'auto'->>'min')::int,20))) into m from public.tub_store where id and coalesce(cfg->'auto'->>'disp','false')='true';
  if m is null then return; end if;
  update public.tub_inbox set status='saiu'
   where kind='pedido' and status='andamento' and data->>'mode'='Entrega' and coalesce(acc_at,created_at) <= now() - make_interval(mins => m);
end $$;
create extension if not exists pg_cron;
select cron.unschedule('tub_auto_despachar') where exists (select 1 from cron.job where jobname='tub_auto_despachar');
select cron.schedule('tub_auto_despachar','* * * * *','select public.tub_auto_despachar()');
