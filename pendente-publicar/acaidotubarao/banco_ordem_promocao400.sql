-- Açaí do Tubarão: coloca "Pedido de 2 Açaí 400 ml" logo depois de "Pedido de 2 Açaí" (300 ml), no topo do cardápio.
-- Pode rodar mais de uma vez.
update public.tub_store s set
  products = (select jsonb_agg(p order by case when p->>'name' like 'Pedido de 2 Açaí 400 ml%'
        then (select o from jsonb_array_elements(s.products) with ordinality t(q, o) where q->>'name' like 'Pedido de 2 Açaí ·%' limit 1) + 0.5
        else ord end)
      from jsonb_array_elements(s.products) with ordinality t(p, ord)),
  updated_at = now()
where s.id and exists (select 1 from jsonb_array_elements(s.products) q where q->>'name' like 'Pedido de 2 Açaí ·%');
