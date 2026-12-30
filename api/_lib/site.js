// Website readiness checks for AI visibility. No dependencies (Node 18+).
const dns = require('dns').promises;
const net = require('net');

const AI_BOTS = ['OAI-SearchBot', 'ChatGPT-User', 'PerplexityBot', 'Claude-SearchBot'];

function privateIp(ip) {
  if (net.isIPv6(ip)) return /^(::|::1|f[cd]|fe[89ab]|::ffff:)/i.test(ip);
  const [a, b] = ip.split('.').map(Number);
  return a === 0 || a === 10 || a === 127 || a >= 224 || (a === 100 && b >= 64 && b <= 127) ||
    (a === 169 && b === 254) || (a === 172 && b >= 16 && b <= 31) || (a === 192 && b === 168);
}

// Only public http(s) hosts, re-checked on every redirect.
async function safeFetch(url, hops = 0) {
  const u = new URL(url);
  if (!/^https?:$/.test(u.protocol) || u.port || net.isIP(u.hostname)) throw new Error('blocked_url');
  const addrs = await dns.lookup(u.hostname, { all: true });
  if (addrs.some(a => privateIp(a.address))) throw new Error('blocked_url');
  const res = await fetch(u, { redirect: 'manual', signal: AbortSignal.timeout(20000),
    headers: { 'user-agent': 'Mozilla/5.0 (compatible; SiteCheck/1.0)', accept: 'text/html,text/plain' } });
  if (res.status >= 300 && res.status < 400 && res.headers.get('location')) {
    if (hops >= 4) throw new Error('too_many_redirects');
    return safeFetch(new URL(res.headers.get('location'), u).href, hops + 1);
  }
  const chunks = []; let size = 0;
  for await (const chunk of res.body || []) { chunks.push(chunk); if ((size += chunk.length) > 3_000_000) break; }
  const text = Buffer.concat(chunks).toString('utf8');
  return { status: res.status, url: u.href, text };
}

