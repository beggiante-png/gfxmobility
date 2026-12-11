-- Tira "Açaí com mousse de maracujá" de todas as escolhas do combo (pedido de 2 açaí). Vale na hora, no site.
update public.tub_store
   set cfg = jsonb_set(cfg, '{opts}', coalesce((
         select jsonb_object_agg(t.k, (
                  select coalesce(jsonb_agg(jsonb_set(g, '{choices}', coalesce((
                           select jsonb_agg(c) from jsonb_array_elements(g->'choices') c
                            where lower(c->>'name') <> 'açaí com mousse de maracujá'), '[]'::jsonb))), '[]'::jsonb)
                    from jsonb_array_elements(t.v) g))
           from jsonb_each(cfg->'opts') as t(k, v)), '{}'::jsonb)),
       updated_at = now()
 where id and cfg ? 'opts';
