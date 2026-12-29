-- Açaí Beat: taxa de entrega R$ 5,00; entrega grátis a partir de R$ 45,00 (3 garrafinhas de R$ 15,00).
update public.abt_store set cfg = cfg || '{"fee":5,"promos":[{"t":"frete","min":45,"on":true}]}'::jsonb, updated_at = now() where id;
