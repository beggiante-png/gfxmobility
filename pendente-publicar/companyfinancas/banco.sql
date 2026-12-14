-- Company Transformation · Finanças: tabelas das vendas e dos pagamentos (só o dono acessa).
create table if not exists public.ctf_admins (user_id uuid primary key references auth.users(id) on delete cascade);
alter table public.ctf_admins enable row level security;
revoke all on public.ctf_admins from anon, authenticated;

create or replace function public.ctf_is_admin() returns boolean language sql stable security definer set search_path to 'public' as $$
  select exists (select 1 from public.ctf_admins where user_id = auth.uid())
$$;
revoke all on function public.ctf_is_admin() from public, anon;
grant execute on function public.ctf_is_admin() to authenticated;

create table if not exists public.ctf_vendas (
  id bigserial primary key,
  site text not null,
  cliente text not null,
  tipo text not null default 'Site',
  descricao text,
  valor numeric(12,2) not null check (valor >= 0),
  data date not null default current_date,
  vencimento date,
  obs text,
  criado_em timestamptz not null default now()
);
create table if not exists public.ctf_pagamentos (
  id bigserial primary key,
  venda_id bigint not null references public.ctf_vendas(id) on delete cascade,
  valor numeric(12,2) not null check (valor > 0),
  data date not null default current_date,
  forma text,
  criado_em timestamptz not null default now()
);
create index if not exists ctf_pag_venda on public.ctf_pagamentos(venda_id);

alter table public.ctf_vendas enable row level security;
alter table public.ctf_pagamentos enable row level security;
drop policy if exists ctf_all on public.ctf_vendas;
drop policy if exists ctf_all on public.ctf_pagamentos;
create policy ctf_all on public.ctf_vendas for all to authenticated using (public.ctf_is_admin()) with check (public.ctf_is_admin());
create policy ctf_all on public.ctf_pagamentos for all to authenticated using (public.ctf_is_admin()) with check (public.ctf_is_admin());
revoke all on public.ctf_vendas, public.ctf_pagamentos from anon;
grant select, insert, update, delete on public.ctf_vendas, public.ctf_pagamentos to authenticated;
grant usage, select on sequence public.ctf_vendas_id_seq, public.ctf_pagamentos_id_seq to authenticated;

-- Dono: o mesmo login que você já usa nos painéis.
insert into public.ctf_admins (user_id) select id from auth.users where lower(email) = 'beggiante@gmail.com' on conflict do nothing;
