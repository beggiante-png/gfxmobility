-- Mensagem que o cliente envia para a barbearia depois de agendar (editável pelo painel). Vazio = texto padrão do site.
alter table public.adn_config add column if not exists msg_agendamento text check (char_length(msg_agendamento) <= 600);

create or replace function public.adn_publico() returns json language sql stable security definer set search_path = public as $$
  select json_build_object(
    'servicos', coalesce((select json_agg(json_build_object('id', id, 'nome', nome, 'descricao', descricao, 'preco', preco, 'duracao', duracao_min) order by ordem, id) from public.adn_servicos where ativo), '[]'),
    'barbeiros', coalesce((select json_agg(json_build_object('id', id, 'nome', nome) order by ordem, id) from public.adn_barbeiros where ativo), '[]'),
    'config', (select json_build_object('abre', to_char(abre, 'HH24:MI'), 'fecha', to_char(fecha, 'HH24:MI'), 'almoco_ini', to_char(almoco_ini, 'HH24:MI'), 'almoco_fim', to_char(almoco_fim, 'HH24:MI'),
      'dias', dias, 'intervalo', intervalo_min, 'meses', meses, 'whatsapp', whatsapp, 'aviso', aviso, 'fidelidade', fidelidade_n, 'msg', msg_agendamento) from public.adn_config where id = 1),
    'fotos', coalesce((select json_agg(json_build_object('id', id, 'url', url, 'legenda', legenda) order by ordem, id) from public.adn_fotos), '[]'),
    'hoje', to_char((now() at time zone 'America/Sao_Paulo')::date, 'YYYY-MM-DD'),
    'agora', to_char((now() at time zone 'America/Sao_Paulo')::time, 'HH24:MI'))
$$;
revoke all on function public.adn_publico() from public;
grant execute on function public.adn_publico() to anon, authenticated;
