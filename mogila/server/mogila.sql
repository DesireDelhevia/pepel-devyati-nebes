-- «Могила Клинков»: имена, пути и отчёты об ошибках.
-- Таблицы закрыты в своей схеме, снаружи игре доступны только функции mg_*.
create schema if not exists mogila;
revoke all on schema mogila from public, anon, authenticated;

create table if not exists mogila.players (
  id uuid primary key default gen_random_uuid(),
  name text not null,
  nn text not null unique,                       -- имя без регистра, ё и лишних пробелов
  h text,                                        -- отпечаток ключа; null = пароль сброшен, первый новый станет паролем
  save text not null,
  v int not null default 1,                      -- номер сохранения, только растёт
  x text not null default '',                    -- с какого телефона
  card jsonb not null default '{}'::jsonb,       -- что видно на доске: уровень, ступень, облик
  made timestamptz not null default now(),
  seen timestamptz not null default now(),
  bad int not null default 0,
  bad_t timestamptz not null default now()
);
create index if not exists players_seen on mogila.players (seen desc);

create table if not exists mogila.reports (
  id text primary key,                           -- одна игра = одна строка, она обновляется
  nn text not null default '',
  r jsonb not null,
  made timestamptz not null default now(),
  seen timestamptz not null default now()
);
create index if not exists reports_seen on mogila.reports (seen desc);

alter table mogila.players enable row level security;
alter table mogila.reports enable row level security;

create or replace function mogila.norm(t text) returns text language sql immutable set search_path = '' as $$
  select lower(translate(regexp_replace(btrim(t), '\s+', ' ', 'g'), 'Ёё', 'Ее'))
$$;
create or replace function mogila.hash(t text) returns text language sql immutable set search_path = '' as $$
  select encode(sha256(convert_to('mogila:' || t, 'UTF8')), 'hex')
$$;

-- кто это: строка игрока, а если не пускаем, пустая строка с причиной в name: no или wait
create or replace function mogila.who(p_name text, p_key text) returns mogila.players language plpgsql set search_path = '' as $$
declare r mogila.players; z mogila.players;
begin
  select * into r from mogila.players where nn = mogila.norm(p_name) for update;
  if r.id is null then z.name := 'no'; return z; end if;
  if r.bad >= 12 and r.bad_t > now() - interval '10 minutes' then z.name := 'wait'; return z; end if;
  if r.h is null and char_length(p_key) = 64 then
    update mogila.players set h = mogila.hash(p_key), bad = 0 where id = r.id returning * into r; return r;
  end if;
  if r.h = mogila.hash(p_key) then
    if r.bad > 0 then update mogila.players set bad = 0 where id = r.id; end if; return r;
  end if;
  update mogila.players set bad = case when bad_t < now() - interval '10 minutes' then 1 else bad + 1 end, bad_t = now() where id = r.id;
  z.name := 'no'; return z;
end $$;

-- завести имя
create or replace function public.mg_new(p_name text, p_key text, p_x text, p_save text, p_card jsonb) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare n text := btrim(regexp_replace(p_name, '\s+', ' ', 'g')); r mogila.players;
begin
  if n is null or char_length(n) not between 2 and 20 or n ~ '[<>&"\\/]' or char_length(p_key) <> 64
     or char_length(p_save) > 400000 or pg_column_size(p_card) > 4000 then return '{"e":"bad"}'; end if;
  if exists (select 1 from mogila.players where nn = mogila.norm(n)) then
    r := mogila.who(n, p_key); return jsonb_build_object('e', case when r.id is not null then 'mine' when r.name = 'wait' then 'wait' else 'name' end);
  end if;
  if (select count(*) from mogila.players where made > now() - interval '1 hour') >= 100 then return '{"e":"busy"}'; end if;
  insert into mogila.players (name, nn, h, save, x, card)
    values (n, mogila.norm(n), mogila.hash(p_key), p_save, left(p_x, 40), p_card) returning * into r;
  return jsonb_build_object('ok', 1, 'id', r.id, 'name', r.name, 'v', r.v);
exception when unique_violation then return '{"e":"name"}';
end $$;

-- войти или сверить: сохранение вернётся, только если оно новее p_v
create or replace function public.mg_in(p_name text, p_key text, p_v int default 0) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare r mogila.players;
begin
  r := mogila.who(p_name, p_key); if r.id is null then return jsonb_build_object('e', r.name); end if;
  return jsonb_build_object('ok', 1, 'id', r.id, 'name', r.name, 'v', r.v, 'x', r.x, 'card', r.card,
    't', floor(extract(epoch from r.seen) * 1000), 'save', case when r.v > p_v then r.save end);
