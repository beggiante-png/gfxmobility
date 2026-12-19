-- DESATIVADO: os complementos foram removidos (veja banco_remove_complementos.sql). Rodar este arquivo faz eles voltarem.
-- Açaí do Tubarão: complementos opcionais (pagos) em todas as garrafas de 300 ml.
-- Pode rodar mais de uma vez: troca o grupo "cmp" se já existir e não mexe nos outros grupos.
update public.tub_store s
   set cfg = jsonb_set(s.cfg, '{opts}', coalesce(s.cfg->'opts', '{}'::jsonb) || coalesce((
         select jsonb_object_agg(p->>'id',
                  coalesce((select jsonb_agg(g) from jsonb_array_elements(coalesce(s.cfg->'opts'->(p->>'id'), '[]'::jsonb)) g where g->>'id' <> 'cmp'), '[]'::jsonb)
                  || jsonb_build_array(jsonb_build_object('id', 'cmp', 'name', 'Complementos (opcional)', 'min', 0, 'max', 6, 'choices', jsonb_build_array(
                       jsonb_build_object('id', 'cmp1', 'name', 'Morango', 'price', 5),
                       jsonb_build_object('id', 'cmp2', 'name', 'Leite Ninho', 'price', 3),
                       jsonb_build_object('id', 'cmp3', 'name', 'Nutella', 'price', 5),
                       jsonb_build_object('id', 'cmp4', 'name', 'Leite condensado', 'price', 3),
                       jsonb_build_object('id', 'cmp5', 'name', 'Mousse de maracujá', 'price', 5),
                       jsonb_build_object('id', 'cmp6', 'name', 'Mousse de cupuaçu', 'price', 5)))))
           from jsonb_array_elements(s.products) p
          where p->>'category' = 'Garrafas 300 ml'), '{}'::jsonb)),
       updated_at = now()
 where s.id and s.products is not null;
