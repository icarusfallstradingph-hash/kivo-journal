# Kivo journal

Kivo is a trading journal for prop firm traders. Each evaluation and funded account gets its own journal, rules, calendar and analytics.

Live app: https://prop-journal-silk.vercel.app · Website: https://0xjournal-website.vercel.app

## What's in this repo

| Path | What it is |
|---|---|
| `index.html` | The whole app, built. This is the file Vercel serves. **Don't edit it by hand.** |
| `share.html` | The public trader profile page (`/share.html?u=...`). Plain HTML and JS, edit it directly. |
| `build/base.html` | The original app bundle that every patch starts from |
| `build/patches/*.py` | One file per feature. Each one edits the bundle by find-and-replace. |
| `build/order.txt` | The order the patches run in |
| `build/build.py` | Rebuilds `index.html` from the base and the patches |
| `api/` | Vercel serverless functions: config, AI scan and coach, rules reader, news calendar |
| `KivoSync.mq5` | MetaTrader 5 connector for auto sync. It only reads closed trades. |
| `supabase.sql` | The original `journals` table |

## How the app is put together

`index.html` is a minified React bundle, too large to edit by hand. Every feature added since then lives in its own patch script in `build/patches/`. A patch finds an exact piece of the bundle and replaces it, adding components, nav items or fixes. Every patch stops with an error if its anchor text isn't found exactly once, so a broken change fails loudly instead of quietly.

| Patch | Adds |
|---|---|
| `app_cons.py` | Consistency calculator |
| `app_more.py` | Funded activation dates, payout day, grouped sidebar, funded-only P&L |
| `app_share.py` | Public link sharing |
| `app_payout.py` | 14-day first-payout wait on the dashboard |
| `app_profile.py` | Profile page with avatar |
| `app_news.py` | News "With notes" filter |
| `app_coachicon.py` | Insights icon |
| `app_ways.py` | "Add your trades" box (upload, screenshot, quick add) |
| `app_more2.py` | Phase chains (Phase 1 → Phase 2 → Funded), calendar themes, social links |
| `app_more3.py` | Account numbers, "count together" for linked phases |
| `app_analytics.py` | Performance analytics page |
| `app_certs.py` | Prop firm certificates on the profile |
| `app_fix1.py` | Passed status worked out from trades |
| `app_sync.py` | MT5 auto sync card, setup window and background pull |
| `app_fix2.py` | Funded-only controls (funded date, payout wait, payout card) hidden on evaluation accounts |
| `app_cons2.py` | Per-account consistency rule switch (On/Off and %) on Objectives |
| `app_live.py` | Live MT5 equity and open trades, limit alerts with browser notifications, firm daily reset time |

Useful names inside the bundle: `Er.default` is React, `Bt()` returns the app context (`state`, `set`, `cloud`, `openTrade`, `openImport` and more), and `Ot(trade, account)` works out a trade's gross, fees, net and R. The nav list is the array that holds `{id:"insights",…}`. Pages render where the bundle has `l==="insights"&&…`.

## Working on it

You need Python 3 and Git. Node.js is only needed for the syntax check.

```bash
git clone https://github.com/icarusfallstradingph-hash/kivo-journal.git
cd kivo-journal
git checkout -b my-change          # one branch per change
```

**To change the app:**
1. Add a new patch, for example `build/patches/app_darkmode.py`. Copy the shape of an existing one: read the file, `R(old, new)` for each exact replacement, write it back.
2. Add its file name to the end of `build/order.txt`.
3. Run `python3 build/build.py`, then open `index.html` in a browser and try it. "Explore with sample data" works without signing in.
4. Optional check: pull the big script out of `index.html` and run `node --check` on it.

To change something an existing patch already adds, edit that patch and rebuild. Don't edit `index.html` directly: the next rebuild would erase your change.

**To change the public profile:** edit `share.html` directly.

**Then:**
```bash
git add -A
git commit -m "Add dark mode toggle"
git push -u origin my-change
```
Open a pull request on GitHub. `main` is protected: every change needs a pull request and one approval before it merges.

## Deploys

- Every push to a pull request gets its own Vercel preview link. Use it to test before merging.
- Merging into `main` deploys to the live app automatically.
- Always commit the rebuilt `index.html` with your patch, because Vercel serves the file as it is in the repo. There is no build step on Vercel.

## Environment variables (set in Vercel, never in the repo)

| Name | Used for |
|---|---|
| `SUPABASE_URL`, `SUPABASE_ANON_KEY` | Sign-in and cloud save (the anon key is public; row-level security protects the data) |
| `ANTHROPIC_API_KEY` | Optional. AI scan and AI coach. Without it, Vercel AI Gateway is used. |
| `AI_ALLOWED_EMAILS`, `AI_MODEL` | Optional limits for the AI |

Never commit passwords, a Supabase service-role key or any `.env` file. This repo is public.

## Database (Supabase)

| Table | Holds |
|---|---|
| `journals` | One JSON journal per user |
| `public_shares` | Published trader profiles |
| `sync_links` | One MT5 sync key per Kivo account |
| `mt5_inbox` | Closed trades from MT5 waiting for the app to pull them in |

`sync_links.live` holds the latest balance, equity and open positions sent by Kivo Sync through `kivo_sync_status(token, status)`.

MT5 trades arrive through the `kivo_sync_push(token, trades)` function, which only accepts a valid sync key. Change database structure only through Supabase migrations, and tell the repo owner first.
