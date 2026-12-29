-- Açaí na Garrafa da Sther: entrega por estação (Estação Recife grátis, demais estações R$ 4,00).
update public.ast_store set cfg = cfg || '{"fee":4,"bairros":[{"n":"Estação Recife","fee":0},{"n":"Demais estações","fee":4}]}'::jsonb, updated_at = now() where id;
