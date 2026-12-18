begin;
create table if not exists public.filmara_titles (
 id text primary key,
 title text not null,
 original_title text,
 kind text not null check(kind in ('film','series')),
 release_year integer check(release_year between 1888 and 2200),
 region text not null,
 genre text not null,
 synopsis text,
 poster_url text,
 trailer_url text,
 created_at timestamptz not null default now()
);
create table if not exists public.filmara_seasons (
 id bigint generated always as identity primary key,
 title_id text not null references public.filmara_titles(id) on delete cascade,
 season_number integer not null check(season_number > 0),
 unique(title_id,season_number)
);
create table if not exists public.filmara_episodes (
 id bigint generated always as identity primary key,
 season_id bigint not null references public.filmara_seasons(id) on delete cascade,
 episode_number integer not null check(episode_number > 0),
 title text not null,
 synopsis text,
 unique(season_id,episode_number)
);
create index if not exists filmara_titles_filters on public.filmara_titles(kind,region,genre);
alter table public.filmara_titles enable row level security;
alter table public.filmara_seasons enable row level security;
alter table public.filmara_episodes enable row level security;
revoke all on public.filmara_titles,public.filmara_seasons,public.filmara_episodes from anon,authenticated;
grant select on public.filmara_titles,public.filmara_seasons,public.filmara_episodes to anon,authenticated;
create policy filmara_titles_read on public.filmara_titles for select to anon,authenticated using (true);
create policy filmara_seasons_read on public.filmara_seasons for select to anon,authenticated using (true);
create policy filmara_episodes_read on public.filmara_episodes for select to anon,authenticated using (true);
commit;
