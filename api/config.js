// Tells the page which Supabase project to use and whether AI is switched on.
// The anon key is meant to be public; your data is protected by the row-level security in supabase.sql.
module.exports = (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  res.status(200).json({
    supabaseUrl: process.env.SUPABASE_URL || '',
    supabaseAnonKey: process.env.SUPABASE_ANON_KEY || '',
    ai: !!(process.env.ANTHROPIC_API_KEY || process.env.VERCEL || process.env.VERCEL_OIDC_TOKEN),
  });
};