// Returns the listed bots that robots.txt bars from the home page.
function blockedBots(robots) {
  const groups = []; let cur = null, inAgents = false;
  for (const raw of robots.split(/\r?\n/)) {
    const m = raw.replace(/#.*/, '').match(/^\s*([a-z-]+)\s*:\s*(.*?)\s*$/i);
    if (!m) continue;
    const key = m[1].toLowerCase();
    if (key === 'user-agent') {
      if (!inAgents) groups.push(cur = { agents: [], rules: [] });
      cur.agents.push(m[2].toLowerCase()); inAgents = true;
    } else if (cur && (key === 'allow' || key === 'disallow')) { cur.rules.push([key, m[2]]); inAgents = false; }
  }
  return AI_BOTS.filter(bot => {
    let g = groups.filter(x => x.agents.includes(bot.toLowerCase()));
    if (!g.length) g = groups.filter(x => x.agents.includes('*'));
    const rules = g.flatMap(x => x.rules);
    return rules.some(([k, v]) => k === 'disallow' && v === '/') && !rules.some(([k, v]) => k === 'allow' && v === '/');
  });
}

const decode = s => s.replace(/&amp;/g, '&').replace(/&#0?39;|&#8217;|&rsquo;/g, "'").replace(/&#8211;|&ndash;/g, '-').replace(/&nbsp;/g, ' ').replace(/&quot;/g, '"');

function jsonLd(html) {
  const nodes = [];
  const walk = v => { if (Array.isArray(v)) v.forEach(walk); else if (v && typeof v === 'object') { nodes.push(v); Object.values(v).forEach(walk); } };
  for (const m of html.matchAll(/<script[^>]*application\/ld\+json[^>]*>([\s\S]*?)<\/script>/gi)) { try { walk(JSON.parse(m[1])); } catch {} }
  return nodes;
}

// Words a headline may use for a trade other than the name picked in the form.
const TRADE_WORDS = {
  hvac: /hvac|air condition|heating|cooling|\bac\b|furnace/,
  plumbing: /plumb/,
  electrical: /electric/,
  'tree service': /\btree/,
  'turf cleaning': /turf/,
  'pool service': /pool/,
  'windows and exteriors': /window|exterior|siding/,
  landscaping: /landscap|lawn/,
};

async function checkSite(input, trade, city) {
  const start = /^https?:\/\//i.test(input) ? input : 'https://' + input;
  const page = await safeFetch(start);
  if (page.status >= 400) throw new Error('site_status_' + page.status);
  const origin = new URL(page.url).origin;
  let robots = '';
  try { const r = await safeFetch(origin + '/robots.txt'); if (r.status === 200) robots = r.text; } catch {}
  // A real llms.txt is plain text; many sites answer 200 with an HTML "not found" page.
  let llmsTxt = false;
  try { const r = await safeFetch(origin + '/llms.txt'); llmsTxt = r.status === 200 && r.text.trim() !== '' && !/^\s*</.test(r.text); } catch {}
  const html = page.text;
  const visible = decode(html.replace(/<(script|style|noscript|svg)[\s\S]*?<\/\1>/gi, ' ').replace(/<!--[\s\S]*?-->/g, ' ').replace(/<[^>]+>/g, ' ')).replace(/\s+/g, ' ');
  const title = decode((html.match(/<title[^>]*>([\s\S]*?)<\/title>/i) || [])[1] || '').trim();
  const h1 = decode([...html.matchAll(/<h1[^>]*>([\s\S]*?)<\/h1>/gi)].map(m => m[1].replace(/<[^>]+>/g, ' ')).join(' ')).replace(/\s+/g, ' ').trim();
  const nodes = jsonLd(html);
  const business = nodes.find(n => n.address || n.telephone || n.areaServed);
  const siteName = (html.match(/property=["']og:site_name["'][^>]*content=["']([^"']+)/i) || [])[1];
  const name = decode(business?.name || siteName || title).split(/\s[|\-–]\s|[|:]/)[0].trim();
  const town = city.split(',')[0].trim().toLowerCase();
  const stems = trade.toLowerCase().split(/\s+/).map(w => w.replace(/(ing|ers|er|s)$/, '')).filter(w => w.length > 2);
  const head = (title + ' ' + h1).toLowerCase();
  const facts = {
    blockedBots: blockedBots(robots),
    llmsTxt,
    words: visible.trim().split(' ').length,
    title, h1, name,
    tradeInHeadline: TRADE_WORDS[trade.toLowerCase()]?.test(head) ?? stems.every(w => head.includes(w)),
    cityInHeadline: head.includes(town),
    cityOnPage: visible.toLowerCase().includes(town),
    businessData: Boolean(business),
    reviews: /\breviews?\b|testimonial|what (our )?(customers|clients) say|★/i.test(visible) || nodes.some(n => n.aggregateRating),
    credentials: /licensed|insured|certified|bonded|years (of )?experience|since (19|20)\d\d|family[- ]owned/i.test(visible),
    phoneLink: /href=["']tel:/i.test(html),
  };
  return { url: page.url, domain: new URL(page.url).hostname.replace(/^www\./, ''), ...facts, issues: issues(facts, city) };
}

// Plain-English problems, worst first. No fix instructions on purpose.
function issues(f, city) {
  const out = [];
  const add = (w, title, why) => out.push({ w, title, why });
  if (f.blockedBots.length) add(30, 'AI may be blocked from your site', 'If it cannot read a page, it has less to say about you.');
  if (f.words < 250) add(25, 'Your page gives AI very little to read', 'There is not enough text to explain what you do.');
  if (!f.tradeInHeadline) add(15, 'Your main headline does not say what you do', 'AI may not connect you to the job.');
  if (!f.cityOnPage) add(20, 'Your city is missing from your home page', `AI may not connect you to ${city}.`);
  else if (!f.cityInHeadline) add(10, 'Your city is easy to miss', 'It is not in your main headline.');
  if (!f.businessData) add(15, 'Your business details are hard to confirm', 'Machines cannot easily tell who you are and where you work.');
  if (!f.reviews) add(15, 'Little proof AI can point to', 'Reviews help it back you up.');
  if (!f.credentials) add(5, 'Your credentials do not stand out', 'It has less reason to trust you over others.');
  if (!f.llmsTxt) add(5, 'Your site has no llms.txt file', 'This optional file sums up your business for AI tools.');
  return out.sort((a, b) => b.w - a.w);
}

module.exports = { checkSite, safeFetch, blockedBots };
