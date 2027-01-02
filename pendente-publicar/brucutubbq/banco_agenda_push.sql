-- Aviso de push também para novos pedidos de agendamento (antes só avisava pedido de delivery)
create or replace function public.brc_push_notifica() returns trigger language plpgsql security definer set search_path to 'public','extensions' as $f$
declare d jsonb := new.data; txt text; p text; dia text;
begin
  if new.kind = 'agendamento' then
    if coalesce(d->>'origem','') = 'painel' or coalesce(d->>'bloqueio','') = 'true' then return new; end if;
    dia := case when d->>'dia' ~ '^\d{4}-\d{2}-\d{2}$' then to_char((d->>'dia')::date,'DD/MM') else '' end;
    p := coalesce(nullif(d->>'pacote',''),'');
    txt := coalesce(nullif(d->>'nome',''),'Cliente') || ' · ' || p || ' · ' || dia
      || case when coalesce(d->>'hora','')<>'' then ' às ' || replace(d->>'hora',':','h') else '' end
      || case when coalesce((d->>'convidados')::int,0)>0 then ' · ' || (d->>'convidados') || ' convidados' else '' end
      || case when coalesce(d->>'cidade','')<>'' then ' · ' || (d->>'cidade') else '' end;
    perform public.brc_push_enviar('Novo agendamento', txt, 'agenda-' || new.id::text);
    return new;
  end if;
  if new.kind is distinct from 'pedido' then return new; end if;
  return new;
exception when others then return new;
end $f$;
