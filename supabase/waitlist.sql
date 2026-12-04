-- Applied to Supabase project "saysso-waitlist" (us-east-1, free plan) on 3 Dec 2026.
create table public.waitlist (
  id bigint generated always as identity primary key,
  email text not null unique,
  source text,
  page text,
  platform text,
  created_at timestamptz not null default now(),
  updated_at timestamptz
);
alter table public.waitlist enable row level security;
revoke all on table public.waitlist from anon, authenticated;

create or replace function public.join_waitlist(jsonb)
returns void language plpgsql security definer set search_path = '' as $$
declare
  e  text := lower(btrim($1->>'email'));
  s  text := left($1->>'source', 20);
  pg text := left($1->>'page', 40);
  pl text := $1->>'platform';
begin
  if e is null or length(e) > 254 or e !~ '^[^@[:space:]]+@[^@[:space:]]+\.[^@[:space:]]+$' then
    raise exception 'invalid email' using errcode = '22023';
  end if;
  if pl is not null and pl not in ('Kajabi','Teachable','Thinkific','Podia','Skool','Stan','WordPress','Carrd','Framer','Somewhere else') then
    pl := null;
  end if;
  insert into public.waitlist (email, source, page, platform) values (e, s, pg, pl)
  on conflict (email) do update set platform = excluded.platform, updated_at = now()
  where excluded.platform is not null;
end;
$$;
revoke all on function public.join_waitlist(jsonb) from public, anon, authenticated;
grant execute on function public.join_waitlist(jsonb) to anon, authenticated;
