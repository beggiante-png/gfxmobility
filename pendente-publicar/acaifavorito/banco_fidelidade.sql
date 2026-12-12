-- Liga o programa de fidelidade do Açaí Gourmet Favorito: a cada 10 pedidos, 1 garrafa de 300 ml grátis.
update public.fav_store
   set cfg = cfg || '{"fid":{"n":10,"on":true,"min":0,"premio":"1 garrafa de 300 ml grátis"}}'::jsonb,
       updated_at = now()
 where id;
