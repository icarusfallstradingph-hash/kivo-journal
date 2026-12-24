// AI scan + AI coach for the Vercel version.
// Uses Vercel AI Gateway (no API key needed: Vercel signs each request for this project),
// or your own Anthropic key if you set ANTHROPIC_API_KEY.
// Only signed-in users can call it; set AI_ALLOWED_EMAILS to limit it to specific people.
module.exports = async (req, res) => {
  if (req.method !== 'POST') return res.status(405).json({ error: 'POST only' });
  const key = process.env.ANTHROPIC_API_KEY;
  const oidc = req.headers['x-vercel-oidc-token'] || process.env.VERCEL_OIDC_TOKEN;
  if (!key && !oidc) return res.status(503).json({ error: 'AI is not configured on this site' });

  // 1. check the Supabase session token
  const token = (req.headers.authorization || '').replace(/^Bearer\s+/i, '');
  if (!token) return res.status(401).json({ error: 'Sign in first' });
  const who = await fetch(`${process.env.SUPABASE_URL}/auth/v1/user`, { headers: { apikey: process.env.SUPABASE_ANON_KEY, authorization: `Bearer ${token}` } });
  if (!who.ok) return res.status(401).json({ error: 'Session expired' });
  const user = await who.json();
  const allowed = (process.env.AI_ALLOWED_EMAILS || '').split(',').map((s) => s.trim().toLowerCase()).filter(Boolean);
  if (allowed.length && !allowed.includes((user.email || '').toLowerCase())) return res.status(403).json({ error: 'AI is not enabled for this account' });

  // 2. call Claude
  const body = typeof req.body === 'string' ? JSON.parse(req.body || '{}') : req.body || {};
  const prompt = String(body.prompt || '').slice(0, 200000);
  if (!prompt) return res.status(400).json({ error: 'Missing prompt' });
  const images = Array.isArray(body.images) ? body.images.slice(0, 4) : [];
  const content = [
    ...images.map((im) => ({ type: 'image', source: { type: 'base64', media_type: im.media_type || 'image/jpeg', data: im.data } })),
    { type: 'text', text: prompt + (body.json ? '\n\nReply with only the JSON, no other text.' : '') },
  ];
  const direct = !!key;
  const url = direct ? 'https://api.anthropic.com/v1/messages' : 'https://ai-gateway.vercel.sh/v1/messages';
  const headers = { 'anthropic-version': process.env.ANTHROPIC_VERSION || '2023-06-01', 'content-type': 'application/json' };
  if (direct) headers['x-api-key'] = key; else headers.authorization = `Bearer ${oidc}`;
  const model = process.env.AI_MODEL || (direct ? 'claude-sonnet-5-5' : 'anthropic/claude-sonnet-5.5');
  try {
    const r = await fetch(url, { method: 'POST', headers, body: JSON.stringify({ model, max_tokens: 4000, messages: [{ role: 'user', content }] }) });
    const data = await r.json().catch(() => ({}));
    if (!r.ok) {
      const msg = data?.error?.message || 'AI error';
      return res.status(r.status === 429 ? 429 : r.status === 402 ? 402 : 502).json({ error: r.status === 402 ? 'AI credits used up for this month' : msg });
    }
    const text = (data.content || []).filter((b) => b.type === 'text').map((b) => b.text).join('');
    res.status(200).json({ text, truncated: data.stop_reason === 'max_tokens' });
  } catch (e) {
    res.status(502).json({ error: 'Could not reach the AI service' });
  }
};
