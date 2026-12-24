# Prop Journal: cloud version (sign-in + sync + AI)

What's in this folder:

| File | What it does |
|---|---|
| `index.html` | The whole app |
| `api/config.js` | Tells the app which Supabase project to use |
| `api/ai.js` | Runs AI scan and AI coach with your Anthropic key (kept on the server) |
| `supabase.sql` | Creates the table that stores each user's journal |
| `vercel.json` | Gives the AI function up to 60 seconds |

## 1. Supabase (sign-in and storage), about 5 minutes
1. Go to supabase.com, sign up, and click **New project**. Pick a name, a database password and the region closest to you (Singapore).
2. When it's ready, open **SQL Editor → New query**, paste everything from `supabase.sql`, and click **Run**.
3. Open **Project Settings → API** (or **Data API**) and copy:
   - **Project URL**, for example `https://abcd1234.supabase.co`
   - **anon public** key
4. Open **Authentication → URL Configuration** and set **Site URL** to your Vercel address once you have it (step 2), for example `https://prop-journal.vercel.app`. Add the same address under **Redirect URLs**.
5. Optional, for testing alone: after you create your own account, go to **Authentication → Providers → Email** (or Sign In / Up settings) and turn off new sign-ups so nobody else can register.

## 2. Vercel (hosting)
1. Create a new GitHub repository and upload every file in this folder (keep the `api` folder).
2. On vercel.com: **Add New → Project**, import the repository. Framework Preset: **Other**. Leave Build Command and Output Directory empty.
3. Before deploying, open **Environment Variables** and add:

| Name | Value |
|---|---|
| `SUPABASE_URL` | your Project URL |
| `SUPABASE_ANON_KEY` | your anon public key |
| `ANTHROPIC_API_KEY` | optional: your key from console.anthropic.com, for AI scan and AI coach |
| `AI_ALLOWED_EMAILS` | optional: your email, so only you can use the AI |
| `AI_MODEL` | optional: defaults to `claude-sonnet-5-5` |

4. Click **Deploy**. If you change environment variables later, redeploy for them to take effect.

## 3. First sign-in
1. Open your Vercel address and click **New here? Create an account**.
2. Confirm the email Supabase sends you, then sign in.
3. Your journal is empty in the cloud at first. To bring your current data over, open the journal where you have it (the Claude version), go to **Settings & data → Export JSON**, then on your new site **Settings & data → Import JSON**.

## How it behaves
- Every change saves to the cloud about a second later. The sidebar (or Settings on mobile) shows "Synced", "Saving…" or "Not synced".
- When you come back to a tab, it pulls in changes made on another device. If two devices edit at the same moment, the last save wins.
- Without `ANTHROPIC_API_KEY`, everything works except AI scan and AI coach, which show a note instead.
- AI calls are billed to your Anthropic account per use.
- Screenshots are stored inside the journal data, so lots of large screenshots make saves slower. Moving them to Supabase Storage is a good next step before real users.
