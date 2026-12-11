-- La Pizza's: todo pedido novo já entra "em preparo" (sem precisar aceitar). A loja só conclui.
alter table public.lps_inbox add column if not exists acc_at timestamptz;
create or replace function public.lps_inbox_acc() returns trigger language plpgsql security definer set search_path to 'public' as $$
begin
  if new.kind='pedido' and new.status='andamento' and old.status is distinct from 'andamento' then new.acc_at := now(); end if;
  return new;
end $$;
drop trigger if exists lps_inbox_acc on public.lps_inbox;
create trigger lps_inbox_acc before update on public.lps_inbox for each row execute function public.lps_inbox_acc();
create or replace function public.lps_auto_aceitar() returns trigger language plpgsql security definer set search_path to 'public' as $$
begin
  if new.kind='pedido' then
    update public.lps_inbox set status='andamento' where id=new.id and status='novo';
  end if;
  return null;
end $$;
drop trigger if exists lps_auto_aceitar on public.lps_inbox;
create trigger lps_auto_aceitar after insert on public.lps_inbox for each row execute function public.lps_auto_aceitar();
