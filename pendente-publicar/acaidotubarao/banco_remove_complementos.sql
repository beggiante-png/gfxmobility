-- Açaí do Tubarão: remove os complementos pagos (grupo "cmp": Morango, Leite Ninho, Nutella, etc.) de todas as garrafas.
-- Os grupos de sabor dos combos (s1, s2) ficam como estão. Pode rodar mais de uma vez.
-- ATENÇÃO: não rode o banco_complementos_garrafas.sql depois deste, senão os complementos voltam.
update public.tub_store s set
  cfg = jsonb_set(s.cfg, '{opts}', coalesce((
      select jsonb_object_agg(k, g)
        from (select e.key as k,
                     (select coalesce(jsonb_agg(x), '[]'::jsonb) from jsonb_array_elements(e.value) x where x->>'id' <> 'cmp') as g
                from jsonb_each(coalesce(s.cfg->'opts', '{}'::jsonb)) e) t
       where jsonb_array_length(g) > 0), '{}'::jsonb)),
  updated_at = now()
where s.id and s.cfg ? 'opts';
