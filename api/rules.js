// Reads a prop firm's rules page and returns its readable text, so the app can have the AI summarize it.
// Signed-in users only (same check as /api/ai). Falls back to a reader service for pages built with JavaScript.
const BLOCKED_HOST = /^(localhost|127\.|10\.|192\.168\.|172\.(1[6-9]|2\d|3[01])\.|169\.254\.|0\.|\[?::1\]?$)|\.internal$|\.local$/i;

function htmlToText(html) {
  const title = (html.match(/<title[^>]*>([\s\S]*?)<\/title>/i) || [])[1] || '';
  const text = html
    .replace(/<head[\s\S]*?<\/head>/i, ' ')
    .replace(/<(script|style|noscript|svg|iframe|template)[\s\S]*?<\/\1>/gi, ' ')
    .replace(/<(nav|footer|header)[\s\S]*?<\/\1>/gi, ' ')
    .replace(/<(br|\/p|\/div|\/li|\/tr|\/h[1-6]|\/section|\/article)[^>]*>/gi, '\n')
    .replace(/<li[^>]*>/gi, '\n• ')
    .replace(/<\/t[dh]>/gi, ' | ')
    .replace(/<[^>]+>/g, ' ')
    .replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;|&rsquo;|&lsquo;/g, "'").replace(/&#(\d+);/g, (_, n) => String.fromCharCode(+n))
    .replace(/[ \t\f\v]+/g, ' ').replace(/\s*\n\s*/g, '\n').replace(/\n{3,}/g, '\n\n').trim();
  return { title: title.replace(/\s+/g, ' ').trim(), text };
}

async function fetchText(url, ms = 12000) {
  const ctl = new AbortController(); const t = setTimeout(() => ctl.abort(), ms);
  try {
    const r = await fetch(url, { signal: ctl.signal, redirect: 'follow', headers: {
      'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36',
      accept: 'text/html,application/xhtml+xml,text/plain;q=0.9,*/*;q=0.8', 'accept-language': 'en-US,en;q=0.9' } });
    const body = await r.text();
    return { ok: r.ok, status: r.status, body, type: r.headers.get('content-type') || '' };
  } finally { clearTimeout(t); }
}

module.exports = async (req, res) => {
  if (req.method !== 'POST') return res.status(405).json({ error: 'POST only' });
  const token = (req.headers.authorization || '').replace(/^Bearer\s+/i, '');
  if (!token) return res.status(401).json({ error: 'Sign in first' });
  const who = await fetch(`${process.env.SUPABASE_URL}/auth/v1/user`, { headers: { apikey: process.env.SUPABASE_ANON_KEY, authorization: `Bearer ${token}` } });
  if (!who.ok) return res.status(401).json({ error: 'Session expired' });

  const body = typeof req.body === 'string' ? JSON.parse(req.body || '{}') : req.body || {};
  let url;
  try { url = new URL(String(body.url || '').trim()); } catch { return res.status(400).json({ error: 'That is not a valid link' }); }
  if (!/^https?:$/.test(url.protocol) || BLOCKED_HOST.test(url.hostname)) return res.status(400).json({ error: 'That link is not allowed' });

  let title = '', text = '', via = 'direct';
  try {
    const r = await fetchText(url.toString());
    if (r.ok) ({ title, text } = /html|xml/.test(r.type) ? htmlToText(r.body) : { title: '', text: r.body.slice(0, 200000) });
  } catch { /* fall through to the reader */ }
  if (text.length < 600) {
    // page blocked us or is built with JavaScript: try a reader service that renders it
    try {
      const r = await fetchText(`https://r.jina.ai/${url.toString()}`, 20000);
      if (r.ok && r.body.length > text.length) { text = r.body; via = 'reader'; const m = r.body.match(/^Title:\s*(.+)$/m); if (m) title = m[1].trim(); }
    } catch { /* ignore */ }
  }
  if (text.length < 300) return res.status(422).json({ error: 'Could not read that page (it may block automatic reading). Paste the rules text instead.' });
  res.setHeader('Cache-Control', 'no-store');
  res.status(200).json({ url: url.toString(), title, via, text: text.slice(0, 60000) });
};
