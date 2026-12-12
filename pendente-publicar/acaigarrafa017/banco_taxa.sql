-- Taxa de entrega fixa de R$ 5,00 (Açaí de Garrafa 017)
update public.agf_store
   set cfg = cfg || '{"fee":5}'::jsonb,
       updated_at = now()
 where id;
