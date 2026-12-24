// Forex Factory economic calendar (public weekly JSON from Fair Economy), cached at Vercel's edge.
// GET /api/calendar?week=thisweek|nextweek  ->  { week, fetchedAt, events: [{ title, country, date, impact, forecast, previous, actual? }] }
// The feed asks clients not to poll it often, so responses are cached for 15 minutes and served stale for up to an hour.
const WEEKS = new Set(['thisweek', 'nextweek']);
module.exports = async (req, res) => {
  const week = WEEKS.has(req.query && req.query.week) ? req.query.week : 'thisweek';
  try {
    const r = await fetch(`https://nfs.faireconomy.media/ff_calendar_${week}.json`, { headers: { 'user-agent': '0xJournal/1.0 (+https://prop-journal-silk.vercel.app)', accept: 'application/json' } });
    if (!r.ok) throw new Error(`feed responded ${r.status}`);
    const text = await r.text();
    let events; try { events = JSON.parse(text); } catch { throw new Error('feed did not return JSON (rate limited?)'); }
    if (!Array.isArray(events)) throw new Error('unexpected feed format');
    res.setHeader('Cache-Control', 's-maxage=900, stale-while-revalidate=3600');
    res.status(200).json({ week, fetchedAt: new Date().toISOString(), source: 'forexfactory', events });
  } catch (e) {
    res.setHeader('Cache-Control', 'no-store');
    res.status(502).json({ week, error: String((e && e.message) || e) });
  }
};
