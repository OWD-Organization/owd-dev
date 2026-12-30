// Prototype: website readiness check for AI visibility, plus three customer questions to an AI.
const { checkSite } = require('./_lib/site');
const { askAll } = require('./_lib/ai');

const clean = (v, max) => String(v || '').replace(/[\u0000-\u001f<>]/g, '').trim().slice(0, max);

module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  // Staging only until it has rate limiting and is approved for launch.
  if (process.env.VERCEL_ENV === 'production') return res.status(404).json({ error: 'not_available' });
  const url = clean(req.query.url, 200), trade = clean(req.query.trade, 60), city = clean(req.query.city, 60);
  if (!url || !trade || !city) return res.status(400).json({ error: 'missing_fields' });
  try {
    const r = await checkSite(url, trade, city);
    const score = Math.max(5, 100 - r.issues.reduce((n, i) => n + i.w, 0));
    const asked = await askAll(r, trade, city);
    const level = bad => bad === 0 ? 'Good' : bad === 1 ? 'Fair' : 'Poor';
    res.status(200).json({
      name: r.name, domain: r.domain, score,
      checks: [
        ['Can AI read your site?', level((r.blockedBots.length ? 2 : 0) + (r.words < 250 ? 2 : 0)), 'robots.txt and the text on your home page'],
        ['Does AI get you right?', level([r.tradeInHeadline, r.cityInHeadline, r.businessData].filter(x => !x).length), 'your headline and business details'],
        ['Can AI back you up?', level([r.reviews, r.credentials].filter(x => !x).length), 'mentions of reviews and licenses'],
        ['llms.txt file', r.llmsTxt ? 'Found' : 'Not found', 'the llms.txt address on your site'],
      ],
      asked,
      issues: r.issues.slice(0, 3).map(({ title, why }) => ({ title, why })),
    });
  } catch (e) {
    console.error('ai-check', e.message);
    res.status(422).json({ error: 'unreadable_site' });
  }
};
