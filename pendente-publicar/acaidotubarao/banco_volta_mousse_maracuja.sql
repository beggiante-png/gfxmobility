-- Volta o "Açaí com mousse de maracujá" como opção nos dois açaís do combo "Pedido de 2 Açaí".
-- Não duplica se já existir. (A garrafa separada volta ligando o produto como disponível no painel.)
update public.tub_store
   set cfg = jsonb_set(cfg, '{opts}', coalesce((
         select jsonb_object_agg(t.k, (
                  select coalesce(jsonb_agg(
                           case
                             when g->>'id' in ('s1','s2')
                              and not exists (select 1 from jsonb_array_elements(g->'choices') c
                                               where lower(c->>'name') = 'açaí com mousse de maracujá')
                             then jsonb_set(g, '{choices}', (
                                    select jsonb_agg(x.c order by x.c->>'id')
                                      from (select c from jsonb_array_elements(g->'choices') c
                                            union all
                                            select jsonb_build_object('id', (g->>'id') || '5',
                                                                      'name', 'Açaí com mousse de maracujá',
                                                                      'price', 0)) x(c)))
                             else g
                           end), '[]'::jsonb)
                    from jsonb_array_elements(t.v) g))
           from jsonb_each(cfg->'opts') as t(k, v)), '{}'::jsonb)),
       updated_at = now()
 where id and cfg ? 'opts';
