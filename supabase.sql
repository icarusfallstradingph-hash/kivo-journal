-- Prop Journal: one journal per user, readable and writable only by that user.
create table if not exists public.journals (
  user_id uuid primary key references auth.users (id) on delete cascade,
  data jsonb not null default '{}'::jsonb,
  updated_at timestamptz not null default now()
);

alter table public.journals enable row level security;

create policy "Read own journal" on public.journals
  for select using (auth.uid() = user_id);
create policy "Create own journal" on public.journals
  for insert with check (auth.uid() = user_id);
create policy "Update own journal" on public.journals
  for update using (auth.uid() = user_id) with check (auth.uid() = user_id);
create policy "Delete own journal" on public.journals
  for delete using (auth.uid() = user_id);
