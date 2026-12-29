-- Madre Pizzaria: Promoção Calzone R$ 15,90 (Calabresa com mozarela ou Frango, bacon e cheddar). Pode rodar mais de uma vez: não duplica.
update public.mdr_store set
  products = case when exists (select 1 from jsonb_array_elements(products) p where p->>'id' = '7c1f3a52-4e8d-5b60-9a27-d3e5f1b08c94') then products else
    jsonb_build_array(jsonb_build_object('id','7c1f3a52-4e8d-5b60-9a27-d3e5f1b08c94','name','Promoção Calzone','description','Calzone por apenas R$ 15,90! Escolha: Calabresa com mozarela ou Frango, bacon e cheddar.','price',15.9,'category','Promoções','image','fotos/p_promo_cz159-v1.jpg','available',true)) || products end,
  cfg = jsonb_set(cfg,'{opts,7c1f3a52-4e8d-5b60-9a27-d3e5f1b08c94}','[{"id":"pc1","max":1,"min":1,"name":"Sabor","choices":[{"id":"pc10","name":"Calabresa com mozarela","price":0},{"id":"pc11","name":"Frango, bacon e cheddar","price":0}]}]'::jsonb),
  updated_at = now()
where id = true;
