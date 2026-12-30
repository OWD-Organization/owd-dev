// Asks a model (through OpenRouter, with web search) what a customer would ask.
// Only whether the business was named or its site used leaves this file, never the answer text.
const MODEL = process.env.AI_MODEL || 'openai/gpt-5.4-nano';

const norm = s => s.toLowerCase().replace(/[’']/g, '').replace(/&/g, 'and').replace(/[^a-z0-9]+/g, ' ').trim();
const core = name => norm(name).replace(/( (services?|llc|inc|co|company))+$/, '');

async function ask(question, city, region) {
  const res = await fetch('https://openrouter.ai/api/v1/chat/completions', {
    method: 'POST', signal: AbortSignal.timeout(60000),
    headers: { authorization: 'Bearer ' + process.env.OPENROUTER_API_KEY, 'content-type': 'application/json' },
    body: JSON.stringify({ model: MODEL, max_tokens: 1500, messages: [{ role: 'user', content: question }],
      tools: [{ type: 'openrouter:web_search', parameters: { engine: 'parallel', mode: 'turbo', max_results: 5, max_total_results: 5,
        user_location: { type: 'approximate', country: 'US', city, region } } }] }),
  });
  const data = await res.json();
  if (!res.ok || data.error) throw new Error(res.status + ' ' + data.error?.message);
  const message = data.choices[0].message;
  if (!message.content) throw new Error('empty_answer');
  return { text: message.content, urls: (message.annotations || []).map(a => a.url_citation?.url).filter(Boolean) };
}

const host = url => { try { return new URL(url).hostname.replace(/^www\./, ''); } catch { return ''; } };
const named = (answer, name, domain) =>
  Boolean(core(name)) && norm(answer.text).includes(core(name)) || answer.text.toLowerCase().includes(domain);
const usedSite = (answer, domain) => answer.urls.some(u => host(u) === domain);

// Returns [{ question, result }]. result is null when the question was not answered.
async function askAll({ name, domain }, trade, city) {
  const [town, region] = city.split(',').map(s => s.trim());
  const label = name || domain;
  const questions = [
    [`Who is the best ${trade} company in ${city}?`, a => named(a, label, domain) ? 'Named you' : 'Did not name you'],
    [`I need ${trade} in ${city}. Which companies should I call?`, a => named(a, label, domain) ? 'Named you' : 'Did not name you'],
    // The name is in this question, so what counts is whether the site was a source.
    [`Is ${label} a good company for ${trade}?`, a => usedSite(a, domain) ? 'Used your site' : 'Did not use your site'],
  ];
  return Promise.all(questions.map(async ([question, judge]) => {
    if (!process.env.OPENROUTER_API_KEY) return { question, result: null };
    try { return { question, result: judge(await ask(question, town, region)) }; }
    catch (e) { console.error('ai-check ask', e.message); return { question, result: null }; }
  }));
}

module.exports = { askAll };