end $$;

-- сохранить путь; two = с другого телефона ушли дальше
create or replace function public.mg_put(p_name text, p_key text, p_v int, p_x text, p_save text, p_card jsonb) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare r mogila.players;
begin
  if char_length(p_save) > 400000 or pg_column_size(p_card) > 4000 then return '{"e":"bad"}'; end if;
  r := mogila.who(p_name, p_key); if r.id is null then return jsonb_build_object('e', r.name); end if;
  if p_v <= r.v and r.x is distinct from left(p_x, 40) then
    return jsonb_build_object('e', 'two', 'v', r.v, 'x', r.x, 'card', r.card, 't', floor(extract(epoch from r.seen) * 1000), 'save', r.save);
  end if;
  update mogila.players set save = p_save, v = greatest(p_v, r.v + 1), x = left(p_x, 40), card = p_card, seen = now() where id = r.id returning * into r;
  return jsonb_build_object('ok', 1, 'v', r.v);
end $$;

-- сменить имя или пароль
create or replace function public.mg_name(p_name text, p_key text, p_name2 text, p_key2 text) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare r mogila.players; n text := btrim(regexp_replace(p_name2, '\s+', ' ', 'g'));
begin
  if n is null or char_length(n) not between 2 and 20 or n ~ '[<>&"\\/]' or char_length(p_key2) <> 64 then return '{"e":"bad"}'; end if;
  r := mogila.who(p_name, p_key); if r.id is null then return jsonb_build_object('e', r.name); end if;
  update mogila.players set name = n, nn = mogila.norm(n), h = mogila.hash(p_key2) where id = r.id returning * into r;
  return jsonb_build_object('ok', 1, 'id', r.id, 'name', r.name);
exception when unique_violation then return '{"e":"name"}';
end $$;

-- удалить аккаунт вместе с путём и отчётами
create or replace function public.mg_del(p_name text, p_key text) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare r mogila.players;
begin
  r := mogila.who(p_name, p_key); if r.id is null then return jsonb_build_object('e', r.name); end if;
  delete from mogila.reports where nn = r.nn; delete from mogila.players where id = r.id; return '{"ok":1}';
end $$;

-- доска сторожей
create or replace function public.mg_who() returns jsonb
language sql stable security definer set search_path = '' as $$
  select coalesce(jsonb_agg(jsonb_build_object('id', q.id, 'n', q.name, 'c', q.card, 't', floor(extract(epoch from q.seen) * 1000)) order by q.seen desc), '[]'::jsonb)
  from (select id, name, card, seen from mogila.players order by seen desc limit 100) q
$$;

-- отчёт об игре: принять можно, прочесть снаружи нельзя
create or replace function public.mg_rep(p_id text, p_name text, p_r jsonb) returns jsonb
language plpgsql security definer set search_path = '' as $$
begin
  if p_id !~ '^[0-9a-f]{32}$' or pg_column_size(p_r) > 200000 then return '{"e":"bad"}'; end if;
  if not exists (select 1 from mogila.reports where id = p_id) and (select count(*) from mogila.reports where made > now() - interval '1 hour') >= 600 then return '{"e":"busy"}'; end if;
  insert into mogila.reports (id, nn, r) values (p_id, left(mogila.norm(coalesce(p_name, '')), 40), p_r)
    on conflict (id) do update set r = excluded.r, nn = excluded.nn, seen = now();
  if random() < .02 then delete from mogila.reports where seen < now() - interval '45 days'; end if;
  return '{"ok":1}';
end $$;

revoke all on all functions in schema mogila from public, anon, authenticated;
revoke all on function public.mg_new(text, text, text, text, jsonb), public.mg_in(text, text, int), public.mg_put(text, text, int, text, text, jsonb),
  public.mg_name(text, text, text, text), public.mg_del(text, text), public.mg_who(), public.mg_rep(text, text, jsonb) from public;
grant execute on function public.mg_new(text, text, text, text, jsonb), public.mg_in(text, text, int), public.mg_put(text, text, int, text, text, jsonb),
  public.mg_name(text, text, text, text), public.mg_del(text, text), public.mg_who(), public.mg_rep(text, text, jsonb) to anon, authenticated;
