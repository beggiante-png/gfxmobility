-- Liga/desliga do cartão fidelidade: desligado = fidelidade_n 0 (o site e as funções já tratam assim).
-- fidelidade_lembrado guarda quantos atendimentos eram, para religar com o mesmo número.
alter table public.adn_config add column if not exists fidelidade_lembrado int not null default 10 check (fidelidade_lembrado between 1 and 50);
update public.adn_config set fidelidade_lembrado = fidelidade_n where fidelidade_n between 1 and 50;
