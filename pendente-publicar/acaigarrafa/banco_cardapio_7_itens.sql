-- Açaí na Garrafa: cardápio final de 7 itens (3 de R$ 20 primeiro, depois 4 de R$ 25). Tira leite em pó com leite condensado, KitKat e Morango.
-- Pode rodar mais de uma vez.
update public.gar_store s set
  products = (select jsonb_agg(p order by i)
                from (select p, array_position(array[
                  'Açaí natural · 500 ml','Açaí com leite em pó · 500 ml','Açaí com leite condensado · 500 ml',
                  'Açaí com creme de Paçoca · 500 ml','Açaí com leite em pó e Nutella · 500 ml',
                  'Açaí com creme de Ovomaltine · 500 ml','Açaí com mousse de maracujá · 500 ml'], p->>'name') as i
                        from jsonb_array_elements(s.products) p) t
               where i is not null),
  updated_at = now()
where s.id and s.products is not null;
