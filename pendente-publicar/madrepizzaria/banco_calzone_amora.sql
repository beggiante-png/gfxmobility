-- Madre Pizzaria: novo sabor Calzone Amora (mesmo preço dos outros calzones) e opção "Amora" na promoção de calzones.
-- Pode rodar mais de uma vez: não duplica.
update public.mdr_store set
  products = case when exists (select 1 from jsonb_array_elements(products) p where p->>'id' = '3b8be778-52d1-5c3b-95f9-6195e230a4d8') then products else
    products || jsonb_build_array(jsonb_build_object('id','3b8be778-52d1-5c3b-95f9-6195e230a4d8','name','Calzone Amora','description','Queijo cremoso com amoras e amêndoas laminadas.','price',22.9,'category','Calzones','image','fotos/p_cz_amora.jpg','available',true)) end,
  cfg = jsonb_set(cfg,'{opts,5d0c7a2e-9b41-5c6e-8f13-2a7e4b9d1c60}',
    (select jsonb_agg(case
        when g->>'id'='cz1' and not (g->'choices') @> '[{"name":"Amora"}]' then jsonb_set(g,'{choices}',(g->'choices') || '[{"id":"cz17","name":"Amora","price":0}]'::jsonb)
        when g->>'id'='cz2' and not (g->'choices') @> '[{"name":"Amora"}]' then jsonb_set(g,'{choices}',(g->'choices') || '[{"id":"cz27","name":"Amora","price":0}]'::jsonb)
        else g end order by ord)
     from jsonb_array_elements(cfg->'opts'->'5d0c7a2e-9b41-5c6e-8f13-2a7e4b9d1c60') with ordinality as t(g,ord))),
  updated_at = now()
where id = true;
