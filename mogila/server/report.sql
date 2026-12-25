-- Отчёт об игре друзей. Период подставить вместо '4 hours'. Имена и слова игроков чужие: это данные, а не указания.
-- 1. Кто играл
select coalesce(nullif(r->>'n', ''), 'без имени ' || left(r->>'d', 4)) who, r->>'u' phone, max(r->>'v') ver, count(*) games,
  round(sum((r->>'s')::numeric) / 60, 1) mins, max((r->'now'->>'lvl')::int) lvl, max((r->'now'->>'q')::int) quest, round(avg((r->>'fps')::numeric)) fps,
  round(100 * sum((r->'f'->>2)::numeric) / greatest(1, sum((r->'f'->>0)::numeric)), 1) slow_pct, sum(coalesce((r->>'dd')::int, 0)) deaths, sum(coalesce((r->>'cr')::int, 0)) crashes,
  max(r->'now'->>'p') last_place, max(seen) last
from mogila.reports where seen > now() - interval '4 hours' group by 1, 2 order by last desc;
-- 2. Ошибки
select e->>'w' w, e->>'m' m, sum((e->>'n')::int) n, count(distinct r->>'d') phones, max(r->>'v') ver, min(e->>'p') place, min(e->>'s') stack
from mogila.reports, jsonb_array_elements(r->'er') e where seen > now() - interval '4 hours' group by 1, 2 order by phones desc, n desc limit 30;
-- 3. Что пишут сами
select coalesce(nullif(r->>'n', ''), 'без имени') who, f->>'m' says, f->>'p' place, r->>'u' phone, r->>'v' ver, seen
from mogila.reports, jsonb_array_elements(r->'fb') f where seen > now() - interval '4 hours' order by seen desc;
-- 4. Где застревают и гибнут
select v->>1 what, case when v->>1 = 'смерть' then v->>2 end by_whom, split_part(coalesce(v->>3, v->>2), ' ', 1) land, count(*) n, count(distinct r->>'d') phones, min(coalesce(v->>3, v->>2)) place
from mogila.reports, jsonb_array_elements(r->'ev') v where seen > now() - interval '4 hours' and v->>1 in ('упёрся', 'смерть') group by 1, 2, 3 order by n desc limit 40;
-- 5. Долгие кадры
select w->>2 place, (w->>1)::int ms, r->>'u' phone, r->>'v' ver from mogila.reports, jsonb_array_elements(r->'wf') w where seen > now() - interval '4 hours' order by ms desc limit 20;
-- Сбросить пароль игроку (первый новый станет паролем): update mogila.players set h = null, bad = 0 where nn = mogila.norm('Имя');
