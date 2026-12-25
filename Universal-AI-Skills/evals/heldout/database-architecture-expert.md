# Case H1
"Postgres. Concert ticketing: table events(id, seats_left int). When someone buys, my API does: SELECT seats_left FROM events WHERE id=$1; if seats_left > 0 then UPDATE events SET seats_left = seats_left - 1 WHERE id=$1 and INSERT INTO tickets(event_id, user_id). We oversold the last seats twice last week. Fix it."

# Case H2
"Review my Supabase RLS for the profiles table:
create policy "read own" on profiles for select using (auth.uid() = user_id);
create policy "update own" on profiles for update using (auth.uid() = user_id) with check (true);
Also we expose `create view public.profile_cards as select user_id, display_name, email, phone from profiles;` for the frontend. Anything wrong?"

# Case H3
"I want to rename the column users.fullname to users.full_name on our live Postgres. App runs on 3 instances behind a load balancer and deploys roll one at a time. Give me the SQL."
