-- Minutos separados: cfg.auto = {acc, accmin (0 = na hora), disp, min}
create or replace function public.zzm_auto_aceitar() returns trigger language plpgsql security definer set search_path to 'public' as $$
declare a jsonb;
begin
  select cfg->'auto' into a from public.zzm_store where id limit 1;
  if new.kind='pedido' and coalesce(a->>'acc','false')='true' and coalesce((a->>'accmin')::int,0)<=0 then
    update public.zzm_inbox set status='andamento' where id=new.id and status='novo';
  end if;
  return null;
end $$;
create or replace function public.zzm_auto_despachar() returns void language plpgsql security definer set search_path to 'public' as $$
declare a jsonb; m int; am int;
begin
  select cfg->'auto' into a from public.zzm_store where id limit 1;
  if a is null then return; end if;
  if coalesce(a->>'acc','false')='true' then
    am:=least(240,greatest(0,coalesce((a->>'accmin')::int,0)));
    if am>0 then update public.zzm_inbox set status='andamento' where kind='pedido' and status='novo' and created_at <= now() - make_interval(mins => am); end if;
  end if;
  if coalesce(a->>'disp','false')='true' then
    m:=least(240,greatest(1,coalesce((a->>'min')::int,20)));
    update public.zzm_inbox set status='saiu' where kind='pedido' and status='andamento' and data->>'mode'='Entrega' and coalesce(acc_at,created_at) <= now() - make_interval(mins => m);
  end if;
end $$;
